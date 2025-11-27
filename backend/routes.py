"""API route handlers for fruits endpoints."""

from fastapi import APIRouter
from models import Fruit, Fruits
from database import get_all_fruits, add_fruit

router = APIRouter(prefix="/fruits", tags=["fruits"])


@router.get("", response_model=Fruits)
async def list_fruits():
    """Get all fruits."""
    return Fruits(fruits=get_all_fruits())


@router.post("", response_model=Fruit)
async def create_fruit(fruit: Fruit):
    """Add a new fruit."""
    return add_fruit(fruit)
