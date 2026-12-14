"""Read-only access to customer and order records stored as JSON files."""

import json
from pathlib import Path

from refund_desk.domain.models import Customer, Order


class Repository:
    """Loads customers.json and orders.json from one directory."""

    def __init__(self, data_dir: Path) -> None:
        customers = [Customer.model_validate(r) for r in _load(data_dir / "customers.json")]
        orders = [Order.model_validate(r) for r in _load(data_dir / "orders.json")]
        self._customers = {c.customer_id: c for c in customers}
        self._orders = {o.order_id: o for o in orders}

    def get_customer(self, customer_id: str) -> Customer | None:
        return self._customers.get(customer_id)

    def find_customers_by_name(self, name: str) -> list[Customer]:
        """Every customer with this exact name. Callers must handle more than one match."""
        return [c for c in self._customers.values() if c.name == name]

    def get_order(self, order_id: str) -> Order | None:
        return self._orders.get(order_id)

    def orders_for(self, customer_id: str) -> list[Order]:
        return [o for o in self._orders.values() if o.customer_id == customer_id]


def _load(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as f:
        return json.load(f)
