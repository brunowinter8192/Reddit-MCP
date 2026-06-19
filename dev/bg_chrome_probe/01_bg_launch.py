# INFRASTRUCTURE
import asyncio
import json
import logging
import subprocess
import time
import urllib.request
from pathlib import Path

from pydoll.browser import Chrome
from pydoll.browser.options import ChromiumOptions

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

SESSION_DIR = str(Path.home() / ".reddit-cli" / "session")
REDDIT_URL = "https://www.reddit.com/"
CDP_PORT = 9300
CHROME_BINARY = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OBSERVATION_SECS = 5


# FUNCTIONS

# Kill stale Chrome processes bound to CDP_PORT or our session dir
def kill_stale_chrome():
    subprocess.run(["pkill", "-f", f"remote-debugging-port={CDP_PORT}"], capture_output=True)
    subprocess.run(["pkill", "-f", f"user-data-dir={SESSION_DIR}"], capture_output=True)
    time.sleep(1)


# Launch Chrome via open -gj (background, no focus steal) with off-screen window position
def launch_chrome_background():
    subprocess.Popen(
        [
            "open", "-g", "-j", "-a", "Google Chrome", "--args",
            f"--remote-debugging-port={CDP_PORT}",
            f"--user-data-dir={SESSION_DIR}",
            "--window-position=-32000,-32000",
            "--window-size=1280,720",
            "--disable-blink-features=AutomationControlled",
            "--use-gl=swiftshader",
            "--disable-reading-from-canvas",
            "--disable-features=AudioServiceOutOfProcess",
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    logging.info(f"launch_chrome_background: open -gj dispatched, port={CDP_PORT}")


# Poll CDP /json/version until Chrome is up; return WebSocket debugger URL
def wait_for_cdp(port=CDP_PORT, timeout=25) -> str:
    url = f"http://127.0.0.1:{port}/json/version"
    logging.info(f"wait_for_cdp: polling {url}")
    for attempt in range(timeout):
        try:
            with urllib.request.urlopen(url, timeout=2) as r:
                data = json.loads(r.read())
                ws_url = data["webSocketDebuggerUrl"]
                logging.info(f"wait_for_cdp: up after {attempt + 1}s — {ws_url}")
                return ws_url
        except Exception:
            time.sleep(1)
    raise TimeoutError(f"Chrome CDP not up on port {port} after {timeout}s")


# Build minimal ChromiumOptions (no headless, no binary launch — connect-only)
def build_options() -> ChromiumOptions:
    options = ChromiumOptions()
    options.headless = False
    return options


# Extract token_v2 cookie value from tab
async def get_token_v2(tab) -> str:
    cookies = await tab.get_cookies()
    for cookie in cookies:
        if cookie.get("name") == "token_v2":
            return cookie.get("value", "")
    return ""


# ORCHESTRATOR

async def bg_launch_workflow(ws_url: str):
    logging.info("bg_launch_workflow: attaching to Chrome via CDP")
    browser = Chrome(build_options(), connection_port=CDP_PORT)
    # browser.connect() does tabs[0] which fails when Chrome started with -j (no initial page).
    # Use _setup_ws_address() directly, then create a fresh page tab via CDP.
    await browser._setup_ws_address(ws_url)
    logging.info("bg_launch_workflow: CDP connection established; opening Reddit tab")
    tab = await browser.new_tab(url=REDDIT_URL)

    token = await get_token_v2(tab)

    if token:
        prefix = token[:12]
        length = len(token)
        print(f"\n✓ token_v2 obtained — length={length}, prefix={prefix}...")
    else:
        print("\n✗ token_v2 NOT found in cookies (session not logged in?)")

    print(f"  Keeping browser alive {OBSERVATION_SECS}s — observe for focus steal / window pop...")
    await asyncio.sleep(OBSERVATION_SECS)

    logging.info("bg_launch_workflow: closing browser via CDP")
    try:
        await browser.stop()
        logging.info("bg_launch_workflow: browser.stop() succeeded")
    except Exception as exc:
        logging.warning(f"bg_launch_workflow: browser.stop() raised {exc} — pkill fallback")
        subprocess.run(["pkill", "-f", f"remote-debugging-port={CDP_PORT}"], capture_output=True)

    return token


def main():
    print("=== bg_chrome_probe: Wiring B — open -gj + browser.connect() ===\n")

    kill_stale_chrome()
    launch_chrome_background()
    ws_url = wait_for_cdp()

    token = asyncio.run(bg_launch_workflow(ws_url))

    if token:
        print("\nRESULT: SUCCESS — token_v2 minted via background Chrome")
    else:
        print("\nRESULT: FAILED — token_v2 not found")


if __name__ == "__main__":
    main()
