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

## MCP Tools

| Tool | Purpose |
|------|---------|
| `reply_to_post` + `confirm=True` | Post top-level comment |
| `reply_to_comment` + `confirm=True` | Reply to a comment |
| `get_user_comments` | Check own comment history |
| `get_inbox` | Check for replies |
