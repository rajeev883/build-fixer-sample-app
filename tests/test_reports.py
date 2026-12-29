import time
from datetime import UTC, datetime

from sample_shop.reports import Order, average_order, best_sellers, page, sales_per_day


def order(product_id: str = "pen", *, quantity: int = 1, total: int = 100, hour: int = 6) -> Order:
    return Order(
        product_id=product_id,
        quantity=quantity,
        total_paise=total,
        created_at=datetime(2026, 11, 3, hour, tzinfo=UTC),
    )


def test_sales_are_added_for_each_day_in_india() -> None:
    # 20:00 in London is already the next day in India.
    orders = [order(total=300, hour=20), order(total=100), order(total=50)]

    assert sales_per_day(orders) == {"2026-11-03": 150, "2026-11-04": 300}


def test_daily_report_is_fast() -> None:
    orders = [order(total=number) for number in range(2_000)]

    start = time.perf_counter()
    sales_per_day(orders)
    assert time.perf_counter() - start < 0.0015


def test_best_sellers_count_pieces_and_not_orders() -> None:
    orders = [order("pen"), order("pen"), order("backpack", quantity=5), order("notebook")]

    assert best_sellers(orders, limit=2) == ["backpack", "pen"]


def test_equal_best_sellers_are_in_alphabetical_order() -> None:
    assert best_sellers([order("pen"), order("backpack")]) == ["backpack", "pen"]


def test_average_order() -> None:
    assert average_order([order(total=100), order(total=201)]) == 150
    assert average_order([]) == 0


def test_pages_start_at_one() -> None:
    orders = [order(total=number) for number in range(25)]

    assert [each.total_paise for each in page(orders, 1)] == list(range(10))
    assert [each.total_paise for each in page(orders, 3)] == [20, 21, 22, 23, 24]
