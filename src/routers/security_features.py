import secrets
from datetime import datetime, timedelta
from secrets import token_urlsafe

from fastapi import APIRouter, Depends, Header, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from src import models
from src.database import get_db
from src.security import create_session, current_cookie_user

router = APIRouter(tags=["security features"])
oauth_states = {}
oauth_codes = {}
csrf_tokens = {}


class ProfileSettings(BaseModel):
    display_name: str


@router.get("/auth/csrf")
def csrf_token(user: models.User = Depends(current_cookie_user)):
    token = secrets.token_urlsafe(32)
    csrf_tokens[user.id] = token
    return {"csrf_token": token}


@router.post("/profile/settings")
def update_settings(
    payload: ProfileSettings,
    origin: str | None = Header(default=None),
    x_csrf_token: str | None = Header(default=None),
    user: models.User = Depends(current_cookie_user),
    db: Session = Depends(get_db),
):
    if origin not in {None, "http://127.0.0.1:5173"}:
        raise HTTPException(status_code=403, detail="Untrusted origin")
    if x_csrf_token != csrf_tokens.get(user.id):
        raise HTTPException(status_code=403, detail="Invalid CSRF token")
    user.display_name = payload.display_name
    db.commit()
    return {"status": "updated"}


@router.post("/oauth/start")
def oauth_start():
    state = token_urlsafe(24)
    oauth_states[state] = datetime.utcnow() + timedelta(minutes=5)
    return {
        "state": state,
        "authorization_url": "http://127.0.0.1:8000/oauth/fake/authorize",
    }


@router.get("/oauth/fake/authorize")
def oauth_authorize(state: str):
    code = token_urlsafe(16)
    oauth_codes[code] = state
    return {"code": code}


@router.post("/oauth/callback")
def oauth_callback(code: str, state: str, db: Session = Depends(get_db)):
    expires = oauth_states.get(state)
    if expires is None or expires < datetime.utcnow() or oauth_codes.get(code) != state:
        raise HTTPException(status_code=400, detail="Invalid OAuth state")
    oauth_states.pop(state, None)
    oauth_codes.pop(code, None)
    identity = oauth_fake_token(code)["identity"]
    user = db.query(models.User).filter(models.User.username == identity).first()
    if user is None:
        user = models.User(
            username=identity,
            password_hash="oauth-only",
            display_name=identity,
        )
        db.add(user)
        db.commit()
        db.refresh(user)
    return {"access_token": create_session(db, user)}


@router.get("/oauth/fake/token")
def oauth_fake_token(code: str):
    return {"identity": f"oauth-{code[:8]}"}
