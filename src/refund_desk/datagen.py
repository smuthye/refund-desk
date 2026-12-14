"""Synthetic data generator: realistic, seeded, fully invented records.

Run: uv run refund-desk-datagen --customers 200 --orders 1000 --seed 7

Writes customers.json and orders.json to data/generated/ (gitignored). The same seed always
produces the same files, so later stages can treat the output as ground truth. Orders carry
40+ fields on purpose: most are irrelevant to refunds, which is what Stage 5.1 trims.
"""

import argparse
import json
import random
from datetime import UTC, datetime, timedelta
from pathlib import Path

BASE_TIME = datetime(2026, 12, 1, tzinfo=UTC)  # fixed, so output never depends on today's date

FIRST_NAMES = ["Ava", "Ravi", "Mei", "Lucas", "Amara", "Jonas", "Priya", "Diego", "Hana", "Noah"]
LAST_NAMES = ["Lindqvist", "Menon", "Okafor", "Silva", "Tanaka", "Weber", "Haddad", "Novak"]
CITIES = [
    ("Seattle", "WA", "98101"),
    ("Austin", "TX", "73301"),
    ("Denver", "CO", "80202"),
    ("Columbus", "OH", "43004"),
    ("Raleigh", "NC", "27601"),
]
PRODUCTS = [
    ("SKU-LAMP-01", "Arc floor lamp", 18900),
    ("SKU-RUG-02", "Wool area rug 5x8", 42900),
    ("SKU-MUG-03", "Stoneware mug set", 3400),
    ("SKU-SOFA-04", "Three-seat sofa", 129900),
    ("SKU-SHEET-05", "Linen sheet set", 15900),
    ("SKU-CHAIR-06", "Oak dining chair", 21900),
]
PRODUCT_WEIGHTS = [5, 2, 10, 1, 6, 4]  # big-ticket items are rare
STATUSES = ["placed", "shipped", "in_transit", "delivered", "delivered", "delivered", "returned"]


def _timestamp(rng: random.Random, when: datetime) -> str | int:
    """Upstream systems disagree on formats: some send ISO 8601, others Unix seconds."""
    if rng.random() < 0.5:
        return when.strftime("%Y-%m-%dT%H:%M:%SZ")
    return int(when.timestamp())


def make_customers(rng: random.Random, count: int) -> list[dict]:
    customers = []
    for i in range(count):
        first, last = rng.choice(FIRST_NAMES), rng.choice(LAST_NAMES)
        customers.append(
            {
                "customer_id": f"C-{2000 + i}",
                "name": f"{first} {last}",
                "email": f"{first.lower()}.{last.lower()}{i}@example.test",
                "tier": rng.choices(["standard", "gold", "platinum"], weights=[7, 2, 1])[0],
                "created_at": (BASE_TIME - timedelta(days=rng.randint(30, 1500))).isoformat(),
                "marketing_opt_in": rng.random() < 0.4,
            }
        )
    if count >= 2:  # guarantee at least one ambiguous name match
        customers[1]["name"] = customers[0]["name"]
    return customers


def make_order(rng: random.Random, number: int, customer: dict) -> dict:
    items = []
    for _ in range(rng.choices([1, 2, 3], weights=[6, 3, 1])[0]):
        sku, title, price = rng.choices(PRODUCTS, weights=PRODUCT_WEIGHTS)[0]
        qty = 1 if rng.random() < 0.8 else 2
        items.append({"sku": sku, "title": title, "unit_price_cents": price, "quantity": qty})
    subtotal = sum(i["unit_price_cents"] * i["quantity"] for i in items)
    discount = rng.choice([0, 0, 0, subtotal // 10])
    shipping = 0 if subtotal > 9900 else 799
    tax = (subtotal - discount) * 8 // 100
    total = subtotal - discount + shipping + tax
    status = rng.choice(STATUSES)
    placed = BASE_TIME - timedelta(days=rng.randint(1, 60), minutes=rng.randint(0, 1440))
    shipped = placed + timedelta(days=rng.randint(1, 3))
    delivered = shipped + timedelta(days=rng.randint(2, 6))
    city, region, postal = rng.choice(CITIES)
    is_shipped = status in ("shipped", "in_transit", "delivered", "returned")
    is_delivered = status in ("delivered", "returned")
    return {
        "order_id": f"O-{10000 + number}",
        "customer_id": customer["customer_id"],
        "schema_version": 3,
        "channel": rng.choice(["web", "ios", "android"]),
        "currency": "USD",
        "placed_at": _timestamp(rng, placed),
        "status": status,
        "subtotal_cents": subtotal,
        "discount_cents": discount,
        "discount_code": "WELCOME10" if discount else None,
        "shipping_cents": shipping,
        "tax_cents": tax,
        "total_cents": total,
        "items": items,
        "item_count": sum(i["quantity"] for i in items),
        "payment_method": rng.choice(["card", "card", "paypal", "gift_card"]),
        "payment_last4": f"{rng.randint(0, 9999):04d}",
        "payment_status": "captured",
        "warehouse_id": rng.choice(["WH-SEA-1", "WH-DAL-2", "WH-CMH-1"]),
        "carrier": rng.choice(["UPS", "FedEx", "USPS"]),
        "service_level": rng.choice(["ground", "two_day", "freight"]),
        "tracking_number": f"1Z{rng.randint(10**9, 10**10 - 1)}" if is_shipped else None,
        "shipped_at": _timestamp(rng, shipped) if is_shipped else None,
        "delivered_at": _timestamp(rng, delivered) if is_delivered else None,
        "promised_delivery_date": (placed + timedelta(days=7)).date().isoformat(),
        "ship_to_name": customer["name"],
        "ship_to_line1": f"{rng.randint(100, 9999)} Example Ave",
        "ship_to_line2": rng.choice([None, None, "Apt 4B", "Suite 210"]),
        "ship_to_city": city,
        "ship_to_region": region,
        "ship_to_postal_code": postal,
        "ship_to_country": "US",
        "bill_to_postal_code": postal,
        "gift": rng.random() < 0.1,
        "gift_message": None,
        "return_window_days": 30,
        "return_eligible_until": (delivered + timedelta(days=30)).date().isoformat()
        if is_delivered
        else None,
        "fraud_score": round(rng.random(), 3),
        "risk_flags": rng.choice([[], [], ["address_mismatch"], ["high_value"]]),
        "loyalty_points_earned": total // 100,
        "source_campaign": rng.choice([None, "holiday_email", "search_ads", "social"]),
        "device": rng.choice(["desktop", "mobile"]),
        "ip_country": "US",
        "notes_internal": None,
        "last_updated_at": _timestamp(rng, placed + timedelta(days=10)),
    }


def generate(customers: int, orders: int, seed: int) -> tuple[list[dict], list[dict]]:
    """Return (customers, orders). The same arguments always return the same records."""
    rng = random.Random(seed)
    customer_records = make_customers(rng, customers)
    order_records = [make_order(rng, n, rng.choice(customer_records)) for n in range(orders)]
    return customer_records, order_records


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--customers", type=int, default=200)
    parser.add_argument("--orders", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--out", type=Path, default=Path("data/generated"))
    args = parser.parse_args()

    customer_records, order_records = generate(args.customers, args.orders, args.seed)
    args.out.mkdir(parents=True, exist_ok=True)
    for name, records in (("customers", customer_records), ("orders", order_records)):
        (args.out / f"{name}.json").write_text(json.dumps(records, indent=1), encoding="utf-8")
    print(f"Wrote {len(customer_records)} customers and {len(order_records)} orders to {args.out}")


if __name__ == "__main__":
    main()
