---
name: reddit-commenting
description: See ~/.claude/shared-rules/global/cli-skills.md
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

Invoked via the `reddit-cli` wrapper (installed at `~/.local/bin/reddit-cli`, in PATH):

```bash
# Post top-level comment (omit --confirm for dry-run preview)
reddit-cli reply_to_post <subreddit> <post_id> "<text>" --confirm

# Reply to a comment
reddit-cli reply_to_comment <subreddit> <comment_id> "<text>" --confirm

# Check own comment history
reddit-cli get_user_comments <username>

# Check for replies
reddit-cli get_inbox --where inbox
```
