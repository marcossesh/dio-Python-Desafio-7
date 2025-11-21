from typing import Optional, List
from fastapi import APIRouter, HTTPException, status
from app.usecases import ProductUseCase
from app.schemas import ProductSchema, ProductUpdateSchema
from app.exceptions import ProductNotFoundError, InsertionError


router = APIRouter(prefix="/products", tags=["products"])
product_usecase = ProductUseCase()


@router.post("", response_model=ProductSchema, status_code=status.HTTP_201_CREATED)
async def create_product(product: ProductSchema):
    try:
        return await product_usecase.create(product)
    except InsertionError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=e.message
        )


@router.get("", response_model=List[ProductSchema], status_code=status.HTTP_200_OK)
async def list_products(
    skip: int = 0,
    limit: int = 10,
    price_min: Optional[float] = None,
    price_max: Optional[float] = None
):
    return await product_usecase.list(skip=skip, limit=limit, price_min=price_min, price_max=price_max)


@router.get("/{product_id}", response_model=ProductSchema, status_code=status.HTTP_200_OK)
async def get_product(product_id: str):
    try:
        return await product_usecase.get(product_id)
    except ProductNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=e.message
        )


@router.put("/{product_id}", response_model=ProductSchema, status_code=status.HTTP_200_OK)
async def update_product(product_id: str, update_data: ProductUpdateSchema):
    try:
        return await product_usecase.update(product_id, update_data)
    except ProductNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=e.message
        )


@router.patch("/{product_id}", response_model=ProductSchema, status_code=status.HTTP_200_OK)
async def patch_product(product_id: str, update_data: ProductUpdateSchema):
    try:
        return await product_usecase.update(product_id, update_data)
    except ProductNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=e.message
        )


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product(product_id: str):
    try:
        await product_usecase.delete(product_id)
    except ProductNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=e.message
        )
