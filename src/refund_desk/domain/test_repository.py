from pathlib import Path

from refund_desk.domain.repository import Repository

FIXTURES = Path(__file__).resolve().parents[3] / "data" / "fixtures"


def test_loads_fixtures():
    repo = Repository(FIXTURES)
    assert repo.get_order("O-5002").total_cents == 64900
    assert repo.get_customer("C-9999") is None


def test_duplicate_names_return_every_match():
    repo = Repository(FIXTURES)
    assert {c.customer_id for c in repo.find_customers_by_name("Ravi Menon")} == {
        "C-1002",
        "C-1003",
    }
