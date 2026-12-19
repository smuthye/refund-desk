# Getting a change into `main`: the pull-request workflow

Every change reaches `main` the same way: work on a branch, open a pull request, wait for the checks to pass, then merge. This guide walks through that loop so you can run it without help.

For a single command or an error message, use the companion `github-cheat-sheet.md`.

Run everything in the VS Code terminal, inside `refund-desk/`. The command blocks have no `# comments`, so they paste cleanly into zsh (the Mac's default shell).

---

## 1. Why you can't just push to `main`

`main` is the official copy of the project. GitHub refuses any push straight to it. You saw this today: `push declined due to repository rule violations`.

So every change takes a side road. You do your work on a **branch**, which is a separate line of work that leaves `main` untouched. Then you open a **pull request** (PR), which asks GitHub to merge that branch into `main`.

GitHub then runs **CI** (continuous integration), an automated job called `checks` that runs the code checker (ruff) and the tests (pytest). You can merge only when it passes.

You merge with **squash**. That folds all your branch's commits into one tidy commit on `main`.

The picture below shows one ticket's branch leaving `main` and coming back as a single commit.

```
                    your branch: feat/plat-1-claude-config
                  ●────────●────────●
                 /  commit   commit   commit  \
                /                              \   squash merge
   main  ──●───┘                                └──●──
          before                                  after:
          the ticket                              one new commit
```

---

## 2. Know where your change is

A change moves through three places, and a PR sees only the last one. The commands between the boxes move it forward.

```
   ┌───────────────────────────┐
   │  1. Saved file            │   you saved it in VS Code;
   │                           │   Git notices, but hasn't recorded it
   └─────────────┬─────────────┘
                 │   git add -A
                 │   git commit -m "..."
                 ▼
   ┌───────────────────────────┐
   │  2. Commit on your Mac    │   recorded, but only on your Mac
   └─────────────┬─────────────┘
                 │   git push
                 ▼
   ┌───────────────────────────┐
   │  3. GitHub                │   the PR has it; CI runs on it
   └───────────────────────────┘
```

`git status` tells you where you are. If it lists any files, those changes are still in box 1 and are not in your PR.

That's what went wrong today. The report was edited after the commit, so the PR merged the old version. Fixing it took a second PR.

---

## 3. The cycle, step by step

Here is the whole loop. The numbers match the steps below. Most of the work happens in the loop on the right: change, commit, push, check again.

```
   ┌────────────────────────────────────┐
   │ Steps 1–2  Fresh main, new branch  │
   └──────────────────┬─────────────────┘
                      ▼
   ┌────────────────────────────────────┐
   │ Steps 3–4  Commit and push         │◀────────────────┐
   └──────────────────┬─────────────────┘                 │
                      ▼                                   │
   ┌────────────────────────────────────┐                 │
   │ Step 5     Open the PR             │                 │
   │            (first time only)       │                 │
   └──────────────────┬─────────────────┘                 │
                      ▼                                   │
   ┌────────────────────────────────────┐   CI red, or    │
   │ Step 6     Wait for CI             │── you need ─────┤
   └──────────────────┬─────────────────┘   more changes  │
                      │ CI green               (step 7)   │
                      ▼                                   │
   ┌────────────────────────────────────┐   files still   │
   │ Step 8     git status clean?       │── listed ───────┘
   └──────────────────┬─────────────────┘
                      │ yes, clean
                      ▼
   ┌────────────────────────────────────┐
   │ Steps 9–10 Merge, update, tag      │
   └────────────────────────────────────┘
```

The example uses ticket PLAT-1. Put your own ticket name in its place.

### Step 1: Start from an up-to-date `main`

```bash
git switch main
git pull
git status
```

`git pull` brings in anything merged since you last looked.

`git status` should say `nothing to commit, working tree clean`. If it lists files, sort those out first (section 5) so they don't leak into the new ticket.

### Step 2: Make a branch for the ticket

```bash
git switch -c feat/plat-1-claude-config
```

The `-c` means "create". Name branches `feat/<ticket>-<short-description>`.

From here on, your commits go onto this branch, not onto `main`.

### Step 3: Work, and commit as you go

Edit files as usual. At each natural stopping point, check what changed, then record it:

```bash
git status
git diff
git add -A
git commit -m "PLAT-1: add root CLAUDE.md"
```

- `git status` lists the files that changed. `git diff` shows the exact lines.
- `git add -A` marks every change to go into the next commit. Before running it, check that no secret file (`.env`, `*.secrets.yaml`) is in the list.
- `git commit` saves a snapshot with a message. Write messages as `<TICKET>: <what changed>`.

Small, frequent commits are fine. The squash merge combines them later.

### Step 4: Push the branch to GitHub

For the first push of a new branch:

```bash
git push -u origin feat/plat-1-claude-config
```

`origin` is GitHub's copy of the repo. The `-u` links your branch to it, so every later push on this branch is just:

```bash
git push
```

### Step 5: Open the pull request

```bash
gh pr create --fill
```

`--fill` uses your commit messages as the PR's title and description. The command prints the PR's web address.

Open a PR only once per branch. Everything you push to the branch afterwards shows up in it automatically.

### Step 6: Wait for CI

```bash
gh pr checks --watch
```

This waits for the checks, then reports. `All checks were successful` means you can move on to step 8. If a check fails, go to section 4.

### Step 7: Make more changes (as many rounds as you need)

A PR is not frozen once it's open. For any fix, missing file or review comment, stay on the same branch and repeat steps 3 and 4:

```bash
git status
git add -A
git commit -m "PLAT-1: fix import paths"
git push
gh pr checks --watch
```

The PR picks up the new commit, and CI runs again. Don't open a second PR for a branch that hasn't merged.

To see the PR in your browser: `gh pr view --web`.

### Step 8: Check before you merge

```bash
git status
```

It must say `nothing to commit, working tree clean`, and the last CI result must be green. If any files are listed, go back to step 7.

For a verification report, also look for leftover template text:

```bash
grep -nE '<yours>|<ticket>|TODO' docs/verification/PLAT-1.md
```

This must print nothing.

### Step 9: Merge

```bash
gh pr merge --squash --delete-branch
```

This squashes the PR into one commit on `main`. It also deletes the branch, both on GitHub and on your Mac, and switches you back to `main`.

### Step 10: Update and tag (lab stages only)

```bash
git switch main
git pull
git log --oneline -3
git tag stage-3.1
git push origin stage-3.1
git ls-remote --tags origin
```

`git log` should show your squashed commit at the top.

A **tag** is a permanent label on one commit. Here it marks "stage 3.1 finished". `git ls-remote --tags origin` lists the tags GitHub has, to confirm yours arrived.

Tag only after the stage's last merge, so the tag points at the finished work.

---

## 4. When CI fails

Find which step failed, fix it on your machine, then push again. The PR can't merge until CI is green.

```bash
gh run list --limit 3
gh run view <run-id> --log-failed
```

`<run-id>` is the number in the first column of `gh run list`. The log names the step that failed. In this repo it's usually one of four things:

- **`ruff format --check` failed.** The code isn't laid out the way the formatter wants. Run `uv run ruff format .` and commit the result.
- **`ruff check` failed.** The code checker (a "linter") found a problem. The log gives the file and line.
- **`pytest` failed.** A test broke. Run `uv run pytest` to see the same failure on your Mac.
- **`uv sync --locked` failed.** You changed the project's dependencies but didn't commit `uv.lock`, the file that pins their exact versions.

After the fix, follow step 7. CI reruns on its own.

Run all three checks before every push and most red results never happen:

```bash
uv run ruff format .
uv run ruff check .
uv run pytest
```

---

## 5. Common situations

Most problems come down to one question: where did the unwanted change end up? Find your case in the tree, then use the matching fix below it.

```
   Something landed in the wrong place. Where is it?
   │
   ├── Edited on main, not committed ........... (a) make a branch now
   │
   ├── Committed on main, not pushed ........... (b) move the commit to a branch
   │
   ├── Push to main was rejected ............... (b), then push the branch and open a PR
   │
   ├── PR merged without my latest edits ....... (c) stash, new branch, second PR
   │
   └── Already merged, needs a change .......... (d) new branch from main, new PR
```

**(a) You edited files on `main` (not committed).** Make a branch now. Your edits come with you.

```bash
git switch -c feat/<ticket>-<description>
```

**(b) You committed on `main` (not pushed).** Put the commit on a new branch, then reset `main` back to GitHub's version. The commit stays safe on the branch.

```bash
git switch -c feat/<ticket>-<description>
git switch main
git reset --hard origin/main
git switch feat/<ticket>-<description>
```

A rejected push to `main` is the protection working. Use this same fix, then push the branch and open a PR.

**(c) The PR merged without your latest edits.** This was today's INC-0 case. `gh` prints `Squashed and merged`, then complains about local changes.

Move the edits to a new branch and open a second PR. `git stash` sets uncommitted edits aside, and `git stash pop` puts them back.

```bash
git stash
git switch main
git pull
git branch -D <old-branch>
git switch -c feat/<ticket>-fixes
git stash pop
git status
```

Then run steps 3 to 9 as usual.

**(d) You need to change something that already merged.** Start a new branch from an up-to-date `main` (steps 1 and 2) and open a new PR. That's the normal way, not a failure.

**Other situations:**

- **Throw away your edits to one file:** `git restore <file>`. This can't be undone.
- **Stopping halfway through:** commit and push the branch anyway. Your work is then safe on GitHub. Just don't merge until it's done.
- **Lost:** run `git status` and `git log --oneline -5`. Don't run anything you don't understand, especially commands with `--force`, `reset --hard` or `-D`, until you know where your work is.

---

## 6. A rule only counts if it's enforced

The protection on `main` works only because you tested it. That's the same lesson PLAT-1 teaches about Claude Code settings.

The picture shows both routes to `main`. Only the right-hand one gets through.

```
   Push straight to main             Go through a pull request
   ─────────────────────             ─────────────────────────
   git push  (while on main)         push your branch
          │                                 │
          ▼                                 ▼
   ┌──────────────────┐              open a PR, CI runs
   │  protect-main    │                     │
   │  rule checks it  │                     ▼  checks pass
   └────────┬─────────┘              squash merge
            │                               │
            ▼                               ▼
     ✗ rejected                       ✓ new commit on main
```

The repo has a GitHub **ruleset**, a set of branch rules, called `protect-main`. It requires a PR and a passing `checks` job before merging. It asks for 0 approvals, because GitHub won't let you approve your own PR.

On GitHub's free plan, a ruleset on a private repo is saved but not enforced. That's why the repo is public. It holds only fake data.

You proved the rule works by trying to break it: the direct push to `main` was rejected. Do the same with every guard you build in the labs.

---

## 7. The whole cycle on one screen

Start a ticket:

```bash
git switch main
git pull
git switch -c feat/<ticket>-<description>
```

Each time you want to save progress:

```bash
git status
git add -A
git commit -m "<TICKET>: <what changed>"
git push
```

The first push of a new branch needs `git push -u origin feat/<ticket>-<description>` instead.

Open the PR once, then check CI after every push:

```bash
gh pr create --fill
gh pr checks --watch
```

Finish:

```bash
git status
gh pr merge --squash --delete-branch
git switch main
git pull
git tag stage-<x.y>
git push origin stage-<x.y>
```
