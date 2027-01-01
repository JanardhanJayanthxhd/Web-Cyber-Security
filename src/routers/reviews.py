from html import escape

from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from src import models
from src.database import get_db
from src.security import current_user

router = APIRouter(prefix="/reviews", tags=["reviews"])


class ReviewRequest(BaseModel):
    product_id: int
    body: str = Field(min_length=1, max_length=500)


@router.post("")
def create_review(
    payload: ReviewRequest,
    user: models.User = Depends(current_user),
    db: Session = Depends(get_db),
):
    review = models.Review(
        product_id=payload.product_id,
        user_id=user.id,
        body=escape(payload.body),
    )
    db.add(review)
    db.commit()
    db.refresh(review)
    return {"id": review.id, "product_id": review.product_id, "body": review.body}


@router.get("/product/{product_id}")
def list_reviews(product_id: int, db: Session = Depends(get_db)):
    reviews = (
        db.query(models.Review).filter(models.Review.product_id == product_id).all()
    )
    return [{"id": review.id, "body": review.body} for review in reviews]
