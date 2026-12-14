# Agent safety standard

- Verify the customer's identity (`get_customer`) before any order or refund action.
- Refunds above 50,000 cents ($500) go to a human for approval.
- A customer who asks for a person is escalated immediately, with a structured handoff.
- Several customers match a name: ask for another identifier; never guess.
