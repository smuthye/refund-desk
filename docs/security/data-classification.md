# Data classification

All data in this repo is synthetic, but it is handled as if it were real.

| Class | Examples | Rule | Enforced by |
|---|---|---|---|
| Restricted | `.env`, `.env.*`, `config/*.secrets.yaml` | Never committed. No tool, including Claude, reads them. | `.gitignore`; Claude Code permission deny rules (ADR-0001) |
| Confidential (personal data) | Raw customer files: `data/fixtures/customers.json`, `data/generated/customers.json` | Claude does not open raw customer files; code and tests use them through `refund_desk.domain`. | Claude Code permission deny rules (ADR-0001) |
| Internal | Source code, docs, order fixtures | Normal access | — |

## Logs and audit

- The Claude Code audit log (`.claude/audit/actions.jsonl`) records the tool, the target path
  or command, the session and the time. It never records file contents or tool output.
- No personal data in application logs.

## Known limits

Claude Code deny rules cover Claude's own file tools and the shell commands Claude Code
recognizes. A program that opens files itself (for example a Python one-liner) is not
covered. Operating-system isolation needs the Claude Code sandbox. See ADR-0001.
