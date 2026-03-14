# Extensive CLAUDE.md Setup

**Thread:** r/ClaudeCode — "I distilled 186+ replies from a massive X thread on 10x-ing Claude Code"
**Context:** Community debates CLAUDE.md stuffing as anti-pattern vs keeping it lean. Some say it gets stale, others say cascade-load.
**Angle:** Counter-take: extensive CLAUDE.md saves more tokens than it costs because fewer correction loops.

## Comment

I keep a pretty extensive CLAUDE.md setup, global one at ~10k tokens and per-project ones at ~5k. People say that's too much but I'd rather burn a few extra tokens per prompt than have Claude repeat the same mistakes and waste entire turns going in circles. Every rule in there exists because something went wrong once and I don't want to explain it again.

## Why it works

- 3 sentences, each adds new info
- Concrete numbers (10k, 5k tokens)
- Frames it as tradeoff (tokens upfront vs wasted turns), not as "my way is right"
- No generic closer
- Intentional typo in actual post ("claude.md" lowercase) as anti-AI signal
