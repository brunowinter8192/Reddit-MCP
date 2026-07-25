# Browser Cleanup Leak — Investigation (2026-06-19)

## Problem

After `reddit-cli` performs a cold mint (token cache absent/expired), a Chrome process (and its child renderer/GPU/utility processes) remain alive after the CLI exits. Each cold mint adds one orphaned Chrome tree to the process table. Over time — e.g., after daily cache expirations — these accumulate without bound.

## Root Cause

The `_mint_token()` async function launches Chrome (via `get_browser_tab()`) into global `_browser` / `_tab` in `browser.py`, extracts the `token_v2` cookie, then **returns without ever calling `close_browser()`**.

Call chain during a cold mint:

```
get_read_token()                    # sync, client.py
  └─ asyncio.run(_mint_token())     # runs a single-use event loop
       └─ get_authenticated_tab()
            └─ get_browser_tab()   # sets global _browser, _tab; starts Chrome
       └─ get_token_v2(tab)        # reads cookie → returns token string
       # _mint_token returns — asyncio.run() shuts down the event loop
  └─ writes token to cache, returns
# CLI calls Reddit API via HTTP, prints results, exits
# Python process exits — _browser global dropped, NO cleanup called
```

`close_browser()` (which calls `_browser.stop()` → CDP Browser.close + SIGTERM) exists in `browser.py` but is **never invoked** from the mint path:

- `_mint_token()` has no `finally` block
- `get_read_token()` is synchronous and performs no async cleanup
- No `atexit` handler is registered anywhere
- No context manager wraps the browser lifetime

The only cleanup mechanism is `kill_stale_chrome()` (a `pkill` on `user-data-dir`) called at the **start** of `get_browser_tab()` on the **next cold mint**. This means:
1. Cleanup only happens on the next mint, which may be ~24h away (token lifetime).
2. There is a permanent accumulation window for orphaned processes.

## Empirical Repro (before fix)

Setup:
- Backed up `~/.reddit-cli/token_cache.json`, removed it to force cold mint.
- Verified no pre-existing reddit Chrome (`pgrep` → exit 1).

Run:
```bash
reddit-cli search_subreddits "python"   # installed main/buggy CLI
# exit code 0 — command succeeded
```

Post-exit check:
```bash
ps aux | grep -i chrome | grep "user-data-dir=.*reddit-cli/session" | grep -v grep
```

Result: **7 Chrome processes** still running (1 main browser + GPU + network utility + storage utility + 3 renderer helpers). Leak confirmed.

## Proposed Fix

Add `try/finally` in `_mint_token()` in `client.py`:

```python
async def _mint_token() -> str:
    try:
        tab = await get_authenticated_tab()
        return await get_token_v2(tab)
    finally:
        await close_browser()
```

`close_browser()` must be imported from `browser.py` (add to the import line).

**Why this is the right fix:**
- **Deterministic**: browser killed immediately after token is extracted, zero leak window.
- **Exception-safe**: `finally` runs even if `get_token_v2` raises (e.g. `token_v2` cookie not found after a failed login), preventing a leak on error paths.
- **No new machinery**: uses the existing `close_browser()` which already null-checks `_browser`, so it is safe to call even on partial-startup failures.
- **Complements `kill_stale_chrome()`**: the pkill at launch remains as a crash safety-net for SIGKILL/OOM scenarios where the `finally` never ran.

**Why NOT a time-based reaper / background daemon:**
- The browser is strictly single-use per mint. There is no value in keeping it alive after the token is obtained.
- A background timer introduces a leak window and extra complexity with no benefit.
- A daemon/thread that outlives `asyncio.run()` would require platform-specific management.

**Why NOT an `atexit` handler:**
- `atexit` runs the handler in the Python process teardown on the main thread, but `close_browser()` is async — it requires an event loop. Bridging that correctly (create a new loop at atexit time) is fragile and adds an implicit dependency.
- The `finally` in `_mint_token()` runs while the event loop is still active, making it the cleanest and most reliable point.

## Repro After Fix

Run against worktree code: `/reddit-cli/.venv/bin/python <worktree>/cli.py search_subreddits "python"`

Post-exit `ps aux | grep "user-data-dir=.*reddit-cli/session"`: **0 processes**. Fix confirmed — browser exits cleanly within the `asyncio.run()` call before the CLI returns to the OS.
