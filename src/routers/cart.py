from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from src import crud, models
from src.database import get_db
from src.security import current_user

router = APIRouter(prefix="/cart", tags=["cart"])


class CartItemRequest(BaseModel):
    product_id: int
    quantity: int = Field(default=1, ge=1, le=20)


@router.get("")
def get_cart(
    user: models.User = Depends(current_user),
    db: Session = Depends(get_db),
):
    cart = crud.get_or_create_cart(db, user.id)
    return [
        {
            "product_id": item.product_id,
            "name": item.product.name,
            "price": item.product.price,
            "quantity": item.quantity,
        }
        for item in cart.items
    ]


@router.post("/items")
def add_item(
    payload: CartItemRequest,
    user: models.User = Depends(current_user),
    db: Session = Depends(get_db),
):
    product = crud.get_product_by_id(db, payload.product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    cart = crud.get_or_create_cart(db, user.id)
    item = next(
        (item for item in cart.items if item.product_id == payload.product_id), None
    )
    if item is None:
        item = models.CartItem(
            cart_id=cart.id, product_id=product.id, quantity=payload.quantity
        )
        db.add(item)
    else:
        item.quantity = min(item.quantity + payload.quantity, 20)
    db.commit()
    return {"status": "added"}
