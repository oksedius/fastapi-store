from fastapi import FastAPI
from src.core.config import settings
from src.api.category import router as category_router
from src.api.product import router as product_router

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="API для інтернет-магазину (Категорії та Товари)",
    version="1.0.0"
)

app.include_router(category_router)
app.include_router(product_router) 

@app.get("/healthcheck", tags=["System"])
async def healthcheck():
    return {"status": "ok"}