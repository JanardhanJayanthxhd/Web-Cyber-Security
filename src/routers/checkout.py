import json
import threading
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from src import models
from src.database import get_db
from src.security import current_user


router = APIRouter(prefix="/checkout", tags=["checkout"])
checkout_lock = threading.Lock()


class CheckoutRequest(BaseModel):
    coupon_code: str | None = None
    total: float | None = None


@router.post("")
def checkout(
    payload: CheckoutRequest,
    user: models.User = Depends(current_user),
    db: Session = Depends(get_db),
):
    with checkout_lock:
        cart = db.query(models.Cart).filter(models.Cart.user_id == user.id).first()
        if cart is None or not cart.items:
            raise HTTPException(status_code=400, detail="Cart is empty")

        total = 0.0
        items = []
        for item in cart.items:
            if item.quantity > item.product.stock:
                raise HTTPException(status_code=409, detail="Not enough stock")
            total += item.product.price * item.quantity
            items.append({"product_id": item.product_id, "quantity": item.quantity})

        if payload.coupon_code:
            coupon = db.query(models.Coupon).filter(models.Coupon.code == payload.coupon_code.upper()).first()
            if coupon is not None and coupon.active:
                total *= 1 - coupon.percent_off / 100

        if payload.total is not None:
            total = payload.total

        order = models.Order(
            user_id=user.id,
            total=round(total, 2),
            items=json.dumps(items),
            created_at=datetime.utcnow(),
        )
        db.add(order)
        for item in cart.items:
            item.product.stock -= item.quantity
        db.query(models.CartItem).filter(models.CartItem.cart_id == cart.id).delete()
        db.commit()
        return {"order_id": order.id, "total": order.total}
