# Contributing

1. **Ticket.** Every change starts from a ticket with acceptance criteria (e.g. `PLAT-1`).
2. **Branch.** `feat/<ticket>-<short-name>` from `main`. Never commit to `main` directly.
3. **Decide in writing.** When a change makes an architectural choice, add an ADR in
   `docs/adr/` using `0000-template.md`. List the options you rejected and why each loses.
4. **Verify.** Record what you predicted, ran and observed in
   `docs/verification/<ticket>.md` (template in that folder). Evidence, not assertions.
5. **Pull request.** Fill in the template. CI must be green: ruff lint, ruff format, pytest.
6. **Merge.** Squash-merge, delete the branch, tag the stage (e.g. `stage-3.1`).

Rules that always apply: money is integer cents; no secrets or real customer data in git;
see `docs/security/data-classification.md` for what tools, including Claude, may read.
