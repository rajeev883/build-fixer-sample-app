import pytest

from sample_shop.shipping import Zone, shipping_fee, zone_for_pincode


@pytest.mark.parametrize(
    ("pincode", "zone"),
    [("560001", Zone.CITY), ("302001", Zone.COUNTRY), ("744101", Zone.REMOTE)],
)
def test_zone_of_a_pincode(pincode: str, zone: Zone) -> None:
    assert zone_for_pincode(pincode) == zone


@pytest.mark.parametrize("pincode", ["", "56000", "5600011", "56000a"])
def test_wrong_pincode_is_refused(pincode: str) -> None:
    with pytest.raises(ValueError, match="six digits"):
        zone_for_pincode(pincode)


@pytest.mark.parametrize(
    ("weight_grams", "fee"), [(1, 4_000), (1_000, 4_000), (1_001, 5_500), (2_500, 7_000)]
)
def test_each_started_kilogram_costs_extra(weight_grams: int, fee: int) -> None:
    assert shipping_fee(10_000, weight_grams, Zone.CITY) == fee


def test_large_order_is_sent_for_free() -> None:
    assert shipping_fee(49_999, 500, Zone.COUNTRY) == 6_000
    assert shipping_fee(50_000, 500, Zone.COUNTRY) == 0


def test_remote_places_always_pay_the_extra() -> None:
    assert shipping_fee(50_000, 500, Zone.REMOTE) == 6_000
