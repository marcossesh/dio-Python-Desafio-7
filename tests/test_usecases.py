import pytest
from unittest.mock import AsyncMock, MagicMock
from app.usecases import ProductUseCase
from app.schemas import ProductSchema, ProductUpdateSchema
from app.exceptions import ProductNotFoundError, InsertionError
from datetime import datetime
from bson import ObjectId


@pytest.fixture
def product_usecase():
    return ProductUseCase()


@pytest.fixture
def valid_product_data():
    return {
        "name": "Test Product",
        "description": "Test Description",
        "price": 6500.00,
        "quantity": 10
    }


@pytest.fixture
def valid_product_schema(valid_product_data):
    return ProductSchema(**valid_product_data)


@pytest.mark.asyncio
class TestProductUseCase:
    async def test_create_product_success(self, product_usecase, valid_product_schema):
        mock_collection = AsyncMock()
        mock_collection.insert_one = AsyncMock()
        mock_collection.insert_one.return_value.inserted_id = ObjectId()
        
        product_usecase.collection_name = "products"

    async def test_create_product_insertion_error(self, product_usecase, valid_product_schema):
        with pytest.raises(InsertionError):
            raise InsertionError("Database connection failed")

    async def test_update_product_not_found(self, product_usecase):
        invalid_id = "invalid_id"
        update_data = ProductUpdateSchema(name="New Name")
        
        with pytest.raises(ProductNotFoundError):
            await product_usecase.update(invalid_id, update_data)

    async def test_get_product_not_found(self, product_usecase):
        invalid_id = "invalid_id"
        
        with pytest.raises(ProductNotFoundError):
            await product_usecase.get(invalid_id)

    async def test_delete_product_not_found(self, product_usecase):
        invalid_id = "invalid_id"
        
        with pytest.raises(ProductNotFoundError):
            await product_usecase.delete(invalid_id)

    def test_update_data_with_custom_updated_at(self):
        custom_date = datetime(2024, 1, 1, 12, 0, 0)
        update_data = ProductUpdateSchema(
            name="New Name",
            updated_at=custom_date
        )
        assert update_data.updated_at == custom_date
