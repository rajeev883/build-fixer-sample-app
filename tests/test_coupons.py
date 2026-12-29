from datetime import date

from sample_shop.coupons import Coupon, coupon_discount, find_coupon

COUPON = Coupon(
    code="TEST", amount_paise=5_000, valid_until=date(2027, 3, 31), min_subtotal_paise=10_000
)


def test_code_is_found_with_spaces_and_small_letters() -> None:
    coupon = find_coupon("  welcome50 ")

    assert coupon is not None
    assert coupon.amount_paise == 5_000


def test_unknown_code_is_not_found() -> None:
    assert find_coupon("FREE") is None


def test_coupon_works_on_its_last_day() -> None:
    assert coupon_discount(COUPON, 20_000, date(2027, 3, 31)) == 5_000
    assert coupon_discount(COUPON, 20_000, date(2027, 4, 1)) == 0


def test_coupon_needs_a_large_enough_order() -> None:
    assert coupon_discount(COUPON, 9_999, date(2027, 1, 1)) == 0
    assert coupon_discount(COUPON, 10_000, date(2027, 1, 1)) == 5_000


def test_coupon_never_takes_off_more_than_the_order_costs() -> None:
    coupon = Coupon(code="TEST", amount_paise=5_000, valid_until=date(2027, 3, 31))

    assert coupon_discount(coupon, 3_000, date(2027, 1, 1)) == 3_000
