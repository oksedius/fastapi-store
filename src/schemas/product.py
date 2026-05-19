from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class ProductBase(BaseModel):
    name: str
    description: Optional[str] = None
    seo_keyword: Optional[str] = None
    meta_title: Optional[str] = None
    meta_description: Optional[str] = None
    meta_keyword: Optional[str] = None
    image: Optional[str] = None
    status: int = 0
    price: float = 0.0
    model: Optional[str] = None
    manufacturer_id: Optional[int] = None

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[int] = None
    price: Optional[float] = None

class ProductResponse(ProductBase):
    product_id: int
    rating: float
    viewed: int
    date_added: datetime
    date_modify: datetime

    class Config:
        from_attributes = True

class ProductListResponse(BaseModel):
    product_id: int
    name: str
    price: float
    category_name: Optional[str] = None

class ProductImageCreate(BaseModel):
    image: str
    sort_order: int = 0

class ProductImageUpdate(BaseModel):
    sort_order: int

class ProductImageResponse(ProductImageCreate):
    product_image_id: int
    product_id: int
    class Config:
        from_attributes = True

class ProductAttributeCreate(BaseModel):
    group_name: Optional[str] = None
    name: str
    value: str
    sort_order: int = 0

class ProductAttributeUpdate(BaseModel):
    group_name: Optional[str] = None
    name: Optional[str] = None
    value: Optional[str] = None
    sort_order: Optional[int] = None

class ProductAttributeResponse(ProductAttributeCreate):
    product_attribute_id: int
    product_id: int
    class Config:
        from_attributes = True

class ProductCategoryCreate(BaseModel):
    category_id: int

class ProductCategoryResponse(BaseModel):
    product_category_id: int
    product_id: int
    category_id: int
    category_name: Optional[str] = None 
    class Config:
        from_attributes = True