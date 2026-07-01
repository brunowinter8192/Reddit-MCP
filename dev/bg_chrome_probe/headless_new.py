# INFRASTRUCTURE
import asyncio
import logging
import subprocess
from pathlib import Path

from pydoll.browser import Chrome
from pydoll.browser.options import ChromiumOptions

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

SESSION_DIR = str(Path.home() / ".reddit-cli" / "session")
REDDIT_URL = "https://www.reddit.com/"

# Realistic macOS Chrome UA — avoids "HeadlessChrome" UA string that Reddit can detect
STEALTH_UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/136.0.0.0 Safari/537.36"
)


# FUNCTIONS

# Kill any stale Chrome holding our session dir
def kill_stale_chrome():
    subprocess.run(["pkill", "-f", f"user-data-dir={SESSION_DIR}"], capture_output=True)


# Build ChromiumOptions for --headless=new stealth mode
def build_headless_options() -> ChromiumOptions:
    options = ChromiumOptions()
    # --headless=new: full V8 + Blink engine, real JS execution, no window
    # Must NOT use options.headless=True — that adds old --headless (no-JS shell mode)
    options.add_argument("--headless=new")
    options.add_argument(f"--user-data-dir={SESSION_DIR}")
    options.add_argument("--window-size=1280,720")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument(f"--user-agent={STEALTH_UA}")
    options.add_argument("--use-gl=swiftshader")
    options.add_argument("--disable-reading-from-canvas")
    options.add_argument("--disable-features=AudioServiceOutOfProcess")
    options.block_popups = True
    options.block_notifications = True
    options.webrtc_leak_protection = True
    options.browser_preferences = {
        "profile": {"exit_type": "Normal", "exited_cleanly": True},
    }
    return options


# Extract token_v2 cookie value; return empty string if absent
async def get_token_v2(tab) -> str:
    cookies = await tab.get_cookies()
    for cookie in cookies:
        if cookie.get("name") == "token_v2":
            return cookie.get("value", "")
    return ""


# ORCHESTRATOR

async def headless_new_workflow():
    logging.info("headless_new_workflow: launching Chrome with --headless=new")
    browser = Chrome(build_headless_options())
    tab = await browser.start()

    logging.info(f"headless_new_workflow: navigating to {REDDIT_URL}")
    await tab.go_to(REDDIT_URL, timeout=20)

    current_url = await tab.current_url
    logging.info(f"headless_new_workflow: landed on {current_url}")

    token = await get_token_v2(tab)

    if token:
        print(f"\n✓ token_v2 obtained — length={len(token)}, prefix={token[:12]}...")
    else:
        print(f"\n✗ token_v2 NOT found — landed on {current_url}")
        print("  (Reddit may have served no-JS shell or login redirect)")

    logging.info("headless_new_workflow: closing browser")
    await browser.stop()

    return token


def main():
    print("=== bg_chrome_probe/headless_new: --headless=new stealth test ===\n")
    kill_stale_chrome()
    token = asyncio.run(headless_new_workflow())

    if token:
        print("\nRESULT: SUCCESS — --headless=new mints token_v2")
    else:
        print("\nRESULT: FAILED — token_v2 absent in --headless=new mode")


if __name__ == "__main__":
    main()
