"""Orders MCP server entry point. A stub until Block D."""

from refund_desk.domain.models import Order


def lookup_order(order_id: str) -> Order:
    raise NotImplementedError
