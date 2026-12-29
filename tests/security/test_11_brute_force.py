def test_login_rejects_repeated_invalid_attempts(client):
    client.post(
        "/auth/register",
        json={"username": "limited-user", "password": "CorrectHorseBattery!"},
    )

    response = None
    for _ in range(6):
        response = client.post(
            "/auth/login",
            json={"username": "limited-user", "password": "WrongPassword!"},
        )
    assert response.status_code == 429
