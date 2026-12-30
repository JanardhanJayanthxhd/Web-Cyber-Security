from pathlib import Path
import os

os.environ.setdefault("SECURITY_LAB_JWT_SECRET", "test-only-jwt-secret")

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from main import app
from src import models
from src.database import Base
from src.database import get_db as production_get_db


@pytest.fixture()
def client(tmp_path):
    database_path = tmp_path / "test.db"
    engine = create_engine(
        f"sqlite:///{database_path}",
        connect_args={"check_same_thread": False},
    )
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base.metadata.create_all(bind=engine)

    seed = TestingSessionLocal()
    seed.add_all(
        [
            models.Product(name="Blue Mug", description="A fake blue mug", price=12.5, stock=20),
            models.Product(name="USB Cable", description="A fake USB cable", price=8.0, stock=30),
            models.Coupon(code="WELCOME10", percent_off=10, active=True),
        ]
    )
    seed.commit()
    seed.close()

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[production_get_db] = override_get_db
    app.state.test_session_factory = TestingSessionLocal
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
    app.state.test_session_factory = None
    Base.metadata.drop_all(bind=engine)


@pytest.fixture()
def auth_headers(client):
    username = f"user-{Path(__file__).stem}"
    client.post(
        "/auth/register",
        json={"username": username, "password": "CorrectHorseBattery!"},
    )
    response = client.post(
        "/auth/login",
        json={"username": username, "password": "CorrectHorseBattery!"},
    )
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
