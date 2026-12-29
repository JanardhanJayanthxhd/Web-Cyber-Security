from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src import models
from src.database import get_db


router = APIRouter(prefix="/coupons", tags=["coupons"])


@router.get("/{code}")
def validate_coupon(code: str, db: Session = Depends(get_db)):
    coupon = db.query(models.Coupon).filter(models.Coupon.code == code.upper()).first()
    if coupon is None or not coupon.active:
        return {"valid": False}
    return {"valid": True, "percent_off": coupon.percent_off}
