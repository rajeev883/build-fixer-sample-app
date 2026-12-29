import pytest

from sample_shop.stock import OutOfStockError, Stock


def test_reserved_pieces_are_gone() -> None:
    stock = Stock({"pen": 10})
    stock.reserve({"pen": 4})

    assert stock.available("pen") == 6


def test_the_last_piece_can_be_reserved() -> None:
    stock = Stock({"pen": 1})
    stock.reserve({"pen": 1})

    assert stock.available("pen") == 0


def test_nothing_is_reserved_if_one_product_is_missing() -> None:
    stock = Stock({"pen": 10, "notebook": 1})

    with pytest.raises(OutOfStockError, match="Only 1 of notebook left"):
        stock.reserve({"pen": 4, "notebook": 2})
    assert stock.available("pen") == 10


def test_stock_does_not_change_the_numbers_of_the_caller() -> None:
    pieces = {"pen": 10}
    Stock(pieces).reserve({"pen": 4})

    assert pieces == {"pen": 10}


def test_returned_pieces_can_be_sold_again() -> None:
    stock = Stock({"pen": 1})
    stock.give_back({"pen": 2, "notebook": 1})

    assert stock.available("pen") == 3
    assert stock.available("notebook") == 1


def test_first_product_to_order_again() -> None:
    stock = Stock({"pen": 0, "notebook": 0, "backpack": 0, "pencil": 0})
    names = set(stock.low(limit=1))

    assert next(iter(names)) == "backpack"


def test_products_that_run_low() -> None:
    stock = Stock({"pen": 4, "notebook": 5, "backpack": 0})

    assert stock.low(limit=5) == ["backpack", "pen"]
