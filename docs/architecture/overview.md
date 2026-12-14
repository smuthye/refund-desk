# Architecture overview

> Fictional system for the lab. This is the target shape; components arrive stage by stage.

```mermaid
flowchart LR
    customer([Customer]) --> agent[Support resolution agent<br/>Agent SDK]
    agent -->|MCP tools| mcp[Orders MCP server<br/>get_customer, lookup_order,<br/>process_refund, escalate_to_human]
    mcp --> store[(Legacy storefront<br/>orders and customers)]
    agent -->|structured handoff| human([Tier-2 agent])
    upload([Receipt upload]) --> extract[Extraction pipeline<br/>tool_use + JSON schema]
    extract -->|nightly| batch[Message Batches API]
    extract -->|low confidence| review([Human review queue])
    coord[Research coordinator] --> sub1[Web search subagent]
    coord --> sub2[Document analysis subagent]
    coord --> sub3[Synthesis subagent]
    coord --> brief[Cited policy brief]
    brief -.->|updates escalation rules| agent
    dev([Engineers + Claude Code]) --> repo[(This repo)]
    repo --> ci[CI: tests + Claude review]
```

## Components

| Component | Responsibility | Key decisions (ADRs) |
|---|---|---|
| Orders MCP server | Wraps order and customer systems as tools with clear descriptions and structured errors | Block D |
| Support agent | Resolves cases; enforces prerequisites and refund limits in code, not prompts | Blocks B, C |
| Research coordinator | Splits research across subagents, keeps claim-to-source mappings | Block B |
| Extraction pipeline | Schema-enforced extraction, validation and retry, batch processing, review routing | Block E |
| Claude Code configuration | Team instructions, permission rules, hooks | ADR-0001 |
| CI | Lint, tests, independent Claude review of pull requests | Stage 3.6 |

## Cross-cutting rules

- Money: integer cents (`refund_desk.domain.money`).
- Data: see `docs/security/data-classification.md`.
- Every automated action leaves an audit record.
