# Eyeball Test Suite — 4-Layer Information-Need Tuples

## Purpose

Bottom-up constructed test suite for intra-sub content search. Each tuple describes a realistic information need (layer 1-4) plus the gold post that answers this need. The suite is the ground truth for the pool-reduction heuristic: a good filter keeps the gold posts, a bad filter loses them.

## Methodology

Reverse-engineered from `dev/subreddit_discovery/07_pool_dump_for_eyeball_reports/claude_2026-05-27.md` (320 posts after body filter, picked subs: r/ClaudeAI, r/ClaudeCode, r/Anthropic, r/claude). Posts selected by: substantial information, clear problem-answer relationship, diverse problem types. Memes/jokes/pure announcements explicitly excluded.

## 4-Layer Model

| Layer | Content | Example |
|---|---|---|
| L1 | Concrete problem of the user | "My frontend looks like crap" |
| L2 | Question the user wants answered | "Are there CC capabilities I'm not using as a frontend dev?" |
| L3 | Sub-discovery query (layer-3-trivial, already validated) | "claude" |
| L4 | Intra-sub search query (what the user types into the search box) | "frontend design" |

Discovery query (L3) is `claude` in all tuples of this suite, because that is the user's tool. Discovered subs (always the same for this suite): `r/ClaudeAI, r/ClaudeCode, r/Anthropic, r/claude`.

---

## Tuple 1 — Workflow Structuring

