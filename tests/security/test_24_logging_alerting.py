def test_failed_authentication_is_recorded_for_alerting(client):
    client.post(
        "/auth/login",
        json={"username": "unique-alerting-user", "password": "WrongPassword!"},
    )
    from pathlib import Path

    log_path = Path("data/security.log")
    assert log_path.exists()
    assert "unique-alerting-user" in log_path.read_text()
