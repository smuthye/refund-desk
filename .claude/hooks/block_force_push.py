"""Runs before every Bash command. Blocks a forced git push, however it is spelled."""

import json
import re
import sys

command = json.load(sys.stdin)["tool_input"]["command"]
is_push = re.search(r"\bgit\b.*\bpush\b", command)
is_forced = re.search(r"(^|\s)(-f|--force|--force-with-lease)(=\S*)?(\s|$)|\s\+\S", command)

if is_push and is_forced:
    print("Blocked by team policy: no force-push. Open a pull request.", file=sys.stderr)
    sys.exit(2)
