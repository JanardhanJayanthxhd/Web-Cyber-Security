from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src import models
from src.database import get_db
from src.security import current_user

router = APIRouter(prefix="/orders", tags=["orders"])


@router.get("")
def list_orders(
    user: models.User = Depends(current_user),
    db: Session = Depends(get_db),
):
    orders = db.query(models.Order).filter(models.Order.user_id == user.id).all()
    return [
        {"id": order.id, "total": order.total, "items": order.items} for order in orders
    ]


@router.get("/{order_id}")
def get_order(
    order_id: int,
    user: models.User = Depends(current_user),
    db: Session = Depends(get_db),
):
    order = (
        db.query(models.Order)
        .filter(models.Order.id == order_id, models.Order.user_id == user.id)
        .first()
    )

    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return {"id": order.id, "total": order.total, "items": order.items}
