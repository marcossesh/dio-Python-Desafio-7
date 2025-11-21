from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field
from bson import ObjectId


class ProductSchema(BaseModel):
    id: Optional[str] = Field(None, alias="_id")
    name: str
    description: str
    price: float
    quantity: int
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
        json_schema_extra = {
            "example": {
                "name": "Product Name",
                "description": "Product Description",
                "price": 10.00,
                "quantity": 100,
            }
        }


class ProductUpdateSchema(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    quantity: Optional[int] = None
    updated_at: Optional[datetime] = None

    class Config:
        json_schema_extra = {
            "example": {
                "name": "Updated Product Name",
                "price": 20.00,
            }
        }
