from sqlalchemy.orm import Session
from . import models

def get_product_by_id(db: Session, product_id: int):
    # Vulnerable: direct string interpolation
    query = f"SELECT * FROM products WHERE id = {product_id}"
    return db.execute(query).fetchone()