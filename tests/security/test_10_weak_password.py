from src import models


def test_password_hash_uses_salted_adaptive_hashing(client):
    client.post(
        "/auth/register",
        json={"username": "hash-user", "password": "CorrectHorseBattery!"},
    )
    db = client.app.state.test_session_factory()
    try:
        user = db.query(models.User).filter(models.User.username == "hash-user").first()
        assert user.password_hash.startswith("pbkdf2_sha256$")
        assert "$" in user.password_hash
    finally:
        db.close()
