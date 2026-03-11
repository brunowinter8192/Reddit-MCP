# CLAUDE.MD - MCP Server Engineering Reference

## CODE PRINCIPLES

**LEAN** | **SOLID** | **DRY** | **KISS** | **YAGNI**
Long-term thinking. Brutal honesty. No overengineering.

---

## SOURCES OF TRUTH

**CRITICAL:** Before implementing API-related features, ALWAYS verify against these sources.

| Source | Purpose | Location |
|--------|---------|----------|
| Endpoints.md | Request parameters, URL patterns | `/API/Endpoints.md` |
| Reddit Wiki | Response schemas, object fields | https://github.com/reddit-archive/reddit/wiki/json |
| Existing Code | Currently used fields, patterns | `src/reddit/*.py` |

**Verification Order:**
1. Check existing code for patterns
2. **curl the API endpoint** to inspect the actual response schema before implementing
3. Verify fields against Reddit Wiki
4. Cross-reference with Endpoints.md for request structure

**API Response Verification — HARD BLOCKER:**

**STOP. Do NOT write code that uses an API field until you have seen it in a real curl response.**

This is not optional. This is not "check if you have time". This is a gate:
- Planning to use `created_utc`? → curl first, confirm it exists and check its type
- Planning to use `link_flair_text`? → curl first, confirm it's not null/missing
- Planning to add a new formatter? → curl the endpoint, inspect the full response shape

**Workflow:** curl → see the field → confirm type → THEN implement.
**Without curl proof:** Do not proceed. Ask user for guidance instead.

**curl Template (comments endpoint):**
```bash
curl -s "https://www.reddit.com/r/{subreddit}/comments/{post_id}.json?limit=2&depth=1&raw_json=1" \
  -H "User-Agent: test" | python3 -c "
import json, sys
data = json.load(sys.stdin)
obj = data[1]['data']['children'][0]['data']  # first comment
for k in sorted(obj.keys()):
    print(f'{k}: {type(obj[k]).__name__} = {repr(obj[k])[:80]}')
"
```

**curl Template (search/listing endpoint):**
```bash
curl -s "https://www.reddit.com/r/{subreddit}/hot.json?limit=1&raw_json=1" \
  -H "User-Agent: test" | python3 -c "
import json, sys
data = json.load(sys.stdin)
obj = data['data']['children'][0]['data']  # first post
for k in sorted(obj.keys()):
    print(f'{k}: {type(obj[k]).__name__} = {repr(obj[k])[:80]}')
"
```

---

## CRITICAL STANDARDS

- NO comments inside function bodies (only function header comments + section markers)
- NO test files in root (ONLY in debug/ folders - root or per-module)
- NO debug/ or logs/ folders in version control (MUST be in .gitignore)
- NO emojis in production code, READMEs, DOCS.md, logs
- ALWAYS keep script console output concise

**Type hints:** RECOMMENDED but optional

**Fail-Fast:** Let exceptions fly. No try-catch that silently swallows errors affecting business logic. Script must fail if it cannot fulfill its purpose.

---

## server.py PATTERN

**CRITICAL:** server.py is the orchestrator. Only imports and tool definitions.

```python
# INFRASTRUCTURE
from typing import Annotated, Literal
from fastmcp import FastMCP
from pydantic import Field

from src.domain.tool_one import tool_one_workflow
from src.domain.tool_two import tool_two_workflow

mcp = FastMCP("ServerName")


# TOOLS

@mcp.tool
def tool_one(
    param: Annotated[str, Field(description="Parameter description with example")]
) -> dict:
    """Use when user asks for X. Good for Y, Z use cases."""
    return tool_one_workflow(param)


@mcp.tool
def tool_two(
    param: Annotated[str, Field(description="Parameter description")],
    option: Annotated[
        Literal["opt_a", "opt_b", "opt_c"],
        Field(description="Explain each option: opt_a (meaning), opt_b (meaning), opt_c (meaning)")
    ] = "opt_a"
) -> dict:
    """Use when user needs specific functionality. Helps with A, B scenarios."""
    return tool_two_workflow(param, option)


if __name__ == "__main__":
    mcp.run()
```

**Rules:**
- NO business logic in server.py
- Each tool delegates to module orchestrator
- All parameters use Annotated + Field
- Literal for enum-like choices with clear descriptions

---

## MODULE PATTERN (src/domain/tool_name.py)

**CRITICAL:** Each module follows INFRASTRUCTURE → ORCHESTRATOR → FUNCTIONS

