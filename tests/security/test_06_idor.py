def _create_user_and_headers(client, username):
    client.post(
        "/auth/register",
        json={"username": username, "password": "CorrectHorseBattery!"},
    )
    login = client.post(
        "/auth/login",
        json={"username": username, "password": "CorrectHorseBattery!"},
    )
    return {"Authorization": f"Bearer {login.json()['access_token']}"}


def _place_order(client, headers):
    product_id = client.get("/products").json()[0]["id"]
    client.post(
        "/cart/items",
        headers=headers,
        json={"product_id": product_id, "quantity": 1},
    )
    return client.post("/checkout", headers=headers, json={}).json()["order_id"]


def test_other_user_cannot_read_owners_order_by_id(client):
    """Ensure a different authenticated user receives 404 for another user's order."""
    owner_headers = _create_user_and_headers(client, "idor-owner-1")
    attacker_headers = _create_user_and_headers(client, "idor-attacker-1")
    order_id = _place_order(client, owner_headers)

    response = client.get(f"/orders/{order_id}", headers=attacker_headers)
    print(response.status_code)
    assert response.status_code == 404


def test_unauthenticated_user_cannot_read_order(client):
    """Ensure order lookup requires authentication."""
    owner_headers = _create_user_and_headers(client, "idor-owner-2")
    order_id = _place_order(client, owner_headers)

    response = client.get(f"/orders/{order_id}")
    assert response.status_code == 401


def test_order_list_only_returns_own_orders(client):
    """Ensure listing orders never leaks orders belonging to other users."""
    owner_headers = _create_user_and_headers(client, "idor-owner-3")
    other_headers = _create_user_and_headers(client, "idor-other-3")
    _place_order(client, owner_headers)

    response = client.get("/orders", headers=other_headers)
    assert response.status_code == 200
    assert response.json() == []


def test_owner_can_read_own_order(client):
    """Verify the authenticated owner can still fetch their own order."""
    owner_headers = _create_user_and_headers(client, "idor-owner-4")
    order_id = _place_order(client, owner_headers)

    response = client.get(f"/orders/{order_id}", headers=owner_headers)
    assert response.status_code == 200
    assert response.json()["id"] == order_id
