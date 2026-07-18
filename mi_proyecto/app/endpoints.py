import time
from fastapi import APIRouter
from app.middlewares import REQUEST_COUNTERS

router = APIRouter()

@router.get("/")
async def root():
    return {"message": "Bienvenido a la API segura y organizada"}

@router.get("/items")
async def get_items():
    time.sleep(0.1)  # Simula retraso
    return {"items": ["item1", "item2", "item3"]}

@router.get("/stats")
async def get_stats():
    return {"analytics": REQUEST_COUNTERS}