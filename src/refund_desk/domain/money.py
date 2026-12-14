"""Money is integer cents. Floats are never used for money."""

from typing import Annotated

from pydantic import Field

Cents = Annotated[int, Field(ge=0, description="Amount in integer cents (1999 = $19.99)")]


def format_cents(cents: int) -> str:
    """Format integer cents for display, e.g. 1999 -> "$19.99"."""
    sign = "-" if cents < 0 else ""
    cents = abs(cents)
    return f"{sign}${cents // 100:,}.{cents % 100:02d}"


def percent_of(cents: int, basis_points: int) -> int:
    """Return a share of an amount in integer cents, rounded half up.

    Args:
        cents: The amount, in integer cents. Must not be negative.
        basis_points: The share in basis points (1500 = 15%).
    """
    if cents < 0 or basis_points < 0:
        raise ValueError("cents and basis_points must not be negative")
    return (cents * basis_points + 5_000) // 10_000
