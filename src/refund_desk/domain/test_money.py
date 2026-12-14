import pytest

from refund_desk.domain.money import format_cents, percent_of


def test_format_cents():
    assert format_cents(1999) == "$19.99"
    assert format_cents(129900) == "$1,299.00"
    assert format_cents(-5) == "-$0.05"


def test_percent_of_rounds_half_up_in_cents():
    assert percent_of(12999, 1500) == 1950  # 15% of $129.99 = $19.4985 -> $19.50


def test_percent_of_rejects_negative_amounts():
    with pytest.raises(ValueError):
        percent_of(-1, 1500)
