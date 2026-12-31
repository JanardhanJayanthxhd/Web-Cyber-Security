from fastapi import APIRouter, Depends, HTTPException, Query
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
        rows = db.query(models.Product).filter(models.Product.name.ilike(search)).all()
        return [dict(row) for row in rows]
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


@router.get("/bulk")
def bulk_products(limit: int = 100, db: Session = Depends(get_db)):
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=400, detail="Limit must be between 1 and 100")
    return [
        {"id": product.id, "name": product.name}
        for product in db.query(models.Product).limit(limit).all()
    ]
