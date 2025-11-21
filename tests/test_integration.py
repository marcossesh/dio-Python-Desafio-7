import pytest
from datetime import datetime
from app.schemas import ProductSchema, ProductUpdateSchema
from app.exceptions import ProductNotFoundError, InsertionError
from app.usecases import ProductUseCase


class TestProductIntegration:

    def test_product_schema_creation_with_all_fields(self):
        product_data = {
            "name": "Produto Premium",
            "description": "Descrição do produto premium",
            "price": 6500.00,
            "quantity": 5,
        }
        product = ProductSchema(**product_data)
        
        assert product.name == "Produto Premium"
        assert product.description == "Descrição do produto premium"
        assert product.price == 6500.00
        assert product.quantity == 5
        assert isinstance(product.created_at, datetime)
        assert isinstance(product.updated_at, datetime)

    def test_product_update_schema_with_price_filter(self):

        product_data = {
            "name": "Produto",
            "description": "Desc",
            "price": 6500.00,
            "quantity": 10
        }
        product = ProductSchema(**product_data)
        assert 5000 < product.price < 8000, "Preço deve estar entre 5000 e 8000"

    def test_product_update_with_custom_updated_at(self):
        custom_date = datetime(2024, 11, 20, 15, 30, 0)
        update_data = ProductUpdateSchema(
            name="Nome Atualizado",
            updated_at=custom_date
        )
        
        assert update_data.name == "Nome Atualizado"
        assert update_data.updated_at == custom_date

    def test_product_update_partial_update(self):
        update_data = ProductUpdateSchema(price=7500.00)
        
        assert update_data.price == 7500.00
        assert update_data.name is None
        assert update_data.description is None
        assert update_data.quantity is None

    def test_product_not_found_exception_message(self):
        product_id = "507f1f77bcf86cd799439011"
        
        with pytest.raises(ProductNotFoundError) as exc_info:
            raise ProductNotFoundError(product_id)
        
        assert product_id in exc_info.value.message
        assert "not found" in exc_info.value.message.lower()

    def test_insertion_error_exception_message(self):
        error_msg = "Falha ao inserir no banco de dados"
        
        with pytest.raises(InsertionError) as exc_info:
            raise InsertionError(error_msg)
        
        assert error_msg in exc_info.value.message

    def test_price_filter_logic_min_max(self):
        products = [
            {"price": 4000.00},
            {"price": 6500.00},
            {"price": 7000.00},
            {"price": 8500.00},
        ]
        
        price_min = 5000.00
        price_max = 8000.00
        
        filtered = [
            p for p in products 
            if price_min < p["price"] < price_max
        ]
        
        assert len(filtered) == 2
        assert filtered[0]["price"] == 6500.00
        assert filtered[1]["price"] == 7000.00

    def test_product_schema_with_object_id(self):
        product_data = {
            "id": "507f1f77bcf86cd799439011",
            "name": "Produto com ID",
            "description": "Teste",
            "price": 100.00,
            "quantity": 1
        }
        product = ProductSchema(**product_data)
        
        assert product.id == "507f1f77bcf86cd799439011"

    def test_multiple_products_with_price_range(self):
        products_data = [
            {"name": "P1", "description": "Desc1", "price": 6000.00, "quantity": 1},
            {"name": "P2", "description": "Desc2", "price": 6500.00, "quantity": 2},
            {"name": "P3", "description": "Desc3", "price": 7000.00, "quantity": 3},
            {"name": "P4", "description": "Desc4", "price": 7500.00, "quantity": 4},
        ]
        
        products = [ProductSchema(**data) for data in products_data]
        
        for product in products:
            assert 5000 < product.price < 8000

    def test_product_created_and_updated_timestamps(self):
        before_creation = datetime.utcnow()
        product = ProductSchema(
            name="Produto",
            description="Desc",
            price=100.00,
            quantity=1
        )
        after_creation = datetime.utcnow()
        
        assert before_creation <= product.created_at <= after_creation
        assert before_creation <= product.updated_at <= after_creation
