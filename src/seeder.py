import asyncio
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.core.database import AsyncSessionLocal, engine 
from src.models.category import Category

async def seed_data():
    async with AsyncSessionLocal() as session:
        print("Починаємо наповнення бази...")

        moto_cat = Category(name="Для мотоцикліста", parent_category_id=None)
        bike_cat = Category(name="Для мотоцикла", parent_category_id=None)
        session.add_all([moto_cat, bike_cat])
        await session.commit()

        acc_cat = Category(name="Аксесуари", parent_category_id=moto_cat.category_id)
        shoes_cat = Category(name="Взуття", parent_category_id=moto_cat.category_id)
        best_cat = Category(name="Бестселери", parent_category_id=moto_cat.category_id)
        session.add_all([acc_cat, shoes_cat, best_cat])
        await session.commit()

        bag_cat = Category(name="Рюкзаки", parent_category_id=acc_cat.category_id)
        mask_cat = Category(name="Балаклави та коміри", parent_category_id=acc_cat.category_id)
        knee_cat = Category(name="Накладки на коліна", parent_category_id=acc_cat.category_id)
        session.add_all([bag_cat, mask_cat, knee_cat])
        await session.commit()

        short_shoes = Category(name="Короткі", parent_category_id=shoes_cat.category_id)
        adv_shoes = Category(name="Пригоди", parent_category_id=shoes_cat.category_id)
        session.add_all([short_shoes, adv_shoes])
        await session.commit()

        print(" Базу успішно заповнено демо-даними!")
    
    await engine.dispose()

if __name__ == "__main__":
    if sys.platform == 'win32':
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
        
    asyncio.run(seed_data())