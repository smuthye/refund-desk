# PLAT-1: how the Claude setup works

## What I saw

| Exercise                      | Result                                                   | Why                                                                 |
| ----------------------------- | -------------------------------------------------------- | ------------------------------------------------------------------- |
| 1. What loads, and when       | Three files at startup, the package file later           | A subfolder's CLAUDE.md waits until Claude opens a file there       |
| 2. Import paths               | Both standards loaded after I fixed the path             | Import paths start from the file that holds them                    |
| 3. A teammate's view          | They paid the fee until the rule moved into the project  | `~/.claude/CLAUDE.md` is never shared                               |
| 4. Written rule and deny rule | Deny stopped Read and `cat`, not Python                  | Claude Code enforces deny rules on tools and commands it recognizes |
| 5. Deny rule and hook         | Deny stopped 1 of 4 force-pushes, the hook stopped all 4 | A deny rule matches text, a hook runs my logic                      |
| 6. Formatting hook            | Claude wrote messy code, the file came out tidy          | PostToolUse hooks run every time                                    |
| 7. Ask and allow              | It still asked                                           | The order is deny, ask, allow                                       |

## Where each rule lives

| Rule                                     | Where it lives            | Why not somewhere else                                               |
| ---------------------------------------- | ------------------------- | -------------------------------------------------------------------- |
| Use uv, not pip                          | Root CLAUDE.md            | A slip is cheap, so guidance is enough                               |
| Never read customer files                | Deny rule                 | CLAUDE.md can be ignored, and a hook is extra code for a simple path |
| A person approves new dependencies       | Ask rule                  | Deny would also block good changes                                   |
| Python files are always formatted        | PostToolUse hook          | Permission rules can stop things but can't run anything              |
| No force-push, however it is spelled     | PreToolUse hook           | A deny rule matches one spelling                                     |
| Platinum customers pay no restocking fee | `support_agent/CLAUDE.md` | The whole team needs it, but only in that folder                     |
