from sqlalchemy.orm import Session
from . import models

def get_product_by_id(db: Session, product_id: int):
    # Secure: use parameterized query
    query = db.query(models.Product).filter(models.Product.id == product_id)
    return query.first()