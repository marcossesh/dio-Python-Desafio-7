import pytest
from app.schemas import ProductSchema, ProductUpdateSchema
from datetime import datetime


@pytest.fixture
def valid_product_data():
    return {
        "name": "Test Product",
        "description": "Test Description",
        "price": 100.00,
        "quantity": 10
    }


@pytest.fixture
def valid_product(valid_product_data):
    return ProductSchema(**valid_product_data)


class TestProductSchema:
    def test_create_product_schema(self, valid_product_data):
        product = ProductSchema(**valid_product_data)
        assert product.name == valid_product_data["name"]
        assert product.description == valid_product_data["description"]
        assert product.price == valid_product_data["price"]
        assert product.quantity == valid_product_data["quantity"]
        assert product.created_at is not None
        assert product.updated_at is not None

    def test_product_schema_with_id(self, valid_product_data):
        valid_product_data["id"] = "507f1f77bcf86cd799439011"
        product = ProductSchema(**valid_product_data)
        assert product.id == "507f1f77bcf86cd799439011"

    def test_product_update_schema_partial(self, valid_product):
        update_data = ProductUpdateSchema(price=150.00)
        assert update_data.name is None
        assert update_data.price == 150.00

    def test_product_update_schema_with_updated_at(self):
        now = datetime.utcnow()
        update_data = ProductUpdateSchema(name="New Name", updated_at=now)
        assert update_data.name == "New Name"
        assert update_data.updated_at == now
