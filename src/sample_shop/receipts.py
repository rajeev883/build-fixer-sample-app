"""Turns an order into text for the customer."""

from collections.abc import Sequence

from pydantic import BaseModel

LINE_WIDTH = 40


class ReceiptLine(BaseModel):
    name: str
    quantity: int
    price_paise: int


def format_rupees(amount_paise: int) -> str:
    """Write an amount the Indian way, such as Rs. 1,20,000.50."""
    sign = "-" if amount_paise < 0 else ""
    rupees, paise = divmod(abs(amount_paise), 100)
    digits = str(rupees)
    head, tail = digits[:-3], digits[-3:]
    groups: list[str] = []
    while head:
        groups.insert(0, head[-2:])
        head = head[:-2]
    return f"{sign}Rs. {','.join([*groups, tail])}.{paise:02d}"


def format_line(line: ReceiptLine) -> str:
    """Name on the left, price on the right. A long name is cut."""
    price = format_rupees(line.price_paise * line.quantity)
    left = f"{line.quantity} x {line.name}"
    space = LINE_WIDTH - len(price) - 1
    return f"{left[:space]:<{space}} {price}"


def write_receipt(lines: Sequence[ReceiptLine], total_paise: int) -> str:
    rows = [format_line(line) for line in lines]
    total = format_rupees(total_paise)
    return "\n".join([*rows, "-" * LINE_WIDTH, f"{'Total':<{LINE_WIDTH - len(total)}}{total}"])
