---
name: reddit-research
description: Reddit Research Skill
---

# Reddit Research Skill

Research is the default mode. User gives a topic, Claude delivers insights proactively.

---

## Workflow

### Phase 1: SEARCH

User gives topic or direction. Claude acts immediately.

1. Dispatch `reddit-search` subagent with multiple query variations covering the topic
2. Include suggested subreddits if obvious, otherwise let agent discover
3. No questions back to user. Just search.

### Phase 2: READ

Claude picks the top 3-5 threads from agent results and loads them.

1. `get_post_comments(subreddit, post_id, sort_by="best", limit=50, depth=3, min_length=30)` on each
2. Read the full discussion, not just OP
3. No menu selection to the user. Claude decides which threads have substance.

**Selection criteria:**
- Score > 5 AND Comments > 10 (proven discussion)
- Selftext > 200 chars (author put effort in)
- Comments contain concrete experience, not just opinions
- Recency matters (prefer last 7 days for trends, last year for proven content)

### Phase 3: INSIGHTS

Present per thread in German:

1. **Was wird diskutiert** — concrete summary, not vague
2. **Key Insights aus den Comments** — the real value is always in comments, not OP
3. **Relevanz** — connect to user's projects/experience when possible
4. **Proactive suggestions** — "Das könntest du machen", "Das ist interessant weil", "Das widerspricht deinem Ansatz weil"

**Proactivity rules:**
- Connect findings to user's known projects (RAG stack, Reddit MCP, Claude Code setup)
- Flag when community consensus contradicts user's approach
- Highlight actionable insights, not just interesting trivia
- If a thread contains a tool/library worth checking → say so with link

**Anti-patterns:**
- "Welcher Thread interessiert dich?" — NO. Present all insights, user reacts to substance.
- "Soll ich den Thread laden?" — NO. Already loaded and summarized.
- Listing thread titles without reading them — NO. Read first, present insights.

---

## Commenting Mode

**Trigger:** User explicitly says "hier würde ich kommentieren" / "comment" / "posten" / "draft"

Only then switch to commenting workflow:

1. **READ** — Re-read thread if needed, assess gaps in discussion
2. **DRAFT** — Write comment following rules in [examples/commenting-rules.md](examples/commenting-rules.md)
3. **ITERATE** — User gives feedback, Claude adjusts (expect 3-7 rounds)
4. **POST** — `reply_to_post(subreddit, post_id, text, confirm=True)` when user confirms

Reference comments for tone calibration: [examples/](examples/)

---

## Focus Subreddits

| Category | Subreddits |
|----------|-----------|
| AI Tools | ClaudeCode, ClaudeAI, ChatGPT, OpenAI |
| Local LLMs | LocalLLaMA, ollama |
| Scraping/Automation | webscraping, playwright, selenium |
| RAG | Rag |
| Trading | algotrading, quantfinance |
| Python | python, learnpython, fastapi |
| Infra | selfhosted, homelab |

---

## MCP Tools Reference

| Phase | Tool | Purpose |
|-------|------|---------|
| SEARCH | `reddit-search` agent | Broad scan with multiple queries |
| READ | `get_post_comments` | Full thread with comments |
| READ | `get_post_comments` + `comment_id` | Focus on specific comment chain |
| COMMENT | `reply_to_post` + `confirm=True` | Post top-level comment |
| COMMENT | `reply_to_comment` + `confirm=True` | Reply to a comment |
| MONITOR | `get_user_comments` | Check own comment history |
| MONITOR | `get_inbox` | Check for replies |
