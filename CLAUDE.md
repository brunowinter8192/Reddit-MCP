# Reddit MCP Server

Reddit API integration for searching, browsing, and commenting.

## Sources of Truth

| Source | Purpose | Location |
|--------|---------|----------|
| Endpoints.md | Request parameters, URL patterns | `API/Endpoints.md` |
| Reddit Wiki | Response schemas, object fields | https://github.com/reddit-archive/reddit/wiki/json |
| Existing Code | Currently used fields, patterns | `src/reddit/*.py` |
| RAG Collection | Reddit REST API structures | Collection: `Reddit` |

## Project Structure

```
Reddit/
├── server.py
├── mcp-start.sh
├── requirements.txt
├── README.md                       → [Setup & External Docs](README.md)
├── src/
│   └── reddit/                     → [DOCS.md](src/reddit/DOCS.md)
```