```python
# INFRASTRUCTURE
import requests
from typing import Literal

API_BASE = "https://api.example.com"
RESULTS_LIMIT = 20


# ORCHESTRATOR
def tool_name_workflow(param: str, option: str = "default") -> dict:
    raw_data = fetch_data(param, option)
    return format_response(raw_data)


# FUNCTIONS

# Fetch data from external API
def fetch_data(param: str, option: str) -> dict:
    url = f"{API_BASE}/endpoint"
    response = requests.get(url, params={"q": param})
    response.raise_for_status()
    return response.json()


# Transform raw API response into clean output
def format_response(raw_data: dict) -> dict:
    return {
        "field_one": raw_data["nested"]["field"],
        "field_two": raw_data.get("optional", "")
    }
```

**Section definitions:**

**INFRASTRUCTURE:**
- Imports and constants
- NO functions
- NO logic

**ORCHESTRATOR:**
- ONE function (named: tool_name_workflow)
- Called by server.py tool definition
- Calls internal functions in sequence
- ZERO functional logic (only function composition)

**FUNCTIONS:**
- Ordered by call sequence
- One responsibility each
- Function header comment (one line describing WHAT)
- NO inline comments

---

## TOOL PARAMETER DESIGN

**CRITICAL:** Parameters must be intuitive for LLM understanding

### Two-Layer Documentation (NO DUPLICATION)

**Field Description** = Technical parameter details (what, how, format)
**Docstring** = Semantic use cases (when, why to use this tool)

```python
@mcp.tool
def search_repos(
    query: Annotated[str, Field(description="Search query with GitHub qualifiers (e.g., 'machine learning stars:>100 language:python')")],
    sort_by: Annotated[
        Literal["stars", "forks", "updated", "best_match"],
        Field(description="Sort results by: stars (popularity), forks, updated (recent activity), or best_match (relevance)")
    ] = "best_match"
) -> dict:
    """Use when user asks to find projects, libraries, frameworks on GitHub. Good for brainstorming, discovering alternatives, finding popular implementations."""
    return search_repos_workflow(query, sort_by)
```

**Field tells LLM:** "How do I fill this parameter?"
**Docstring tells LLM:** "When should I call this tool?"

### Annotated + Field Pattern
```python
param: Annotated[str, Field(description="Clear explanation with example")]
```

### Field Description Guidelines
1. **Explain format:** What structure does this parameter expect?
2. **Provide examples:** (e.g., 'octocat', 'src/main.py')
3. **Clarify options:** For Literal types, explain each option
4. **Show syntax:** For query parameters, show expected format

**Good:**
```python
query: Annotated[str, Field(description="Search query with qualifiers (e.g., 'machine learning stars:>100 language:python')")]
```

**Bad:**
```python
query: str  # No description, LLM guesses
```

### Docstring Guidelines
1. **Start with "Use when..."** - Clear trigger condition
2. **Describe user intent** - What is user trying to achieve?
3. **List use cases** - Brainstorming, finding examples, etc.
4. **NO parameter descriptions** - Already in Field

**Good:**
```python
"""Use when user needs specific code examples, implementation patterns, or wants to see how others solved a problem."""
```

**Bad:**
```python
"""Search code across GitHub repositories."""  # Too vague, no use case guidance
```

### Literal Types for Constrained Choices
```python
sort_by: Annotated[
    Literal["stars", "forks", "updated", "best_match"],
    Field(description="Sort results by: stars (popularity), forks (fork count), updated (recent activity), or best_match (relevance)")
] = "best_match"
```

**Rules:**
- Always explain what each option means
- Provide sensible defaults
- Keep options limited (3-5 max)

---

## TOOL OUTPUT DESIGN

**CRITICAL:** Output must enable direct tool chaining

### Return Structure
```python
{
    "total_count": 150,
    "items": [
        {
            "owner": "octocat",           # For direct API calls
            "repo": "Hello-World",        # For direct API calls
            "full_name": "octocat/Hello-World",
            "description": "My first repo",
            "stars": 1500,
            "html_url": "https://github.com/..."
        }
    ]
}
```

**Principles:**
- Include all fields needed for next tool call
- Avoid nested structures when possible
- Consistent field names across tools
- Human-readable + machine-parseable

### Large Response Handling
When responses exceed context limits:

```python
MAX_CHARS = 1000

def format_response(data: dict) -> dict:
    formatted = transform(data)

    if len(str(formatted)) > MAX_CHARS:
        truncated = truncate_to_safe_size(formatted)
        return {
            "data": truncated,
            "truncated": True,
            "warning": "Response truncated. Use pagination or filters to narrow results."
        }

    return {
        "data": formatted,
        "truncated": False,
        "warning": None
    }
```

---

## TOOL SEPARATION PRINCIPLE

