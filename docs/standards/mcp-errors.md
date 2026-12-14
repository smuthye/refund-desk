# MCP tool error standard

- A tool failure returns `isError: true` with `errorCategory`
  (`transient`, `validation`, `business`, `permission`), `isRetryable`, and a plain-language
  message the agent can relay.
- A query that ran and matched nothing is a success with an empty result, not an error.
