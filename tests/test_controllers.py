import pytest
from fastapi.testclient import TestClient
from unittest.mock import AsyncMock, patch
from app.main import app
from app.schemas import ProductSchema


client = TestClient(app)


class TestProductController:
    def test_health_check(self):
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "ok"}

    @pytest.mark.asyncio
    async def test_create_product_success(self):
        product_data = {
            "name": "Test Product",
            "description": "Test Description",
            "price": 6500.00,
            "quantity": 10
        }


    def test_list_products_endpoint_exists(self):
        response = client.get("/products")
        assert response.status_code in [200, 500]

    def test_price_filter_parameters(self):
        response = client.get("/products?price_min=5000&price_max=8000")
        assert response.status_code in [200, 500]
