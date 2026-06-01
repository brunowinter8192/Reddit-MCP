# INFRASTRUCTURE
import time


# FUNCTIONS

# Convert Unix timestamp to relative time string
def time_ago(created_utc: float) -> str:
    diff = int(time.time() - created_utc)
    if diff < 3600:
        return f"{diff // 60}m ago"
    if diff < 86400:
        return f"{diff // 3600}h ago"
    if diff < 2592000:
        return f"{diff // 86400}d ago"
    if diff < 31536000:
        return f"{diff // 2592000}mo ago"
    return f"{diff // 31536000}y ago"
