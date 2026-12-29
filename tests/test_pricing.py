import pytest

from sample_shop.pricing import make_quote, percent_of
from sample_shop.settings import Settings

SETTINGS = Settings(tax_percent=18, discount_percent=10, discount_from_paise=100_000)


@pytest.mark.parametrize(
    ("amount", "percent", "expected"),
    [
        (1_000, 18, 180),
        (0, 18, 0),
        (1_000, 0, 0),
        (149, 1, 1),  # 1.49 rounds down
        (150, 1, 2),  # 1.50 rounds up
        (120, 1, 2),  # 1.20 is rounded too
        (250, 1, 3),  # 2.50 rounds up
    ],
)
def test_percent_of_rounds_to_nearest_paisa(amount: int, percent: int, expected: int) -> None:
    assert percent_of(amount, percent) == expected


def test_small_order_gets_no_discount() -> None:
    quote = make_quote(unit_price_paise=99_999, quantity=1, settings=SETTINGS)

    assert quote.discount_paise == 0
    assert quote.tax_paise == 18_000
    assert quote.total_paise == 117_999


def test_discount_starts_exactly_at_the_limit() -> None:
    quote = make_quote(unit_price_paise=50_000, quantity=2, settings=SETTINGS)

    assert quote.subtotal_paise == 100_000
    assert quote.discount_paise == 10_000


def test_tax_is_added_after_the_discount() -> None:
    quote = make_quote(unit_price_paise=100_000, quantity=1, settings=SETTINGS)

    assert quote.tax_paise == 16_200  # 18% of 90,000, not of 100,000
    assert quote.total_paise == 106_200
