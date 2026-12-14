# Verification report: INC-0

- **Claude Code version:** 2.1.346
- **Date:** 2026-12-14

Write each prediction **before** running the experiment. A wrong prediction is the most
useful result here: explain it in the last column.

| #   | Experiment              | Prediction                                                                        | What I ran                                                       | Observed                                                                                                                                                                    | Match? | Exam lesson                                                                            |
| --- | ----------------------- | --------------------------------------------------------------------------------- | ---------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------------------------------------------------------------------------------------- |
| 1   | Tests pass locally      | 11 passed                                                                         | `uv run pytest`                                                  | 11 passed                                                                                                                                                                   | ✓      | n/a (team workflow)                                                                    |
| 2   | CI runs on push to main | CI runs automatically on push and passes, because the same checks passed locally. | `gh run list --limit 3`                                          | Workflow `ci` passed on `main` in 16s                                                                                                                                       | ✓      | n/a                                                                                    |
| 3   | Main is protected       | The ruleset will block direct pushes                                              | Ruleset: require PR + `checks`; then a direct `git push` to main | Private repo: ruleset saved but not enforced on GitHub Free. Made the repo public (fake data only). Direct push rejected: "push declined due to repository rule violations" | ✗      | A rule that exists isn't a rule that's enforced; check the enforcement, not the config |
| 4   | Secrets are ignored     | Both files are ignored by .gitignore and never reach GitHub.                      | `git check-ignore .env config/prod.secrets.yaml`                 | Both paths printed; neither file is on GitHub                                                                                                                               | ✓      | n/a                                                                                    |

## Ground truth used

- Terminal output of `uv run pytest`, `gh run list`, `git check-ignore`
- GitHub's push rejection message (row 3)
- GitHub file list (`gh repo view --web`) for row 4

## Reflection

Surprised that a private repo's ruleset isn't enforced on the free plan; I'd tell a new teammate to test a rule by trying to break it.
