class ProductNotFoundError(Exception):
    def __init__(self, product_id: str):
        self.product_id = product_id
        self.message = f"Product with id {product_id} not found"
        super().__init__(self.message)


class InsertionError(Exception):
    def __init__(self, message: str):
        self.message = message
        super().__init__(self.message)
