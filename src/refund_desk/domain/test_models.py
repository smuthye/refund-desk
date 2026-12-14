from datetime import UTC, datetime

from refund_desk.domain.models import REFUND_APPROVAL_LIMIT_CENTS, Order, RefundRequest

BASE = {"order_id": "O-1", "customer_id": "C-1", "total_cents": 100, "status": "delivered"}


def test_order_accepts_iso_and_unix_timestamps():
    iso = Order.model_validate({**BASE, "delivered_at": "2026-12-01T00:00:00Z"})
    unix = Order.model_validate({**BASE, "delivered_at": 1796083200})
    assert iso.delivered_at == unix.delivered_at == datetime(2026, 12, 1, tzinfo=UTC)


def test_order_ignores_fields_refunds_do_not_need():
    order = Order.model_validate({**BASE, "carrier": "UPS", "fraud_score": 0.2})
    assert "carrier" not in order.model_dump()


def test_refund_approval_limit_is_exclusive():
    request = {"order_id": "O-1", "customer_id": "C-1", "reason": "damaged"}
    at_limit = RefundRequest(amount_cents=REFUND_APPROVAL_LIMIT_CENTS, **request)
    over_limit = RefundRequest(amount_cents=REFUND_APPROVAL_LIMIT_CENTS + 1, **request)
    assert not at_limit.needs_human_approval
    assert over_limit.needs_human_approval
