#!/usr/bin/env bash

CURR_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)

VIRTUAL_ENV_DIR="$CURR_DIR/.venv"

if [[ -f "$VIRTUAL_ENV_DIR/bin/activate" ]]; then
    source "$VIRTUAL_ENV_DIR/bin/activate"
else
    echo "Virtual environment not found. Please set up the virtual environment first."
    exit 1
fi

python3 "$CURR_DIR/leetcode_gen.py" "$@"

deactivate