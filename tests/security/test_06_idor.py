def test_order_lookup_is_limited_to_the_authenticated_owner(client):
    client.post(
        "/auth/register",
        json={"username": "owner", "password": "CorrectHorseBattery!"},
    )
    owner_login = client.post(
        "/auth/login",
        json={"username": "owner", "password": "CorrectHorseBattery!"},
    )
    owner_headers = {"Authorization": f"Bearer {owner_login.json()['access_token']}"}

    product_id = client.get("/products").json()[0]["id"]
    client.post(
        "/cart/items",
        headers=owner_headers,
        json={"product_id": product_id, "quantity": 1},
    )
    order = client.post("/checkout", headers=owner_headers, json={})
    order_id = order.json()["order_id"]

    client.post(
        "/auth/register",
        json={"username": "attacker", "password": "CorrectHorseBattery!"},
    )
    attacker_login = client.post(
        "/auth/login",
        json={"username": "attacker", "password": "CorrectHorseBattery!"},
    )
    attacker_headers = {
        "Authorization": f"Bearer {attacker_login.json()['access_token']}"
    }

    response = client.get(f"/orders/{order_id}", headers=attacker_headers)
    assert response.status_code == 404
