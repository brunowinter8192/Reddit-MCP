#!/bin/bash
set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
VENV_DIR="$SCRIPT_DIR/.venv"

# Bootstrap venv if missing, sync deps if requirements changed
if [ ! -d "$VENV_DIR" ]; then
    python3 -m venv "$VENV_DIR"
    "$VENV_DIR/bin/pip" install -q -r "$SCRIPT_DIR/requirements.txt"
    cp "$SCRIPT_DIR/requirements.txt" "$VENV_DIR/.requirements.sha"
elif ! diff -q "$SCRIPT_DIR/requirements.txt" "$VENV_DIR/.requirements.sha" > /dev/null 2>&1; then
    "$VENV_DIR/bin/pip" install -q -r "$SCRIPT_DIR/requirements.txt"
    cp "$SCRIPT_DIR/requirements.txt" "$VENV_DIR/.requirements.sha"
fi

exec "$VENV_DIR/bin/fastmcp" run "$SCRIPT_DIR/server.py"
