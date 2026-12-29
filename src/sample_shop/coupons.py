"""Coupon codes that lower the price of an order."""

from datetime import date, timedelta

from pydantic import BaseModel


class Coupon(BaseModel):
    code: str
    amount_paise: int
    # The last day on which the coupon can be used.
    valid_until: date
    min_subtotal_paise: int = 0


COUPONS = {
    coupon.code: coupon
    for coupon in (
        Coupon(code="WELCOME50", amount_paise=5_000, valid_until=date(2030, 12, 31)),
        Coupon(
            code="BIGORDER",
            amount_paise=20_000,
            valid_until=date(2030, 6, 30),
            min_subtotal_paise=150_000,
        ),
    )
}


def find_coupon(code: str) -> Coupon | None:
    """Customers type codes by hand, so spaces around them and small letters are fine."""
    return COUPONS.get(code.strip().upper())


def coupon_discount(coupon: Coupon, subtotal_paise: int, today: date) -> int:
    """Return what the coupon takes off, but never more than the order costs."""
    if today > coupon.valid_until or subtotal_paise < coupon.min_subtotal_paise:
        return 0
    return min(coupon.amount_paise, subtotal_paise)
