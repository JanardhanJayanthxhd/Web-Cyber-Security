def test_logout_revokes_the_session(client):
    client.post(
        "/auth/register",
        json={"username": "session-user", "password": "CorrectHorseBattery!"},
    )
    login = client.post(
        "/auth/login",
        json={"username": "session-user", "password": "CorrectHorseBattery!"},
    )
    token = login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    response = client.post("/auth/logout", params={"token": token})
    assert response.status_code == 200
    assert client.get("/profile", headers=headers).status_code == 401
