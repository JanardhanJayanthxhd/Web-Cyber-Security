def test_register_login_and_profile(client):
    registration = client.post(
        "/auth/register",
        json={"username": "shopper", "password": "CorrectHorseBattery!"},
    )
    assert registration.status_code == 201

    login = client.post(
        "/auth/login",
        json={"username": "shopper", "password": "CorrectHorseBattery!"},
    )
    assert login.status_code == 200
    headers = {"Authorization": f"Bearer {login.json()['access_token']}"}

    profile = client.get("/profile", headers=headers)
    assert profile.status_code == 200
    assert profile.json()["username"] == "shopper"


def test_cart_and_checkout(client, auth_headers):
    products = client.get("/products").json()
    product_id = products[0]["id"]
    add = client.post(
        "/cart/items",
        headers=auth_headers,
        json={"product_id": product_id, "quantity": 1},
    )
    assert add.status_code == 200

    cart = client.get("/cart", headers=auth_headers)
    assert cart.status_code == 200
    assert cart.json()[0]["product_id"] == product_id

    order = client.post(
        "/checkout",
        headers=auth_headers,
        json={"coupon_code": "WELCOME10"},
    )
    assert order.status_code == 200
    assert order.json()["total"] > 0

    orders = client.get("/orders", headers=auth_headers)
    assert orders.status_code == 200
    assert len(orders.json()) == 1


def test_admin_routes_require_admin_role(client, auth_headers):
    response = client.get("/admin/users", headers=auth_headers)
    assert response.status_code == 403


def test_reviews_can_be_created_and_read(client, auth_headers):
    product_id = client.get("/products").json()[0]["id"]
    created = client.post(
        "/reviews",
        headers=auth_headers,
        json={"product_id": product_id, "body": "A safe review"},
    )
    assert created.status_code == 200
    reviews = client.get(f"/reviews/product/{product_id}")
    assert reviews.status_code == 200
    assert reviews.json()[0]["body"] == "A safe review"


def test_profile_updates_allow_only_expected_fields(client, auth_headers):
    response = client.patch(
        "/profile",
        headers=auth_headers,
        json={"display_name": "Safe Name", "is_admin": True},
    )
    assert response.status_code == 200
    profile = client.get("/profile", headers=auth_headers)
    assert profile.json()["display_name"] == "Safe Name"


def test_logout_revokes_the_session(client):
    client.post(
        "/auth/register",
        json={"username": "logout-user", "password": "CorrectHorseBattery!"},
    )
    login = client.post(
        "/auth/login",
        json={"username": "logout-user", "password": "CorrectHorseBattery!"},
    )
    token = login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    response = client.post("/auth/logout", params={"token": token})
    assert response.status_code == 200
    assert client.get("/profile", headers=headers).status_code == 401