**CRITICAL:** One tool = One responsibility. No multi-mode tools.

**BAD:**
```python
@mcp.tool
def search(
    query: str,
    search_type: Literal["repos", "code", "users"]  # Too complex
) -> dict:
    ...
```

**GOOD:**
```python
@mcp.tool
def search_repos(query: str) -> dict:
    ...

@mcp.tool
def search_code(query: str) -> dict:
    ...

@mcp.tool
def search_users(query: str) -> dict:
    ...
```

**Rationale:**
- LLM makes intuitive choice based on task
- No ambiguity about tool purpose
- Each tool has focused parameters
- Easier to maintain and test

**EXCEPTION:** Do NOT create a new tool when an existing tool can cover the use case with a new parameter. Parameters extend tools; new tools serve new responsibilities.

**BAD:**
```python
get_post_details(...)   # body only
get_post_comments(...)  # body + comments
```

**GOOD:**
```python
get_post_comments(include_comments=False)  # same tool, parameter controls scope
```

---

## ERROR HANDLING

**IMPORTANT:** Fail-fast philosophy

### When to use try-catch
**ALLOWED:**
- Retry logic with exponential backoff
- Graceful degradation with explicit logging
- Resource cleanup (files, connections)
- Converting exceptions to domain errors

**PROHIBITED:**
- Silently swallowing errors
- Generic `except Exception: pass`
- Hiding failures that affect business logic

### API Error Pattern
```python
# Let requests handle HTTP errors
response = requests.get(url, headers=headers)
response.raise_for_status()  # Raises on 4xx/5xx
return response.json()
```

FastMCP handles exceptions and communicates errors to client.

---

## DOCUMENTATION STRUCTURE

### Hierarchy

```
Project/           -> README.md (tree + [See DOCS.md] links)
└── src/domain/    -> DOCS.md (module-level docs)
    └── subdir/    -> DOCS.md (function-level tables, if applicable)
```

**Principle:** README stops where DOCS begins. No redundancy.

---

### README.md (root level)

**Purpose:** High-level overview with tree linking to DOCS.md

**Required Sections:**

#### 1. Title + Description
Server name as H1, one-liner description.

#### 2. Directory Structure
Tree showing root-level files AND directories with `[See DOCS.md]` links:

```
ServerName/
    server.py
    README.md
    CLAUDE.md
    requirements.txt
    .mcp.json
    src/domain/                          [See DOCS.md](src/domain/DOCS.md)
```

**Rule:** Only root-level files. Module details belong in DOCS.md.

#### 3. Setup
Installation and registration instructions.

#### 4. Environment Variables
Table with variable descriptions.

---

### DOCS.md (directory level)

**Purpose:** Module-level documentation per domain folder.

**Location:** src/domain_name/DOCS.md

**Required Sections:**

#### 1. Title + Description
Domain name as H1, one-liner purpose.

#### 2. Directory Structure (optional)
Tree showing files in directory. Subdirectories get `[See DOCS.md]` links.

#### 3. Module Documentation
Per module (`## module_name.py`) with Purpose/Input/Output:

```markdown
## search_posts.py

**Purpose:** Global search across all Reddit posts.
**Input:** Query string, sort option, time filter, limit.
**Output:** Formatted text listing of matching posts.
```

**Rules:**
- NO function-level documentation at this level
- Purpose/Input/Output per module only
- Describe WHAT not HOW

---

### DOCS.md (subdirectory level, if applicable)

**Purpose:** Function-level documentation for helper modules.

**Format:** Tables with Function | Description columns.

```markdown
## tree.py

| Function | Description |
|----------|-------------|
| `build_tree()` | Build tree from DataFrame |
| `extract_nodes()` | Get all nodes as flat list |
```

---

## MCP Server Process

**Server name:** `reddit` (via plugin `reddit@brunowinter-plugins`)
**Process runs from:** `~/.claude/plugins/cache/brunowinter-plugins/reddit/1.0.0/`

**Find running server:**
```bash
ps aux | grep "fastmcp.*reddit" | grep -v grep
```

**Kill server (force restart):**
```bash
pkill -f "fastmcp.*reddit"
```

After kill: next CC session auto-starts the server with fresh code from cache.

**mcp-start.sh dependency sync:** The startup script checks if `requirements.txt` changed since last venv setup by diffing against a saved copy in `.venv/.requirements.sha`. If changed, it runs `pip install -q -r requirements.txt` automatically. This prevents "module not found" crashes when new dependencies are added. Pattern should be used in all MCP plugin startup scripts.

---

## CLAUDE CODE INTEGRATION (.mcp.json)

**CRITICAL:** Each MCP server needs .mcp.json for Claude Code registration.

