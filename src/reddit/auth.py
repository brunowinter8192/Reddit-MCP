# INFRASTRUCTURE
import os

DEFAULT_USER_AGENT = "MCP-Reddit/1.0 (Read-Only)"


# ORCHESTRATOR
def get_headers() -> dict:
    return build_headers()


# FUNCTIONS

# Build headers for read-only API requests
def build_headers() -> dict:
    user_agent = os.environ.get("REDDIT_USER_AGENT", DEFAULT_USER_AGENT)
    return {"User-Agent": user_agent}
