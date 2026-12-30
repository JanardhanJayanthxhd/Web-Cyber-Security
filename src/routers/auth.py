import base64
import hashlib
import hmac
import json
import logging
import os
from datetime import datetime, timedelta
from pathlib import Path
from secrets import token_urlsafe

from fastapi import APIRouter, Depends, HTTPException, Response, status
from fastapi.security import HTTPAuthorizationCredentials
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from src import crud, models
from src.database import get_db
from src.security import bearer, create_session, current_user, hash_password, verify_password

router = APIRouter(prefix="/auth", tags=["auth"])
failed_logins = {}
JWT_SECRET = os.getenv("SECURITY_LAB_JWT_SECRET")
security_log = logging.getLogger("security-lab")
Path("data").mkdir(parents=True, exist_ok=True)
security_log.addHandler(logging.FileHandler("data/security.log"))
security_log.setLevel(logging.INFO)


class Credentials(BaseModel):
    username: str = Field(min_length=3, max_length=80)
    password: str = Field(min_length=12, max_length=128)


class ResetRequest(BaseModel):
    username: str = Field(min_length=3, max_length=80)


class ResetConfirm(BaseModel):
    token: str
    password: str = Field(min_length=12, max_length=128)


def jwt_encode(payload):
    header = (
        base64.urlsafe_b64encode(json.dumps({"alg": "HS256", "typ": "JWT"}).encode())
        .rstrip(b"=")
        .decode()
    )
    body = base64.urlsafe_b64encode(json.dumps(payload).encode()).rstrip(b"=").decode()
    signature = hmac.new(
        JWT_SECRET.encode(), f"{header}.{body}".encode(), hashlib.sha256
    ).digest()
    return (
        f"{header}.{body}.{base64.urlsafe_b64encode(signature).rstrip(b'=').decode()}"
    )


def jwt_decode(token):
    if not JWT_SECRET:
        raise RuntimeError("SECURITY_LAB_JWT_SECRET is required")
    try:
        header_part, body_part, signature_part = token.split(".")
        header = json.loads(base64.urlsafe_b64decode(header_part + "=="))
        if header.get("alg") != "HS256":
            raise ValueError
        signature = base64.urlsafe_b64decode(signature_part + "==")
        expected = hmac.new(
            JWT_SECRET.encode(), f"{header_part}.{body_part}".encode(), hashlib.sha256
        ).digest()
        if not hmac.compare_digest(signature, expected):
            raise ValueError
        return json.loads(base64.urlsafe_b64decode(body_part + "=="))
    except (ValueError, json.JSONDecodeError):
        raise HTTPException(status_code=401, detail="Invalid token")


@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(payload: Credentials, db: Session = Depends(get_db)):
    if crud.get_user(db, payload.username):
        raise HTTPException(status_code=409, detail="Username already exists")
    user = models.User(
        username=payload.username,
        password_hash=hash_password(payload.password),
        display_name=payload.username,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"id": user.id, "username": user.username}


@router.post("/login")
def login(payload: Credentials, db: Session = Depends(get_db)):
    attempts = failed_logins.get(payload.username, 0)
    if attempts >= 5:
        raise HTTPException(status_code=429, detail="Too many attempts")
    user = crud.get_user(db, payload.username)
    if user is None or not verify_password(payload.password, user.password_hash):
        security_log.info("Authentication failed for %s", payload.username)
        failed_logins[payload.username] = attempts + 1
        raise HTTPException(status_code=401, detail="Invalid credentials")
    failed_logins.pop(payload.username, None)
    token = create_session(db, user)
    return {"access_token": token, "token_type": "bearer"}


@router.post("/cookie/login")
def cookie_login(payload: Credentials, response: Response, db: Session = Depends(get_db)):
    user = crud.get_user(db, payload.username)
    if user is None or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_session(db, user)
    response.set_cookie(
        "session",
        token,
        httponly=True,
        secure=False,
        samesite="lax",
        max_age=28800,
    )
    return {"status": "logged in"}


@router.post("/logout")
def logout(
    user: models.User = Depends(current_user),
    db: Session = Depends(get_db),
):
    db.query(models.Session).filter(models.Session.user_id == user.id).delete()
    db.commit()
    return {"status": "logged out"}


@router.post("/jwt/login")
def jwt_login(payload: Credentials, db: Session = Depends(get_db)):
    user = crud.get_user(db, payload.username)
    if user is None or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {
        "access_token": jwt_encode(
            {"sub": str(user.id), "exp": int(datetime.utcnow().timestamp()) + 3600}
        )
    }


@router.get("/jwt/me")
def jwt_me(credentials: HTTPAuthorizationCredentials = Depends(bearer)):
    token = credentials.credentials
    payload = jwt_decode(token)
    if payload.get("exp", 0) < int(datetime.utcnow().timestamp()):
        raise HTTPException(status_code=401, detail="Expired token")
    return {"user_id": int(payload["sub"])}


@router.post("/password-reset/request")
def request_password_reset(payload: ResetRequest, db: Session = Depends(get_db)):
    user = crud.get_user(db, payload.username)
    if user is not None:
        db.query(models.PasswordReset).filter(
            models.PasswordReset.user_id == user.id,
            models.PasswordReset.used == False,
        ).update({"used": True})
        reset = models.PasswordReset(
            token=token_urlsafe(32),
            user_id=user.id,
            expires_at=datetime.utcnow() + timedelta(minutes=15),
        )
        db.add(reset)
        db.commit()
    return {"status": "If the account exists, reset instructions were sent"}


@router.post("/password-reset/confirm")
def confirm_password_reset(payload: ResetConfirm, db: Session = Depends(get_db)):
    reset = (
        db.query(models.PasswordReset)
        .filter(
            models.PasswordReset.token == payload.token,
            models.PasswordReset.used == False,
            models.PasswordReset.expires_at > datetime.utcnow(),
        )
        .first()
    )
    if reset is None:
        raise HTTPException(status_code=400, detail="Invalid or expired reset token")
    user = db.query(models.User).filter(models.User.id == reset.user_id).first()
    user.password_hash = hash_password(payload.password)
    reset.used = True
    db.query(models.Session).filter(models.Session.user_id == user.id).delete()
    db.commit()
    return {"status": "Password updated"}
