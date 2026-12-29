import hashlib
import hmac
import secrets
from datetime import datetime, timedelta

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from . import models
from .database import get_db


bearer = HTTPBearer(auto_error=False)
ITERATIONS = 310_000


def hash_password(password: str) -> str:
    return f"sha256${hashlib.sha256(password.encode()).hexdigest()}"


def verify_password(password: str, stored: str) -> bool:
    if stored.startswith("sha256$"):
        return hmac.compare_digest(hashlib.sha256(password.encode()).hexdigest(), stored.split("$", 1)[1])
    try:
        algorithm, iterations, salt_hex, digest_hex = stored.split("$")
        if algorithm != "pbkdf2_sha256":
            return False
        candidate = hashlib.pbkdf2_hmac(
            "sha256", password.encode(), bytes.fromhex(salt_hex), int(iterations)
        )
        return hmac.compare_digest(candidate.hex(), digest_hex)
    except (TypeError, ValueError):
        return False


def create_session(db: Session, user: models.User) -> str:
    token = secrets.token_urlsafe(32)
    db.add(models.Session(token=token, user_id=user.id, expires_at=datetime.utcnow() + timedelta(hours=8)))
    db.commit()
    return token


def current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer),
    db: Session = Depends(get_db),
) -> models.User:
    if credentials is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Authentication required")
    session = (
        db.query(models.Session)
        .filter(models.Session.token == credentials.credentials, models.Session.expires_at > datetime.utcnow())
        .first()
    )
    if session is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid session")
    return session.user


def admin_user(user: models.User = Depends(current_user)) -> models.User:
    if not user.is_admin:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Admin role required")
    return user
