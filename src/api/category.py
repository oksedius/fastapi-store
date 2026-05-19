from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import delete
from typing import List, Optional

from src.core.database import get_db
from src.models.category import Category
from src.schemas.category import CategoryCreate, CategoryResponse, CategoryUpdate, CategoryListResponse

router = APIRouter(prefix="/category", tags=["Categories"])

@router.post("", response_model=CategoryResponse)
async def create_category(category_in: CategoryCreate, db: AsyncSession = Depends(get_db)):
    new_category = Category(**category_in.model_dump())
    db.add(new_category)
    await db.commit()
    await db.refresh(new_category)
    return new_category

@router.get("", response_model=List[CategoryListResponse])
async def get_categories(
    search: Optional[str] = None,
    status: Optional[int] = None,
    sort_by: str = Query("name", description="Sort by 'name' or 'id'"),
    sort_order: str = Query("asc", description="asc or desc"),
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(Category))
    all_categories = result.scalars().all()
    
    cat_dict = {cat.category_id: cat for cat in all_categories}
    
    def get_full_name(cat: Category) -> str:
        names = [cat.name]
        parent_id = cat.parent_category_id
        while parent_id and parent_id != 0 and parent_id in cat_dict:
            parent = cat_dict[parent_id]
            names.append(parent.name)
            parent_id = parent.parent_category_id
        return " > ".join(reversed(names))
    
    response_list = []
    for cat in all_categories:
        if status is not None and cat.status != status:
            continue
            
        full_name = get_full_name(cat)
        
        if search:
            if not (search.lower() in full_name.lower() or search == str(cat.category_id)):
                continue
                
        response_list.append(
            CategoryListResponse(
                category_id=cat.category_id,
                name=full_name,
                status=cat.status
            )
        )
        
    reverse = (sort_order.lower() == "desc")
    if sort_by == "id":
        response_list.sort(key=lambda x: x.category_id, reverse=reverse)
    else:
        response_list.sort(key=lambda x: x.name, reverse=reverse)
        
    return response_list

@router.get("/{category_id}", response_model=CategoryResponse)
async def get_category(category_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Category).where(Category.category_id == category_id))
    category = result.scalar_one_or_none()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category

@router.patch("/{category_id}", response_model=CategoryResponse)
async def update_category(category_id: int, category_in: CategoryUpdate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Category).where(Category.category_id == category_id))
    category = result.scalar_one_or_none()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
        
    update_data = category_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(category, field, value)
        
    await db.commit()
    await db.refresh(category)
    return category

@router.delete("/{category_id}")
async def delete_category(category_id: int, db: AsyncSession = Depends(get_db)):
    async def delete_recursive(cat_id: int):
        result = await db.execute(select(Category.category_id).where(Category.parent_category_id == cat_id))
        sub_cats = result.scalars().all()
        for sub_id in sub_cats:
            await delete_recursive(sub_id) 
            
        await db.execute(delete(Category).where(Category.category_id == cat_id))

    result = await db.execute(select(Category).where(Category.category_id == category_id))
    if not result.scalar_one_or_none():
        raise HTTPException(status_code=404, detail="Category not found")

    await delete_recursive(category_id)
    await db.commit()
    return {"message": "Category and all subcategories deleted successfully"}