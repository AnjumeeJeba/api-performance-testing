"""
Functional tests for the demonstration REST API.
"""

import pytest

from demo.mock_api import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as test_client:
        yield test_client


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json()["status"] == "healthy"


def test_product_list(client):
    response = client.get("/products")

    assert response.status_code == 200
    assert isinstance(response.get_json(), list)
    assert len(response.get_json()) > 0


def test_product_details(client):
    response = client.get("/products/1")

    assert response.status_code == 200
    assert response.get_json()["id"] == 1


def test_product_not_found(client):
    response = client.get("/products/999")

    assert response.status_code == 404
    assert "error" in response.get_json()


def test_product_schema(client):
    response = client.get("/products")

    required_fields = {
        "id",
        "name",
        "category",
        "price"
    }

    for product in response.get_json():
        assert required_fields.issubset(product)
        assert product["price"] >= 0


def test_response_content_type(client):
    response = client.get("/products")

    assert response.is_json
