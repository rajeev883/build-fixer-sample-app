"""Works out the price of an order."""

from pydantic import BaseModel

from sample_shop.settings import Settings

MAX_PERCENT = 100


class Quote(BaseModel):
    subtotal_paise: int
    discount_paise: int
    tax_paise: int
    total_paise: int


def percent_of(amount_paise: int, percent: int) -> int:
    """Return a percentage of an amount, rounded to the nearest paisa (half goes up)."""
    return (amount_paise * percent + 50) // 100


def make_quote(unit_price_paise: int, quantity: int, settings: Settings) -> Quote:
    """Take off the discount first, then add tax to what is left."""
    subtotal = unit_price_paise * quantity
    discount = 0
    if subtotal >= settings.discount_from_paise:
        discount = percent_of(subtotal, settings.discount_percent)
    tax = percent_of(subtotal - discount, settings.tax_percent)
    return Quote(
        subtotal_paise=subtotal,
        discount_paise=discount,
        tax_paise=tax,
        total_paise=subtotal - discount + tax,
    )
