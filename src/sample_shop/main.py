"""The web API."""

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

from sample_shop.catalog import PRODUCTS, Product
from sample_shop.pricing import Quote, make_quote
from sample_shop.settings import Settings
from sample_shop.shipping import shipping_fee, zone_for_pincode

app = FastAPI(title="Sample Shop")

# Read once at startup, so a wrong setting stops the app at once with a clear error.
settings = Settings()


class QuoteRequest(BaseModel):
    product_id: str
    quantity: int = Field(ge=1, le=100)


@app.get("/health")
def health() -> dict[str, str]:
    """Used by the checks to see if the app has started."""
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


@app.get("/shipping")
def get_shipping_fee(
    pincode: str, subtotal_paise: int = Query(ge=0), weight_grams: int = Query(gt=0)
) -> dict[str, int]:
    try:
        zone = zone_for_pincode(pincode)
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error
    return {"fee_paise": shipping_fee(subtotal_paise, weight_grams, zone)}
