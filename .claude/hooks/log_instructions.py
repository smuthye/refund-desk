#!/usr/bin/env python3
"""InstructionsLoaded: record every instruction-file load event (personal diagnostics).

Log: .claude/instructions-loaded.log
"""

import datetime
import json
import os
import pathlib
import sys

event = json.load(sys.stdin)
event["logged_at"] = datetime.datetime.now().isoformat(timespec="seconds")
project = pathlib.Path(os.environ.get("CLAUDE_PROJECT_DIR", "."))
log = project / ".claude" / "instructions-loaded.log"
with log.open("a", encoding="utf-8") as f:
    f.write(json.dumps(event) + "\n")
