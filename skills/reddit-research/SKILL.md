---
name: reddit-commenting
description: Reddit commenting workflow and tone calibration
---

# Reddit Commenting Skill

**Trigger:** User explicitly says "hier würde ich kommentieren" / "comment" / "posten" / "draft"

Only then switch to commenting workflow:

1. **READ** — Re-read thread if needed, assess gaps in discussion
2. **DRAFT** — Write comment following rules in [examples/commenting-rules.md](examples/commenting-rules.md)
3. **ITERATE** — User gives feedback, Claude adjusts (expect 3-7 rounds)
4. **POST** — `reply_to_post(subreddit, post_id, text, confirm=True)` when user confirms

Reference comments for tone calibration: [examples/](examples/)

## CLI Tools

```bash
# Post top-level comment (omit --confirm for dry-run preview)
/Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/MCP/Reddit/.venv/bin/python \
  /Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/MCP/Reddit/cli.py \
  reply_to_post <subreddit> <post_id> "<text>" --confirm

# Reply to a comment
/Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/MCP/Reddit/.venv/bin/python \
  /Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/MCP/Reddit/cli.py \
  reply_to_comment <subreddit> <comment_id> "<text>" --confirm

# Check own comment history
/Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/MCP/Reddit/.venv/bin/python \
  /Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/MCP/Reddit/cli.py \
  get_user_comments <username>

# Check for replies
/Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/MCP/Reddit/.venv/bin/python \
  /Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/MCP/Reddit/cli.py \
  get_inbox --where inbox
```
