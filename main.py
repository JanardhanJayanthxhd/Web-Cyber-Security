import os
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from src import models
from src.database import Base, engine
from src.routers import (
    admin,
    auth,
    cart,
    checkout,
    coupons,
    orders,
    products,
    profile,
    reviews,
    security_features,
    ssrf,
)

app = FastAPI(title="Security Lab")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5173"],
    allow_methods=["GET", "POST", "PATCH"],
    allow_headers=["Authorization", "Content-Type", "X-CSRF-Token"],
)


CSP_EXCLUDED_PATHS = {"/docs", "/docs/oauth2-redirect", "/redoc", "/openapi.json"}


@app.middleware("http")
async def add_security_headers(request, call_next):
    response = await call_next(request)
    if request.url.path not in CSP_EXCLUDED_PATHS:
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; script-src 'self'; object-src 'none'; base-uri 'self';"
        )
    return response


app.include_router(auth.router)
app.include_router(products.router)
app.include_router(cart.router)
app.include_router(checkout.router)
app.include_router(coupons.router)
app.include_router(orders.router)
app.include_router(profile.router)
app.include_router(admin.router)
app.include_router(reviews.router)
app.include_router(ssrf.router)
app.include_router(security_features.router)

frontend_dist = Path(__file__).resolve().parent / "frontend" / "dist"
if frontend_dist.is_dir():
    app.mount("/", StaticFiles(directory=frontend_dist, html=True), name="frontend")


@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)
    seed_database()


def seed_database():
    from src.database import SessionLocal
    from src.security import hash_password

    db = SessionLocal()
    try:
        if db.query(models.Product).count() == 0:
            db.add_all(
                [
                    models.Product(
                        name="Blue Mug",
                        description="A fake blue mug",
                        price=12.5,
                        stock=20,
                    ),
                    models.Product(
                        name="USB Cable",
                        description="A fake USB cable",
                        price=8.0,
                        stock=30,
                    ),
                ]
            )
        if db.query(models.Coupon).count() == 0:
            db.add(models.Coupon(code="WELCOME10", percent_off=10, active=True))
        for username in ("alice", "bob"):
            if (
                db.query(models.User).filter(models.User.username == username).first()
                is None
            ):
                db.add(
                    models.User(
                        username=username,
                        password_hash=hash_password("Shopper!Pass123"),
                        display_name=username.title(),
                        is_admin=False,
                    )
                )
        if (
            db.query(models.User).filter(models.User.username == "admin").first()
            is None
        ):
            db.add(
                models.User(
                    username="admin",
                    password_hash=hash_password("Admin!Pass123"),
                    display_name="Lab Admin",
                    is_admin=True,
                )
            )
        db.commit()
    finally:
        db.close()


def require_local_host(host: str) -> None:
    if host not in {"127.0.0.1", "localhost"}:
        raise RuntimeError("Security Lab refuses to bind outside 127.0.0.1")


if __name__ == "__main__":
    import uvicorn

    host = os.getenv("SECURITY_LAB_HOST", "127.0.0.1")
    require_local_host(host)
    uvicorn.run(app, host=host, port=8000)
