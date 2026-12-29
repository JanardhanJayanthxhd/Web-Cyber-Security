def test_oauth_callback_requires_matching_state(client):
    start = client.post("/oauth/start")
    state = start.json()["state"]
    authorize = client.get("/oauth/fake/authorize", params={"state": state})
    code = authorize.json()["code"]

    response = client.post(
        "/oauth/callback",
        params={"code": code, "state": "attacker-controlled"},
    )
    assert response.status_code == 400
