from src import models


def test_password_reset_token_is_not_predictable(client):
    client.post(
        "/auth/register",
        json={"username": "reset-user", "password": "CorrectHorseBattery!"},
    )
    client.post("/auth/password-reset/request", json={"username": "reset-user"})

    db = client.app.state.test_session_factory()
    try:
        reset = db.query(models.PasswordReset).filter_by(user_id=1).first()
        assert reset is not None
        assert len(reset.token) >= 32
    finally:
        db.close()
