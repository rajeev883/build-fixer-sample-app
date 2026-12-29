"""The products the shop sells. They live in memory, so no database is needed."""

from pydantic import BaseModel


class Product(BaseModel):
    id: str
    name: str
    # Money is stored in paise (1 rupee = 100 paise) to avoid decimal rounding mistakes.
    price_paise: int


# The key is the ID of the product.
PRODUCTS = {
    product.id: product
    for product in (
        Product(id="notebook", name="Notebook", price_paise=6_000),
        Product(id="pen", name="Pen", price_paise=1_050),
        Product(id="backpack", name="Backpack", price_paise=120_000),
    )
}
