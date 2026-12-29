"""Works out what it costs to send an order."""

from enum import StrEnum

# Orders from this amount are sent for free.
FREE_FROM_PAISE = 60_000
BASE_FEE_PAISE = 4_000
# Each started kilogram after the first one costs extra.
EXTRA_KILOGRAM_PAISE = 1_500


class Zone(StrEnum):
    CITY = "city"
    COUNTRY = "country"
    REMOTE = "remote"


ZONE_EXTRA_PAISE = {Zone.CITY: 0, Zone.COUNTRY: 2_000, Zone.REMOTE: 6_000}


def zone_for_pincode(pincode: str) -> Zone:
    """Return the zone of a six-digit PIN code."""
    if len(pincode) != 6 or not pincode.isdigit():
        raise ValueError("A PIN code has six digits")
    if pincode.startswith(("11", "40", "56", "60", "70")):
        return Zone.CITY
    if pincode.startswith(("19", "74", "79")):
        return Zone.REMOTE
    return Zone.COUNTRY


def shipping_fee(subtotal_paise: int, weight_grams: int, zone: Zone) -> int:
    """Remote places always pay the extra for their zone, also when shipping is free."""
    extra = ZONE_EXTRA_PAISE[zone]
    if subtotal_paise >= FREE_FROM_PAISE:
        return extra if zone == Zone.REMOTE else 0
    kilograms = max(1, -(-weight_grams // 1000))
    return BASE_FEE_PAISE + (kilograms - 1) * EXTRA_KILOGRAM_PAISE + extra
