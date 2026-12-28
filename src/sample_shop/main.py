"""The web API."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from sample_shop.catalog import PRODUCTS, Product
from sample_shop.pricing import Quote, make_quote
from sample_shop.settings import Settings

app = FastAPI(title="Sample Shop")

# Read once at startup, so a wrong setting stops the app at once with a clear error.
settings = Settings()


class QuoteRequest(BaseModel):
    product_id: str
    quantity: int = Field(ge=1, le=100)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/products")
def list_products() -> list[Product]:
    return list(PRODUCTS.values())


@app.post("/quotes")
def create_quote(request: QuoteRequest) -> Quote:
    product = PRODUCTS.get(request.product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return make_quote(product.price_paise, request.quantity, settings)
