from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import delete
from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import delete
from typing import List, Optional

from src.core.database import get_db

from src.models.product import Product, ProductImage, ProductAttribute, ProductCategory
from src.models.category import Category

from src.schemas.product import (
    ProductCreate, 
    ProductResponse, 
    ProductUpdate, 
    ProductListResponse,
    ProductImageCreate, 
    ProductImageResponse, 
    ProductImageUpdate,
    ProductAttributeCreate, 
    ProductAttributeResponse, 
    ProductAttributeUpdate,
    ProductCategoryCreate, 
    ProductCategoryResponse
)

router = APIRouter(prefix="/product", tags=["Products"])


router = APIRouter(prefix="/product", tags=["Products"])

@router.post("", response_model=ProductResponse)
async def create_product(product_in: ProductCreate, db: AsyncSession = Depends(get_db)):
    new_product = Product(**product_in.model_dump())
    db.add(new_product)
    await db.commit()
    await db.refresh(new_product)
    return new_product

@router.get("", response_model=List[ProductListResponse])
async def get_products(
    search: Optional[str] = None,
    price_from: Optional[float] = None,
    price_to: Optional[float] = None,
    sort_by: str = Query("name", description="Sort by 'name' or 'price'"),
    sort_order: str = Query("asc", description="asc or desc"),
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(Product))
    products = result.scalars().all()
    
    response_list = []
    for prod in products:
        if price_from is not None and prod.price < price_from:
            continue
        if price_to is not None and prod.price > price_to:
            continue
        if search and search.lower() not in prod.name.lower():
            continue
            
        response_list.append(
            ProductListResponse(
                product_id=prod.product_id,
                name=prod.name,
                price=prod.price,
                category_name="Категорія (тимчасово пуста)" 
            )
        )
        
    reverse = (sort_order.lower() == "desc")
    if sort_by == "price":
        response_list.sort(key=lambda x: x.price, reverse=reverse)
    else:
        response_list.sort(key=lambda x: x.name, reverse=reverse)
        
    return response_list

@router.get("/{product_id}", response_model=ProductResponse)
async def get_product(product_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Product).where(Product.product_id == product_id))
    product = result.scalar_one_or_none()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.patch("/{product_id}", response_model=ProductResponse)
async def update_product(product_id: int, product_in: ProductUpdate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Product).where(Product.product_id == product_id))
    product = result.scalar_one_or_none()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
        
    update_data = product_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(product, field, value)
        
    await db.commit()
    await db.refresh(product)
    return product

@router.delete("/{product_id}")
async def delete_product(product_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Product).where(Product.product_id == product_id))
    product = result.scalar_one_or_none()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
        
    await db.execute(delete(Product).where(Product.product_id == product_id))
    await db.commit()
    return {"message": "Product deleted successfully"}

@router.post("/{product_id}/image", response_model=ProductImageResponse)
async def add_product_image(product_id: int, image_in: ProductImageCreate, db: AsyncSession = Depends(get_db)):
    new_image = ProductImage(**image_in.model_dump(), product_id=product_id)
    db.add(new_image)
    await db.commit()
    await db.refresh(new_image)
    return new_image

@router.delete("/{product_id}/image/{product_image_id}")
async def delete_product_image(product_id: int, product_image_id: int, db: AsyncSession = Depends(get_db)):
    await db.execute(delete(ProductImage).where(ProductImage.product_image_id == product_image_id, ProductImage.product_id == product_id))
    await db.commit()
    return {"message": "Image deleted"}

@router.post("/{product_id}/attribute", response_model=ProductAttributeResponse)
async def add_product_attribute(product_id: int, attr_in: ProductAttributeCreate, db: AsyncSession = Depends(get_db)):
    new_attr = ProductAttribute(**attr_in.model_dump(), product_id=product_id)
    db.add(new_attr)
    await db.commit()
    await db.refresh(new_attr)
    return new_attr

@router.delete("/{product_id}/attribute/{product_attribute_id}")
async def delete_product_attribute(product_id: int, product_attribute_id: int, db: AsyncSession = Depends(get_db)):
    await db.execute(delete(ProductAttribute).where(ProductAttribute.product_attribute_id == product_attribute_id, ProductAttribute.product_id == product_id))
    await db.commit()
    return {"message": "Attribute deleted"}

@router.post("/{product_id}/category")
async def add_product_category(product_id: int, cat_in: ProductCategoryCreate, db: AsyncSession = Depends(get_db)):
    new_prod_cat = ProductCategory(product_id=product_id, category_id=cat_in.category_id)
    db.add(new_prod_cat)
    await db.commit()
    return {"message": "Category added to product"}

@router.delete("/{product_id}/category/{product_category_id}")
async def delete_product_category(product_id: int, product_category_id: int, db: AsyncSession = Depends(get_db)):
    await db.execute(delete(ProductCategory).where(ProductCategory.product_category_id == product_category_id, ProductCategory.product_id == product_id))
    await db.commit()
    return {"message": "Category removed from product"}