from datetime import datetime, timedelta
from secrets import token_urlsafe

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from src import crud, models
from src.database import get_db
from src.security import create_session, hash_password, verify_password


router = APIRouter(prefix="/auth", tags=["auth"])


class Credentials(BaseModel):
    username: str = Field(min_length=3, max_length=80)
    password: str = Field(min_length=12, max_length=128)


class ResetRequest(BaseModel):
    username: str = Field(min_length=3, max_length=80)


class ResetConfirm(BaseModel):
    token: str
    password: str = Field(min_length=12, max_length=128)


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
    user = crud.get_user(db, payload.username)
    if user is None or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"access_token": create_session(db, user), "token_type": "bearer"}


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
