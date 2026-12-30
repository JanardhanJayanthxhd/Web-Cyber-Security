def test_failed_authentication_is_recorded_for_alerting(client, caplog):
    caplog.set_level("INFO", logger="security-lab")
    client.post(
        "/auth/login",
        json={"username": "unique-alerting-user", "password": "WrongPassword!"},
    )
    assert "unique-alerting-user" in caplog.text
