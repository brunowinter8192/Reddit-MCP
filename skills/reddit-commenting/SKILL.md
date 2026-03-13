# Reddit Commenting Skill

Activate when user wants to find and comment on Reddit threads.

---

## Rules

### Identity

NEVER reference the user's GitHub repos, projects, or profiles. Real name is on GitHub. Comment as an anonymous experienced dev sharing knowledge.

### Constructive Only

Every comment gives something to the community. Share experience, answer a question, ask a meaningful follow-up. No shitposting, no empty praise, no hot takes without substance.

### Anti-Slop (Writing Rules)

Every sentence brings NEW information. If a sentence restates what the previous one said in different words, delete it.

**Forbidden patterns:**
- Colons in prose (restructure the sentence instead)
- Dashes in prose (use commas or split into two sentences)
- Long parenthetical asides (make it a separate sentence or drop it)
- Generic closers ("That's where the value compounds", "Transparency is everything", "This is the way")
- Motivational summaries at the end that restate the whole comment
- "No more X" statements
- "Always X" as one-liner slogans
- "TLDR" sections that just repeat the comment shorter
- Bullet points where prose works better (Reddit comments are conversations, not slide decks)

**Tone:** Experienced dev writing in a Slack channel. Direct, concrete, no fluff. Write like you're talking to a peer, not presenting to an audience.

**Self-check before posting:** Read every sentence. Does it add something the previous sentence didn't? If not, cut it.

---

## Workflow

### Phase 1: SCAN

Scan target subreddits for commentable threads.

**Dispatch reddit-search subagent** for broad scan:
```
Research: Find commentable threads in r/{subreddit}

Focus on: Questions with technical context, project showcases with code/links, setup descriptions, strategy discussions, "How do you..." threads.

EXCLUDE: Rants, memes, praise without substance, engagement bait, bug reports, news without discussion, achievement posts without links.

Sort: new (for fresh threads where commenting still matters)
Limit: 15-20 posts

Return: Title, Score, Comments count, Post ID, Subreddit, selftext preview
```

**Or scan directly** with MCP tools when checking 1-2 specific subreddits:
- `get_hot_posts` for trending threads
- `get_new_posts` for fresh threads (better for commenting, discussion still forming)

### Phase 2: FILTER

Present scan results to user. For each post, quick assessment:

**INCLUDE signals:**
- Question mark in title
- selftext > 200 chars (author put effort in)
- num_comments > 3 (discussion exists)
- Flair: Question, Discussion, Tutorial, Showcase
- "How do you", "What's your", "Has anyone" patterns
- GitHub/project links in selftext

**EXCLUDE signals:**
- selftext empty or < 50 chars (low effort, link-only, image post)
- Flair: Bug, Meme, Meta, Rant
- "Just wanted to share", "Am I the only one", "Unpopular opinion"
- Score > 500 with < 20 comments (viral but shallow)
- Title is a statement without invitation to discuss

User picks which thread(s) to pursue.

### Phase 3: READ

Read the selected thread in detail.

1. `get_post_comments(subreddit, post_id, sort_by="top", limit=30, depth=3)` for overview
2. Identify interesting comments worth reading fully
3. `get_post_comments(subreddit, post_id, comment_id="...", depth=5)` for focus mode on specific threads

**Assess before drafting:**
- What has already been said? Don't repeat existing comments.
- Where is a gap? What perspective is missing?
- What can we contribute from our experience?
- Is there a question nobody answered well?

Present assessment to user. User decides angle for the comment.

### Phase 4: DRAFT

Read some files from [examples/](examples/) to calibrate tone and length before writing.

Write first draft applying Anti-Slop rules.

Present draft to user. Expect 3-7 iterations. Common user feedback patterns:
- "slop" = sentence adds nothing new, cut it
- "das ist auch ai" = sounds like AI wrote it, make it more natural
- "zu lang" = trim, every paragraph should earn its place
- "kein X" = specific pattern to remove

After each round of feedback, present updated draft. Don't explain changes, just show the new version.

### Phase 5: POST

1. `reply_to_post(subreddit, post_id, text, confirm=False)` for dry-run preview
2. User confirms the preview looks right
3. `reply_to_post(subreddit, post_id, text, confirm=True)` to post
4. Report success with comment ID and permalink

---

## Focus Subreddits

Primary targets for commenting (from ALLOWED_SUBREDDITS whitelist):

| Category | Subreddits |
|----------|-----------|
| AI Tools | ClaudeCode, ClaudeAI, ChatGPT, OpenAI |
| Local LLMs | LocalLLaMA, ollama |
| Scraping/Automation | webscraping, playwright, selenium |
| RAG | Rag |
| Trading | algotrading, quantfinance |
| Python | python, learnpython, fastapi |
| Infra | selfhosted, homelab |

User can request any subreddit from the whitelist. If a subreddit is not whitelisted, inform user and suggest adding it to `src/reddit/reply_to_post.py` ALLOWED_SUBREDDITS.

---

## Reference Comments

Before drafting, read [examples/](examples/) for tone and length calibration. Each file has the thread context, the posted comment, and why it works.

---

## MCP Tools Reference

| Phase | Tool | Purpose |
|-------|------|---------|
| SCAN | `get_hot_posts` | Trending threads |
| SCAN | `get_new_posts` | Fresh threads |
| READ | `get_post_comments` | Overview (truncated at 500 chars) |
| READ | `get_post_comments` + `comment_id` | Focus mode (full text, reply chain) |
| POST | `reply_to_post` + `confirm=False` | Dry-run preview |
| POST | `reply_to_post` + `confirm=True` | Actually post |
