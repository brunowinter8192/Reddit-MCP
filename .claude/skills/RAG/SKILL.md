---
name: RAG
description: Vector search over indexed documents
---

# RAG MCP Tools

## Available Tools

| Tool | Purpose |
|------|---------|
| `mcp__rag__search` | Semantic search over documents |
| `mcp__rag__search_keyword` | BM25 keyword search for exact terms |
| `mcp__rag__list_collections` | List all indexed collections |
| `mcp__rag__list_documents` | List documents in a collection |
| `mcp__rag__read_document` | Read continuous text from a chunk position |

---

## Tool: `mcp__rag__search`

Semantic search over indexed documents using vector embeddings.

---

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `query` | string | Yes | Search query (natural language) |
| `collection` | string | Yes | Collection to search in (use list_collections to see available) |
| `top_k` | int | No | Number of results (1-20, default: 5) |
| `document` | string | No | Filter by document (e.g. "chapter1.md") |
| `neighbors` | int | No | Include N chunks before/after each match for context (0-2, default: 0) |

---

## When to Use

Use RAG search when:
- User asks about content in indexed documents
- User needs specific information from the knowledge base
- Answering questions that require document context

Do NOT use when:
- Information is in codebase files (use Grep/Read instead)
- User asks about general knowledge (use your training data)
- Document hasn't been indexed yet

---

## Examples

### Basic Search
```
mcp__rag__search(query="TPC-H benchmark performance", top_k=3)
```

### Filter by Collection
```
mcp__rag__search(query="pricing requirements", collection="specification")
```

### Filter by Document
```
mcp__rag__search(query="query execution", collection="specification", document="specification.md")
```

---

## Multi-Citation Search Strategy

**When:** Collection has > 200 chunks OR user needs a comprehensive answer (not just a quick lookup).

**Problem:** Single search with top_k=5, picking the first decent hit = incomplete answers. Large documents contain relevant information at MULTIPLE locations.

**Strategy: 3 parallel searches, then rank transparently.**

### Step 1: Three Parallel Searches

```
# 1. Semantic search (natural language)
mcp__rag__search(query="original question", collection="...", top_k=10)

# 2. Keyword search (exact terms, technical names)
mcp__rag__search_keyword(query="specific_term exact_phrase", collection="...", top_k=10)

# 3. Semantic search, rephrased (different angle)
mcp__rag__search(query="rephrased question with synonyms", collection="...", top_k=10)
```

### Step 2: Deduplicate + Rank

From ~30 results, extract unique relevant hits. Rank by content fit, not just score.

### Step 3: Present with Citations

```
Hit 1 (best match): Document X, Chunk 42 -- "direct quote or summary..."
Hit 2: Document Y, Chunk 108 -- "related context..."
Hit 3: Document X, Chunk 200 -- "supplementary detail..."
```

User sees ALL relevant locations and decides which to explore further (via `read_document`).

### BAD vs GOOD

| BAD | GOOD |
|-----|------|
| 1 search, top_k=5 | 3 searches (semantic + keyword + rephrased), top_k=10 |
| First hit = THE answer | All hits ranked with citations |
| No transparency | User sees source locations |
| Misses related sections | Catches different phrasings and cross-references |

---

## Output Format

```
--- Result 1 (score: 0.7421) ---
Collection: specification | Document: specification.md
[content snippet, max 500 chars]

--- Result 2 (score: 0.6812) ---
Collection: specification | Document: specification.md
[content snippet, max 500 chars]
```

---

## Score Interpretation

| Score | Meaning |
|-------|---------|
| > 0.7 | High relevance |
| 0.5 - 0.7 | Moderate relevance |
| < 0.5 | Low relevance |

---

## Data Structure

```
data/documents/
  {collection}/           <- Filter with collection="..."
    raw/
      {document}.md       <- Original from MinerU
    {document}.md         <- Cleaned version (indexed)
    chunks.json           <- Chunked for indexing
```

---

## Indexed Collections

Use `mcp__rag__list_collections` to see available collections.

---

## Tool: `mcp__rag__search_keyword`

BM25 keyword search for exact term matches. Complements semantic `search`.

**Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `query` | string | Yes | Exact keywords to search for (e.g. "l_suppkey", "TPC-H") |
| `collection` | string | Yes | Collection to search in |
| `top_k` | int | No | Number of results (1-20, default: 5) |
| `document` | string | No | Filter by document name |

**When to use instead of `search`:**
- Technical terms, column names, function names
- Exact phrases that semantic search might miss
- Abbreviations, acronyms, identifiers

**Example:**
```
mcp__rag__search_keyword(query="newClientOrderId", collection="Binance", top_k=5)
```

---

## Tool: `mcp__rag__read_document`

Read continuous text from a document starting at a specific chunk. Use after search to read more context around a found chunk.

**Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `collection` | string | Yes | Collection name |
| `document` | string | Yes | Document name (e.g. "chapter1.md") |
| `start_chunk` | int | Yes | Chunk index to start reading from |
| `num_chunks` | int | No | Number of chunks to read (1-20, default: 5) |

**When to use:**
- After search found a relevant chunk — read surrounding context
- When a single chunk is too short to understand the full section
- Sequential reading through a document section

**Example:**
```
# Search found relevant hit at chunk 42
mcp__rag__read_document(collection="Binance", document="Trading_Endpoints.md", start_chunk=40, num_chunks=5)
```

---

## Tool: `mcp__rag__list_collections`

List all indexed collections with chunk counts.

**Parameters:** None

**Example:**
```
mcp__rag__list_collections()
```

**Output:**
```
Indexed Collections:

  specification (402 chunks)
```

---

## Tool: `mcp__rag__list_documents`

List all documents in a collection with chunk counts.

**Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `collection` | string | Yes | Collection name |

**Example:**
```
mcp__rag__list_documents(collection="specification")
```

**Output:**
```
Documents:

  specification.md (402 chunks)
```