### Structure
```json
{
  "mcpServers": {
    "server_name": {
      "command": "/absolute/path/to/venv/bin/fastmcp",
      "args": ["run", "/absolute/path/to/server.py"],
      "env": {
        "API_TOKEN": "${API_TOKEN}"
      }
    }
  }
}
```

### Rules

**CRITICAL:**
- ALL paths MUST be absolute (no relative paths)
- command: Absolute path to fastmcp executable in venv
- args: ["run", "/absolute/path/to/server.py"]
- NO cwd field (unreliable in Claude Code)

**BAD:**
```json
{
  "args": ["run", "server.py"],
  "cwd": "/path/to/project"
}
```

**GOOD:**
```json
{
  "args": ["run", "/full/path/to/server.py"]
}
```

**Environment Variables:**
- Use ${VAR_NAME} syntax for secrets
- Never hardcode tokens/keys
- Optional field if no env vars needed

**Verification:**
```bash
claude mcp list
```

---

## NAMING CONVENTIONS

**server.py:** Always named server.py
**Domain folders:** src/domain_name/ (snake_case, descriptive)
**Modules:** src/domain/tool_name.py (snake_case, matches tool name)
**Package markers:** src/__init__.py and src/domain/__init__.py (required for imports)
**Orchestrator function:** tool_name_workflow()
**MCP tool function:** @mcp.tool def tool_name()
**Documentation:** src/domain/DOCS.md (one per domain)

**Examples:**
- src/scraper/search_web.py → search_web_workflow() → @mcp.tool def search_web()
- src/scraper/scrape_urls.py → scrape_urls_workflow() → @mcp.tool def scrape_urls()
- src/searxng/settings.yml → configuration for SearXNG instance

---

## BROWSER SESSION

**CRITICAL:** Never start a manual headed Chrome instance (`REDDIT_HEADED=1`) while the MCP server is running.

- pydoll uses a shared session directory (`~/.reddit-mcp/session/`) and a single Chrome debug port
- A second Chrome instance on the same session dir kills the MCP server's connection
- For profile checks, shadowban verification, or any browser-based inspection: use the API tools (`get_user_comments`, `get_user_posts`) instead of opening a browser

---

## WRITE OPERATIONS TESTING

**CRITICAL:** When testing write operations (POST /api/comment, POST /api/del, or any future write endpoint):

- **ALWAYS ask the user** which post/subreddit to use for testing
- **NEVER use random post IDs** — the comment is posted under the user's real account
- **Prefer user's own posts** or dedicated test subreddits (e.g., r/test)

---

## COMPLIANCE

Scripts in `debug/` folders (root-level or per-module) are exempt from CLAUDE.md compliance requirements.

All other code must follow these standards strictly.

---

## AUTOMATION FILES

Inventory of all automation files in this project. Referenced by iterative-dev SKILL.md for improvements.

| Type | File | Purpose |
|------|------|---------|
| Skill (Orchestrator) | `.claude/skills/iterative-dev/SKILL.md` | PLAN-IMPLEMENT-RECAP-IMPROVE-CLOSING cycle |
| Skill (Domain) | `.claude/skills/reddit/SKILL.md` | Reddit MCP strategy + subagent dispatch |
| Skill (Subagent) | `.claude/skills/agent-reddit-search/SKILL.md` | Tool reference for reddit-search agent |
| Agent | `.claude/agents/reddit-search.md` | Reddit research subagent (search + comments) |
| Agent | `.claude/agents/code-investigate-specialist.md` | Codebase exploration subagent |
| Plugin Manifest | `.claude-plugin/plugin.json` | Plugin registration (skills, agents, mcpServers) |
| Plugin Manifest | `.claude-plugin/marketplace.json` | Marketplace metadata |
| Plugin Script | `mcp-start.sh` | Startup script (venv bootstrap + fastmcp) |
| Plugin Distribution | `skills/`, `agents/` | Copies synced from `.claude/` via pre-commit hook |

### Agent Tool Name Convention

**CRITICAL:** Agent frontmatter `tools:` must use full plugin-prefixed names.

- **Correct:** `mcp__plugin_reddit_reddit__search_posts`
- **Wrong:** `mcp__reddit__search_posts` (this is the .mcp.json format, not plugin)

**Format:** YAML list with `-` prefix, not comma-separated.

```yaml
tools:
  - mcp__plugin_reddit_reddit__search_posts
  - mcp__plugin_reddit_reddit__get_post_comments
```

**Why:** Mismatched tool names = agent gets 0 tool access = hallucinated output.
**Reference:** `github/agents/github-search.md` for correct format.
