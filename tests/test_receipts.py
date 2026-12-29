import pytest

from sample_shop.receipts import LINE_WIDTH, ReceiptLine, format_line, format_rupees, write_receipt


@pytest.mark.parametrize(
    ("amount", "text"),
    [
        (0, "Rs. 0.00"),
        (105, "Rs. 1.05"),
        (99_999, "Rs. 999.99"),
        (100_000, "Rs. 1,000.00"),
        (12_000_050, "Rs. 1,20,000.50"),
        (1_234_567_800, "Rs. 1,23,45,678.00"),
        (-2_500, "-Rs. 25.00"),
    ],
)
def test_format_rupees(amount: int, text: str) -> None:
    assert format_rupees(amount) == text


def test_line_shows_the_price_of_all_pieces() -> None:
    text = format_line(ReceiptLine(name="Pen", quantity=3, price_paise=1_050))

    assert text == "3 x Pen                        Rs. 31.50"
    assert len(text) == LINE_WIDTH


def test_long_name_is_cut() -> None:
    text = format_line(ReceiptLine(name="Notebook " * 10, quantity=1, price_paise=6_000))

    assert len(text) == LINE_WIDTH
    assert text.endswith(" Rs. 60.00")


def test_receipt_ends_with_the_total() -> None:
    line = ReceiptLine(name="Pen", quantity=1, price_paise=1_050)
    rows = write_receipt([line], total_paise=1_239).split("\n")

    assert len(rows) == 3
    assert rows[-1] == "Total                          Rs. 12.39"
