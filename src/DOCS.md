# src/

## Role
Package root for the Reddit CLI domain. Holds only the package marker; all logic lives in `src/reddit/` (see `src/reddit/DOCS.md`). No reason to touch this level.

## Public Interface
`__init__.py` is empty — package marker only, making `src/` importable. Entry path: `cli.py` imports `src.reddit.<module>` directly.

## Flow
No processing at this level: `cli.py` imports from `src/reddit/`, which holds the pipeline.

## Modules

None — `src/` contains no modules besides the empty package marker.

## State
None owned at this level; state lives in `src/reddit/` (see `src/reddit/DOCS.md`).
