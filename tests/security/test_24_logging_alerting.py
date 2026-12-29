from pathlib import Path


def test_failed_authentication_is_recorded_for_alerting(client):
    log_path = Path("data/security.log")
    client.post(
        "/auth/login",
        json={"username": "alerting-user", "password": "WrongPassword!"},
    )
    assert log_path.exists()
    assert "Authentication failed" in log_path.read_text()
