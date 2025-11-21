import pytest
from app.exceptions import ProductNotFoundError, InsertionError


class TestExceptions:
    def test_product_not_found_error(self):
        product_id = "507f1f77bcf86cd799439011"
        with pytest.raises(ProductNotFoundError) as exc_info:
            raise ProductNotFoundError(product_id)
        assert product_id in exc_info.value.message

    def test_insertion_error(self):
        error_msg = "Database connection failed"
        with pytest.raises(InsertionError) as exc_info:
            raise InsertionError(error_msg)
        assert error_msg in exc_info.value.message
