from collections import Counter

from refund_desk.datagen import generate
from refund_desk.domain.models import REFUND_APPROVAL_LIMIT_CENTS, Customer, Order


def test_same_seed_same_output():
    assert generate(20, 50, seed=3) == generate(20, 50, seed=3)


def test_orders_are_verbose_and_valid():
    customers, orders = generate(20, 200, seed=7)
    assert min(len(o) for o in orders) >= 40
    for record in customers:
        Customer.model_validate(record)
    for record in orders:
        Order.model_validate(record)


def test_data_contains_the_cases_later_stages_need():
    customers, orders = generate(20, 200, seed=7)
    assert max(Counter(c["name"] for c in customers).values()) >= 2  # ambiguous name matches
    assert any(o["total_cents"] > REFUND_APPROVAL_LIMIT_CENTS for o in orders)  # needs a human
    formats = {type(o["delivered_at"]) for o in orders if o["delivered_at"] is not None}
    assert formats == {str, int}  # mixed timestamp formats
