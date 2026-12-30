def test_profile_settings_rejects_untrusted_origin(client):
    client.post(
        "/auth/register",
        json={"username": "csrf-user", "password": "CorrectHorseBattery!"},
    )
    client.post(
        "/auth/cookie/login",
        json={"username": "csrf-user", "password": "CorrectHorseBattery!"},
    )
    csrf = client.get("/auth/csrf")
    csrf_token = csrf.json()["csrf_token"]
    response = client.post(
        "/profile/settings",
        headers={
            "Origin": "http://evil.example",
            "X-CSRF-Token": csrf_token,
        },
        json={"display_name": "Changed"},
    )
    assert response.status_code == 403
