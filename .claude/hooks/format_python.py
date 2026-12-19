"""Runs after every Edit or Write. Formats the file if it is Python."""

import json
import os
import subprocess
import sys

path = json.load(sys.stdin)["tool_input"]["file_path"]
if path.endswith(".py"):
    result = subprocess.run(
        ["uv", "run", "--quiet", "ruff", "format", path],
        cwd=os.environ["CLAUDE_PROJECT_DIR"],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        print(f"ruff format failed: {result.stderr}", file=sys.stderr)
        sys.exit(2)
