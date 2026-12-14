"""Core records: customers, orders and refund requests."""

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict

from refund_desk.domain.money import Cents

REFUND_APPROVAL_LIMIT_CENTS = 50_000  # refunds above $500 need a human

OrderStatus = Literal["placed", "shipped", "in_transit", "delivered", "returned", "cancelled"]
RefundReason = Literal["damaged", "wrong_item", "not_as_described", "late", "changed_mind", "other"]


class Customer(BaseModel):
    """A customer account. Fields beyond these are ignored."""

    model_config = ConfigDict(frozen=True, extra="ignore")

    customer_id: str
    name: str
    email: str
    tier: Literal["standard", "gold", "platinum"]


class Order(BaseModel):
    """The order fields refunds depend on. Source records carry 40+ more, which are ignored."""

    model_config = ConfigDict(frozen=True, extra="ignore")

    order_id: str
    customer_id: str
    total_cents: Cents
    status: OrderStatus
    delivered_at: datetime | None = None  # accepts ISO 8601 text or Unix seconds


class RefundRequest(BaseModel):
    """A request to refund all or part of an order."""

    model_config = ConfigDict(frozen=True)

    order_id: str
    customer_id: str
    amount_cents: Cents
    reason: RefundReason
    reason_detail: str | None = None  # required in practice when reason is "other"

    @property
    def needs_human_approval(self) -> bool:
        """True when policy requires a person to approve this refund."""
        return self.amount_cents > REFUND_APPROVAL_LIMIT_CENTS
