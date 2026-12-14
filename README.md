# Refund Desk

AI-assisted returns and refunds resolution for **Larkspur Home Goods**, a fictional online
retailer. Every company, person and figure in this repo is invented. The data is synthetic.

This repo is also a training ground for the Claude Certified Architect – Foundations exam:
each feature is built as a ticket that exercises specific exam task statements, and each
architectural decision is recorded as an ADR.

## Quickstart

```bash
uv sync                       # create the virtual environment
uv run pytest                 # run the tests (colocated with the code)
uv run ruff check . && uv run ruff format --check .
uv run refund-desk-datagen    # write synthetic customers and orders to data/generated/
```

## Layout

| Path | What lives there |
|---|---|
| `src/refund_desk/domain/` | Money, customers, orders, refund requests, the fixture repository |
| `src/refund_desk/orders_mcp/` | MCP server for customer, order and refund tools |
| `src/refund_desk/support_agent/` | Customer support resolution agent |
| `src/refund_desk/policy_research/` | Competitor return-policy research (coordinator and subagents) |
| `src/refund_desk/receipt_extract/` | Receipt and invoice extraction pipeline |
| `src/refund_desk/datagen.py` | Seeded synthetic data generator |
| `data/fixtures/` | Small hand-written records used by tests |
| `infra/terraform/` | Infrastructure as code |
| `docs/` | Product brief, architecture, ADRs, security, runbooks, standards, verification reports |

## How work happens

See [CONTRIBUTING.md](CONTRIBUTING.md): ticket, branch, pull request, green CI, merge.
