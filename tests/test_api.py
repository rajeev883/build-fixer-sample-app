import pytest
from fastapi.testclient import TestClient

from sample_shop.main import app

client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_products_are_listed() -> None:
    response = client.get("/products")

    assert response.status_code == 200
    assert [product["id"] for product in response.json()] == ["notebook", "pen", "backpack"]


def test_quote_for_a_product() -> None:
    response = client.post("/quotes", json={"product_id": "notebook", "quantity": 2})

    assert response.status_code == 200
    assert response.json() == {
        "subtotal_paise": 12_000,
        "discount_paise": 0,
        "tax_paise": 2_160,
        "total_paise": 14_160,
    }


def test_quote_for_one_pen() -> None:
    response = client.post("/quotes", json={"product_id": "pen", "quantity": 1})

    assert response.json()["total_paise"] == 1_239


def test_unknown_product_is_not_found() -> None:
    response = client.post("/quotes", json={"product_id": "rocket", "quantity": 1})

    assert response.status_code == 404
    assert response.json() == {"detail": "Product not found"}


@pytest.mark.parametrize("quantity", [0, 101])
def test_quantity_outside_the_limits_is_rejected(quantity: int) -> None:
    response = client.post("/quotes", json={"product_id": "pen", "quantity": quantity})

    assert response.status_code == 422


def test_shipping_fee() -> None:
    response = client.get(
        "/shipping", params={"pincode": "302001", "subtotal_paise": 10_000, "weight_grams": 500}
    )

    assert response.status_code == 200
    assert response.json() == {"fee_paise": 6_000}


def test_wrong_pincode_is_rejected() -> None:
    response = client.get(
        "/shipping", params={"pincode": "3020", "subtotal_paise": 10_000, "weight_grams": 500}
    )

    assert response.status_code == 422
    assert response.json() == {"detail": "A PIN code has six digits"}
