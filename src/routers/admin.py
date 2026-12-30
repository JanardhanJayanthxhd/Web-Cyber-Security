from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from src import models
from src.database import get_db
from src.security import admin_user

router = APIRouter(prefix="/admin", tags=["admin"])


@router.post("/products")
def create_product(
    name: str,
    price: float,
    stock: int,
    admin: models.User = Depends(admin_user),
    db: Session = Depends(get_db),
):
    product = models.Product(name=name, description="", price=price, stock=stock)
    db.add(product)
    db.commit()
    db.refresh(product)
    return {"id": product.id, "name": product.name}


@router.get("/users")
def list_users(
    admin: models.User = Depends(admin_user),
    db: Session = Depends(get_db),
):
    return [
        {"id": user.id, "username": user.username, "is_admin": user.is_admin}
        for user in db.query(models.User).all()
    ]
