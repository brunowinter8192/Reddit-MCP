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

STEALTH_UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/136.0.0.0 Safari/537.36"
)


# ORCHESTRATOR

def main():
    print_banner()
    kill_stale_chrome()
    token = asyncio.run(run_probe())
    report_result(token)


# FUNCTIONS

def print_banner():
    print("=== auth/headless_new: --headless=new stealth test ===\n")


def kill_stale_chrome():
    subprocess.run(["pkill", "-f", f"user-data-dir={SESSION_DIR}"], capture_output=True)


async def run_probe():
    browser, tab = await start_and_navigate()
    current_url = await tab.current_url
    logging.info(f"run_probe: landed on {current_url}")
    token = await get_token_v2(tab)
    report_token(token, current_url)
    await close_browser(browser)
    return token


async def start_and_navigate():
    logging.info("run_probe: launching Chrome with --headless=new")
    browser = Chrome(build_headless_options())
    tab = await browser.start()
    logging.info(f"run_probe: navigating to {REDDIT_URL}")
    await tab.go_to(REDDIT_URL, timeout=20)
    return browser, tab


def build_headless_options() -> ChromiumOptions:
    options = ChromiumOptions()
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


async def get_token_v2(tab) -> str:
    cookies = await tab.get_cookies()
    for cookie in cookies:
        if cookie.get("name") == "token_v2":
            return cookie.get("value", "")
    return ""


def report_token(token: str, current_url: str) -> None:
    if token:
        print(f"\n✓ token_v2 obtained — length={len(token)}, prefix={token[:12]}...")
    else:
        print(f"\n✗ token_v2 NOT found — landed on {current_url}")
        print("  (Reddit may have served no-JS shell or login redirect)")


async def close_browser(browser) -> None:
    logging.info("run_probe: closing browser")
    await browser.stop()


def report_result(token: str) -> None:
    if token:
        print("\nRESULT: SUCCESS — --headless=new mints token_v2")
    else:
        print("\nRESULT: FAILED — token_v2 absent in --headless=new mode")


if __name__ == "__main__":
    main()