| | |
|---|---|
| **L1** | I've been using CC for weeks but my workflows are ad-hoc, I get lost in the complexity and don't get the output quality I see when others show CC. |
| **L2** | How do I structure a seriously productive CC workflow with hooks, skills, agents, and CLAUDE.md? |
| **L3** | claude |
| **L4** | `claude code workflow tips` *(alternative: `claude code setup hooks skills`)* |
| **Gold** | Post 38 — "Claude Code is a Beast – Tips from 6 Months of Hardcore Use" (r/ClaudeAI, score=2313, 6 months experience, complete setup with hooks, skills auto-activation, agents, GH repo) — [permalink](https://reddit.com/r/ClaudeAI/comments/1oivjvm/) |
| **Validation** | Pending |

## Tuple 2 — Skills Selection

| | |
|---|---|
| **L1** | There are thousands of CC skills and most of them make my output worse instead of better. |
| **L2** | Which CC skills are actually worth installing? |
| **L3** | claude |
| **L4** | `best claude code skills` *(alternative: `worth installing skills`)* |
| **Gold** | Post 95 — "The Claude Code skills actually worth installing right now (March 2026)" (r/claude, score=1169, curated list of 7 skills with rationale and anti-pattern notes) — [permalink](https://reddit.com/r/claude/comments/1s51b5u/) |
| **Validation** | Pending |

## Tuple 3 — Code Navigation Performance

| | |
|---|---|
| **L1** | CC needs 30-60 seconds to find a function and often picks the wrong match (matched on comment instead of definition). |
| **L2** | Can I speed up and make CC's code navigation more precise? |
| **L3** | claude |
| **L4** | `claude code LSP` *(alternative: `enable language server`)* |
| **Gold** | Post 116 — "Enable LSP in Claude Code: code navigation goes from 30-60s to 50ms with exact results" (r/ClaudeCode, score=888, exact setup with `ENABLE_LSP_TOOL` flag, 11-languages guide link) — [permalink](https://reddit.com/r/ClaudeCode/comments/1rh5pcm/) |
| **Validation** | Pending |

## Tuple 4 — Debugging Token Waste

| | |
|---|---|
| **L1** | I'm burning through my CC quota (Pro/Max) much faster than expected and don't know where the tokens are going. |
| **L2** | How do I systematically analyze where CC is wasting my tokens? |
| **L3** | claude |
| **L4** | `claude code token usage audit` *(alternative: `claude code waste detection`)* |
| **Gold** | Post 159 — "anthropic isn't the only reason you're hitting claude code limits. i did audit of 926 sessions and found a lot of the waste was on my side" (r/ClaudeCode, score=551, builds token auditor + dashboard, identifies cache cliffs/tool-schema bloat/redundant reads, ENABLE_TOOL_SEARCH tip with concrete setting) — [permalink](https://reddit.com/r/ClaudeCode/comments/1sd8t5u/) |
| **Validation** | Pending |

## Tuple 5 — Silent Cost Bugs

| | |
|---|---|
| **L1** | My CC API bill is suddenly 10-20x higher than before even though my usage pattern stayed the same. |
| **L2** | Are there known bugs in CC that break prompt caching? |
| **L3** | claude |
| **L4** | `claude code cache bug` *(alternative: `claude code cost inflation`)* |
| **Gold** | Post 105 — "PSA: Claude Code has two cache bugs that can silently 10-20x your API costs — here's the root cause and workarounds" (r/ClaudeCode, score=1000, reverse-engineering of the binary with Ghidra+MITM, two specific bugs with GH issue numbers + workarounds) — [permalink](https://reddit.com/r/ClaudeCode/comments/1s7mitf/) |
| **Validation** | Pending |

## Tuple 6 — Billing Routing Anomalies

| | |
|---|---|
| **L1** | My Max plan shows 86%+ remaining quota, but CC reports "out of extra usage" — I somehow get rerouted to API billing without knowing why. |
| **L2** | What obscure triggers can cause CC to bypass my subscription plan? |
| **L3** | claude |
| **L4** | `claude code extra usage billing` *(alternative: `max plan out of extra usage`)* |
| **Gold** | Post 79 — "PSA: The string 'HERMES.md' in your git commit history silently routes Claude Code billing to extra usage — cost me $200" (r/ClaudeAI, score=1481, very specific bug, minimal repro, GH issue) — [permalink](https://reddit.com/r/ClaudeAI/comments/1svdm1w/) |
| **Validation** | Pending |

## Tuple 7 — Limit Workarounds Without Plan Upgrade

| | |
|---|---|
| **L1** | I hit the Pro limits every week on Wednesday and don't want to upgrade to Max. |
| **L2** | How can I offload CC's workload to other/cheaper models to stretch my Pro limits? |
| **L3** | claude |
| **L4** | `claude code cheap model delegate` *(alternative: `bypass claude code pro limit`)* |
| **Gold** | Post 63 — "I gave Claude Code a $0.02/call coworker and stopped hitting Pro limits — here's the full setup" (r/ClaudeAI, score=1775, CLI scripts delegating to Kimi-K2.5, CLAUDE.md routing rules, GH repo, concrete results) — [permalink](https://reddit.com/r/ClaudeAI/comments/1t1o43w/) |
| **Validation** | Pending |

## Tuple 8 — Off-Label Use: Binary Reverse Engineering

| | |
|---|---|
| **L1** | I'm wondering whether CC is suitable for non-typical coding tasks like binary reverse engineering or game modding. |
| **L2** | Has anyone successfully used CC for difficult reverse-engineering tasks without source/docs? |
| **L3** | claude |
| **L4** | `claude code reverse engineering` *(alternative: `claude code binary patching`)* |
| **Gold** | Post 9 — "I used Claude Code to reverse engineer a 13-year-old game binary and crack a restriction nobody had solved" (r/ClaudeAI, score=4115, Disney Infinity binary patches, exact methodology description Opus high-reasoning, 17 patches, GH repo) — [permalink](https://reddit.com/r/ClaudeAI/comments/1ru3irp/) |
| **Validation** | Pending |

## Tuple 9 — Off-Label Use: Reconstructing an Unknown DSL from Examples

| | |
|---|---|
| **L1** | I have codebases in proprietary languages with no online documentation and I'm wondering whether CC can reconstruct them. |
| **L2** | Can CC understand an unknown/proprietary programming language from code examples + spec document and build an interpreter for it? |
| **L3** | claude |
| **L4** | `claude code legacy code reverse` *(alternative: `claude reconstruct unknown language`)* |
| **Gold** | Post 11 — "I gave Claude my dead game's 30-year-old files and asked it to bring the game back to life" (r/ClaudeAI, score=3988, 1992 game resurrection, proprietary scripting language with no training data, full reconstruction of 2273 rooms, GH repo) — [permalink](https://reddit.com/r/ClaudeAI/comments/1sfsz67/) |
| **Validation** | Pending |

## Tuple 10 — Meta-Workflow: When Humans Take Over

| | |
|---|---|
| **L1** | CC builds everything I ask but doesn't make design decisions (does this look good?) and I spend hours on visual details. |
| **L2** | How have others dealt with AI being able to build everything but taste/judgment calls staying 100% with the human? |
| **L3** | claude |
| **L4** | `claude code design judgment` *(alternative: `claude code hardest part`)* |
| **Gold** | Post 107 — "4 months of Claude Code and honestly the hardest part isn't coding" (r/ClaudeAI, score=971, honest experience report on a 220k LOC iOS app, design frustration + real-user debugging) — [permalink](https://reddit.com/r/ClaudeAI/comments/1rr1069/) |
| **Validation** | Pending |

---

## Next Step — Validation Probe

For each tuple: run the L4 query in the 4 discovered subs (`restrict_sr=true`, same probe-7 params), check whether the gold post comes back and at what rank. Result per tuple:

- **HIT (Rank 1-10):** pipeline works for this information need without further filtering.
- **HIT (Rank 11-100):** pipeline finds the post but the reduction heuristic must surface it.
- **MISS:** Reddit's intra-sub search did not return the post. Possible causes: L4 query poorly formulated (test alternative wording), Reddit index gap (post exists but is not indexed), or API/UI tokenization discrepancy (see probe 6 OldThemes).

The validation-probe script (comes as the next dev/ iteration) reports per tuple the rank or MISS, plus the top-10 posts found instead of the gold post (for L4 refinement).

## Extension Ideas for the Suite

Currently 10 tuples from claude.md. Diversity gaps:
- No multi-sub tuples (all 10 expect gold in one of the 4 claude subs)
- No tuples from other pools (fastapi/rust/context_window/etc.)
- No "negative tuples" (L4 queries for which there legitimately is no gold post in the subs — test whether the pipeline honestly returns "no results" instead of garbage)

After the first validation round: possibly expand the suite to 15-20 tuples, 2-3 of them negative tests.
