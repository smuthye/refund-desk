# Refund Desk

AI-assisted returns and refunds for Larkspur Home Goods (fictional). Synthetic data only.
Product brief: docs/product/brief.md. Architecture: docs/architecture/overview.md.

## Working here

- Python 3.12 with uv. Run tools with `uv run`; never call pip.
- Before finishing a change, run `uv run ruff check .` and `uv run pytest`.
- Docstrings: Google style.
- Tests live next to the code as test\_<module>.py. Testing standard: `@docs/standards/testing.md`
- Never open raw customer files (customers.json); use refund_desk.domain.
- Restocking fees are waived for platinum-tier customers.
