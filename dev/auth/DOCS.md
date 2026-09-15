# dev/auth/

## Role
Probes for launching Chrome without focus steal while still minting the `token_v2` cookie. Validated `--headless=new` + stealth UA (now production in `src/reddit/browser.py`); the `open -gj` pre-launch wiring was probed and discarded. Backs `process-docs/auth/`.

## Public Interface
No `__init__.py` — not a package. Each script is a standalone dev entry point, run directly (`python dev/auth/<name>.py`).

## Flow
Each script is self-contained: launch or attach Chrome → mint `token_v2` → print the result to stdout. No inter-module flow between `bg_launch.py` and `headless_new.py` — they are alternative probes of the same question.

## Modules

### bg_launch.py (126 LOC)

**Purpose:** Superseded Wiring-B probe — pre-launch Chrome via `open -gj` + off-screen position, poll CDP readiness, attach pydoll via `_setup_ws_address()` + `new_tab()`, mint `token_v2`. Discarded: token minted but Chrome self-activated in the foreground.
**Reads:** CDP `/json/version` on the debug port; Reddit via the attached tab; session dir `~/.reddit-cli/session/`.
**Writes:** prints probe result to stdout.
**Called by:** run manually (dev entry point).
**Calls out:** `pydoll`; stdlib `subprocess`, `asyncio`.

---

### headless_new.py (94 LOC)

**Purpose:** Validated-solution probe — `--headless=new` + `--disable-blink-features=AutomationControlled` + stealth UA + session reuse, standard pydoll `Chrome(options)` + `start()` flow. Confirms `token_v2` mints in new headless mode (no window, full Blink+V8).
**Reads:** Reddit via the pydoll tab; session dir `~/.reddit-cli/session/`.
**Writes:** prints `token_v2` length/prefix + `RESULT: SUCCESS|FAILURE` to stdout.
**Called by:** run manually (dev entry point).
**Calls out:** `pydoll`; stdlib `asyncio`.

## State
- `~/.reddit-cli/session/` — read (not owned) by both probes; ownership lives in `src/reddit/browser.py`.
