# INFRASTRUCTURE
import asyncio
import logging
import os
import subprocess
from pathlib import Path

from pydoll.browser import Chrome
from pydoll.browser.options import ChromiumOptions

SESSION_DIR = str(Path.home() / ".reddit-mcp" / "session")
# Realistic macOS Chrome UA — replaces "HeadlessChrome" string that Reddit detects
STEALTH_UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/136.0.0.0 Safari/537.36"
)
LOGIN_URL = "https://www.reddit.com/login"
FEED_URL = "https://www.reddit.com/"
LOGIN_REDIRECT_MARKERS = ["login", "register", "account/login"]
LOGIN_TIMEOUT = 120
LOGIN_POLL_INTERVAL = 2

_browser = None
_tab = None


# FUNCTIONS

# Build Chrome options with session persistence and anti-detection
def build_options() -> ChromiumOptions:
    options = ChromiumOptions()
    if not os.environ.get("REDDIT_HEADED"):
        # --headless=new: full Blink+V8 engine, real JS, no window, no focus steal
        # --headless (old) served a no-JS shell — Reddit blocked token_v2 via that path
        options.add_argument("--headless=new")
        options.add_argument(f"--user-agent={STEALTH_UA}")
    options.add_argument(f"--user-data-dir={SESSION_DIR}")
    options.block_popups = True
    options.block_notifications = True

    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--use-gl=swiftshader")
    options.add_argument("--disable-reading-from-canvas")
    options.add_argument("--disable-features=AudioServiceOutOfProcess")
    options.webrtc_leak_protection = True

    options.browser_preferences = {
        "profile": {
            "exit_type": "Normal",
            "exited_cleanly": True,
        },
        "safebrowsing": {"enabled": True},
        "autofill": {"enabled": True},
        "search": {"suggest_enabled": True},
        "enable_do_not_track": False,
        "credentials_enable_service": True,
        "credentials_enable_autosignin": True,
    }

    return options


# Kill stale Chrome processes using our session dir
def kill_stale_chrome():
    logging.info("kill_stale_chrome: killing stale Chrome processes")
    subprocess.run(
        ["pkill", "-f", f"user-data-dir={SESSION_DIR}"],
        capture_output=True,
    )


# Get or create the global browser and tab
async def get_browser_tab():
    global _browser, _tab
    if _browser is None:
        logging.info("get_browser_tab: starting new browser")
        kill_stale_chrome()
        _browser = Chrome(build_options())
        _tab = await _browser.start()
    return _tab


# Check if Reddit session is active
async def check_login(tab) -> bool:
    logging.info("check_login: verifying Reddit session")
    await tab.go_to(FEED_URL, timeout=15)
    current = await tab.current_url
    return not any(marker in current.lower() for marker in LOGIN_REDIRECT_MARKERS)


# Wait for manual login in headed browser
async def wait_for_login(tab):
    await tab.go_to(LOGIN_URL, timeout=15)
    logging.info("Waiting for manual Reddit login...")
    elapsed = 0
    while elapsed < LOGIN_TIMEOUT:
        await asyncio.sleep(LOGIN_POLL_INTERVAL)
        elapsed += LOGIN_POLL_INTERVAL
        current = await tab.current_url
        if not any(marker in current.lower() for marker in LOGIN_REDIRECT_MARKERS):
            logging.info("Login successful.")
            return
    raise TimeoutError(f"Reddit login not completed within {LOGIN_TIMEOUT}s")


# Ensure tab is logged in, trigger manual login if needed
async def ensure_logged_in(tab):
    logging.info("ensure_logged_in: checking session state")
    if not await check_login(tab):
        await wait_for_login(tab)


# Cleanup browser on shutdown
async def close_browser():
    global _browser, _tab
    if _browser is not None:
        await _browser.stop()
        _browser = None
        _tab = None
