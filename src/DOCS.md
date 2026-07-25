# src/

## Role
Package root for the Reddit CLI domain. Holds only the package marker; all logic lives in `src/reddit/` (see `src/reddit/DOCS.md`). No reason to touch this level.

## Public Interface
`__init__.py` is empty — package marker only. Entry path: `cli.py` imports `src.reddit.<module>` directly.

## Modules

### __init__.py (0 LOC)

**Purpose:** Package marker making `src/` importable. Empty — no logic.
**Called by:** Python import machinery (`cli.py` imports `src.reddit.*`).
