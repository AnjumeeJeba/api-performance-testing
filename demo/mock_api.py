"""
A lightweight REST API for demonstrating
functional and performance testing.
"""

from flask import Flask, jsonify

app = Flask(__name__)

PRODUCTS = [
    {
        "id": 1,
        "name": "Keyboard",
        "category": "Accessories",
        "price": 49.99
    },
    {
        "id": 2,
        "name": "Wireless Mouse",
        "category": "Accessories",
        "price": 29.99
    },
    {
        "id": 3,
        "name": "Monitor",
        "category": "Electronics",
        "price": 199.99
    },
    {
        "id": 4,
        "name": "Headphones",
        "category": "Audio",
        "price": 79.99
    }
]


@app.get("/health")
def health_check():
    """Return the service health status."""
    return jsonify({"status": "healthy"})


@app.get("/products")
def get_products():
    """Return all available products."""
    return jsonify(PRODUCTS)


@app.get("/products/<int:product_id>")
def get_product(product_id):
    """Retrieve an individual product."""

    product = next(
        (
            item for item in PRODUCTS
            if item["id"] == product_id
        ),
        None
    )

    if product is None:
        return jsonify({
            "error": "Product not found"
        }), 404

    return jsonify(product)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000)
