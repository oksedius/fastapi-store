from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class CategoryBase(BaseModel):
    name: str
    description: Optional[str] = None
    parent_category_id: Optional[int] = None 
    seo_keyword: Optional[str] = None
    meta_title: Optional[str] = None
    meta_description: Optional[str] = None
    meta_keyword: Optional[str] = None
    image: Optional[str] = None
    status: int = 1

class CategoryCreate(CategoryBase):
    pass

class CategoryUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    parent_category_id: Optional[int] = None
    seo_keyword: Optional[str] = None
    meta_title: Optional[str] = None
    meta_description: Optional[str] = None
    meta_keyword: Optional[str] = None
    image: Optional[str] = None
    status: Optional[int] = None

class CategoryResponse(CategoryBase):
    category_id: int
    date_added: datetime
    date_modify: datetime

    class Config:
        from_attributes = True


class CategoryListResponse(BaseModel):
    category_id: int
    name: str
    status: int