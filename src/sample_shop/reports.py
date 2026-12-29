"""Numbers about past orders, for the owner of the shop."""

from collections import Counter
from collections.abc import Iterable, Sequence
from datetime import datetime, timedelta, timezone

from pydantic import BaseModel

# All days in a report are days in India.
INDIA = timezone(timedelta(hours=5, minutes=30))


class Order(BaseModel):
    product_id: str
    quantity: int
    total_paise: int
    # Always with a time zone.
    created_at: datetime


def sales_per_day(orders: Iterable[Order]) -> dict[str, int]:
    """Return the total of each day in paise, oldest day first."""
    totals: Counter[str] = Counter()
    for order in orders:
        totals[order.created_at.astimezone(INDIA).date().isoformat()] += order.total_paise
    return dict(sorted(totals.items()))


def best_sellers(orders: Iterable[Order], limit: int = 3) -> list[str]:
    """Return the products with the most pieces sold. Equal ones are in alphabetical order."""
    pieces: Counter[str] = Counter()
    for order in orders:
        pieces[order.product_id] += order.quantity
    return sorted(pieces, key=lambda product_id: (-pieces[product_id], product_id))[:limit]


def average_order(orders: Sequence[Order]) -> int:
    """Return the average total in paise, rounded down. Without orders it is 0."""
    if not orders:
        return 0
    return sum(order.total_paise for order in orders) // len(orders)


def page(orders: Sequence[Order], number: int, size: int = 10) -> Sequence[Order]:
    """Return one page of orders. The first page has number 1."""
    start = (number - 1) * size
    return orders[start : start + size]
