"""Keeps count of how many pieces of each product are left."""

from collections.abc import Mapping


class OutOfStockError(Exception):
    """There are not enough pieces left."""


class Stock:
    def __init__(self, pieces: Mapping[str, int]) -> None:
        # A copy, so that a change here never changes the caller's numbers.
        self._pieces = dict(pieces)

    def available(self, product_id: str) -> int:
        return self._pieces.get(product_id, 0)

    def reserve(self, wanted: Mapping[str, int]) -> None:
        """Take all wanted pieces, or none of them if one product is missing."""
        for product_id, quantity in wanted.items():
            if quantity > self.available(product_id):
                raise OutOfStockError(f"Only {self.available(product_id)} of {product_id} left")
        for product_id, quantity in wanted.items():
            self._pieces[product_id] -= quantity

    def give_back(self, returned: Mapping[str, int]) -> None:
        for product_id, quantity in returned.items():
            self._pieces[product_id] = self.available(product_id) + quantity

    def low(self, limit: int) -> list[str]:
        """Return the products with fewer pieces than the limit, in alphabetical order."""
        return sorted(
            product_id
            for product_id, left in self._pieces.items() if left < limit
        )
