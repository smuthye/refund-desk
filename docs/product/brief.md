# Refund Desk: product brief (v1)

> Larkspur Home Goods is fictional. Every figure below is invented for the lab.

## Problem

Larkspur sells furniture and home goods online and handles about 40,000 return and refund
contacts a month, almost all by hand. Median time to resolution is 2.5 days, and 38% of
cases need a second contact. Refund mistakes (wrong amount, wrong customer) cost money and
trust, and agents spend most of their time on routine cases.

## Users

| User | Need |
|---|---|
| Customers | A correct answer on first contact, or a fast handoff to a person who already has the facts |
| Support agents (tier 2) | Escalations that arrive with customer, root cause, amount and a recommended action |
| Finance operations | Approval of refunds above $500; an audit trail of every automated action |
| Returns-policy team | A quarterly, cited comparison of competitors' return policies |
| Engineering | A shared, enforced way of working with Claude Code across the team |

## Scope for v1

1. **Support resolution agent**: returns, refunds, billing disputes and account issues,
   using order-system tools; escalates when it should.
2. **Receipt and invoice extraction**: structured data from documents customers upload with
   refund claims, with validation and human review routing.
3. **Policy research**: a cited competitor-policy brief whose findings feed escalation rules.
4. **Engineering workflow**: team Claude Code configuration, CI review and test generation.

**Not in v1:** changing refund policy, moving money outside the refund tool, voice support.

## Success measures

| Measure | Target |
|---|---|
| First-contact resolution | 80% or more |
| Refund error rate | Under 0.5% of refunded value |
| Escalation precision (escalated cases that truly needed a person) | 90% or more |
| Extraction accuracy on fields routed straight through | 98% or more, by stratified sample |
| Cost per resolved case | Tracked from launch; target set after the first month |

## Guardrails (non-negotiable)

- Identity is verified before any refund.
- Refunds above $500 (50,000 cents) need a human's approval.
- Money is integer cents everywhere.
- A customer who asks for a person gets one, immediately.
- No customer personal data in logs, prompts sent to third parties, or git.

## Exam map

| Feature | Main task statements |
|---|---|
| Support agent | 1.1, 1.4, 1.5, 2.1–2.3, 5.1, 5.2 |
| Policy research | 1.2, 1.3, 1.6, 1.7, 5.3, 5.6 |
| Extraction | 4.2–4.5, 5.5 |
| Engineering workflow | 3.1–3.6, 4.1, 4.6 |
| Legacy storefront (separate repo) | 1.6, 1.7, 2.5, 3.4, 5.4 |
