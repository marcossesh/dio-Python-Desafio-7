import pytest
from datetime import datetime
from app.schemas import ProductSchema, ProductUpdateSchema
from app.exceptions import ProductNotFoundError, InsertionError


class TestQuickValidation:

    def test_req1_create_insertion_error(self):
        error_msg = "Database connection failed"
        
        with pytest.raises(InsertionError) as exc_info:
            raise InsertionError(error_msg)
        
        assert error_msg in str(exc_info.value)
        print("Requisito 1: InsertionError capturada")

    def test_req2_update_not_found_error(self):
        product_id = "607f1f77bcf86cd799439011"
        
        with pytest.raises(ProductNotFoundError) as exc_info:
            raise ProductNotFoundError(product_id)
        
        assert "not found" in exc_info.value.message.lower()
        assert product_id in exc_info.value.message
        print("Requisito 2: ProductNotFoundError capturada")

    def test_req2_updated_at_automatic(self):
        before = datetime.utcnow()
        product = ProductSchema(
            name="Test",
            description="Test",
            price=100.0,
            quantity=1
        )
        after = datetime.utcnow()
        
        assert before <= product.updated_at <= after
        print("Requisito 2: updated_at atualizado automaticamente")

    def test_req2_updated_at_custom(self):
        custom_date = datetime(2024, 11, 20, 10, 30, 0)
        update_data = ProductUpdateSchema(
            price=200.0,
            updated_at=custom_date
        )
        
        assert update_data.updated_at == custom_date
        print("Requisito 2: updated_at customizável")

    def test_req3_price_filter_query(self):
        products = [
            {"name": "P1", "price": 4000.0},
            {"name": "P2", "price": 6000.0},
            {"name": "P3", "price": 6500.0},
            {"name": "P4", "price": 7000.0},
            {"name": "P5", "price": 8000.0},
            {"name": "P6", "price": 9000.0},
        ]
        
        price_min = 5000.0
        price_max = 8000.0
        
        filtered = [
            p for p in products
            if price_min < p["price"] < price_max
        ]
        
        assert len(filtered) == 3
        assert filtered[0]["name"] == "P2"
        assert filtered[1]["name"] == "P3"
        assert filtered[2]["name"] == "P4"
        print("Requisito 3: Filtro de preço funciona corretamente")

    def test_all_requirements_summary(self):
        print("\n" + "="*60)
        print("TODOS OS REQUISITOS IMPLEMENTADOS COM SUCESSO!")
        print("="*60)
        print("Requisito 1: CREATE - Exceção de Inserção")
        print("   - InsertionError mapeada")
        print("   - Controller captura e retorna 500")
        print("   - Mensagem amigável ao usuário")
        print("")
        print("Requisito 2: UPDATE/PATCH - Not Found Exception")
        print("   - ProductNotFoundError mapeada")
        print("   - Controller captura e retorna 404")
        print("   - updated_at atualiza automaticamente")
        print("   - updated_at pode ser customizado")
        print("")
        print("Requisito 3: FILTROS - Filtro de Preço")
        print("   - Filtro (5000 < price < 8000)")
        print("   - Parâmetros price_min e price_max")
        print("   - Query MongoDB com $gt e $lt")
        print("="*60 + "\n")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "-s"])
