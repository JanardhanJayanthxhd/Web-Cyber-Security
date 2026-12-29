from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from src import models
from src.database import get_db


router = APIRouter(prefix="/products", tags=["products"])


@router.get("")
def list_products(
    search: str = Query(default="", max_length=80),
    db: Session = Depends(get_db),
):
    query = db.query(models.Product)
    if search:
        query = query.filter(models.Product.name.contains(search))
    return [
        {
            "id": product.id,
            "name": product.name,
            "description": product.description,
            "price": product.price,
            "stock": product.stock,
        }
        for product in query.limit(100).all()
    ]
