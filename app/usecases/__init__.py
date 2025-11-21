from typing import List, Optional
from datetime import datetime
from bson import ObjectId
from app.database import mongo
from app.schemas import ProductSchema, ProductUpdateSchema
from app.exceptions import ProductNotFoundError, InsertionError


class ProductUseCase:
    def __init__(self):
        self.collection_name = "products"

    async def create(self, product: ProductSchema) -> ProductSchema:
        try:
            collection = mongo.db[self.collection_name]
            product_dict = product.model_dump(exclude={"id"})
            result = await collection.insert_one(product_dict)
            product.id = str(result.inserted_id)
            return product
        except Exception as e:
            raise InsertionError(f"Error inserting product: {str(e)}")

    async def list(self, skip: int = 0, limit: int = 10, price_min: Optional[float] = None, price_max: Optional[float] = None) -> List[ProductSchema]:
        collection = mongo.db[self.collection_name]
        
        filter_query = {}
        if price_min is not None or price_max is not None:
            filter_query["price"] = {}
            if price_min is not None:
                filter_query["price"]["$gt"] = price_min
            if price_max is not None:
                filter_query["price"]["$lt"] = price_max

        cursor = collection.find(filter_query).skip(skip).limit(limit)
        products = await cursor.to_list(length=limit)
        
        return [ProductSchema(**product) for product in products]

    async def get(self, product_id: str) -> ProductSchema:
        collection = mongo.db[self.collection_name]
        
        try:
            product_obj_id = ObjectId(product_id)
        except Exception:
            raise ProductNotFoundError(product_id)
        
        product = await collection.find_one({"_id": product_obj_id})
        
        if not product:
            raise ProductNotFoundError(product_id)
        
        return ProductSchema(**product)

    async def update(self, product_id: str, update_data: ProductUpdateSchema) -> ProductSchema:
        collection = mongo.db[self.collection_name]
        
        try:
            product_obj_id = ObjectId(product_id)
        except Exception:
            raise ProductNotFoundError(product_id)

        update_dict = update_data.model_dump(exclude_unset=True, exclude={"updated_at"})
        update_dict["updated_at"] = update_data.updated_at or datetime.utcnow()

        result = await collection.find_one_and_update(
            {"_id": product_obj_id},
            {"$set": update_dict},
            return_document=True
        )

        if not result:
            raise ProductNotFoundError(product_id)

        return ProductSchema(**result)

    async def delete(self, product_id: str) -> None:
        collection = mongo.db[self.collection_name]
        
        try:
            product_obj_id = ObjectId(product_id)
        except Exception:
            raise ProductNotFoundError(product_id)

        result = await collection.delete_one({"_id": product_obj_id})

        if result.deleted_count == 0:
            raise ProductNotFoundError(product_id)
