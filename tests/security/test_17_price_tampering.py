def test_checkout_ignores_client_supplied_total(client, auth_headers):
    product_id = client.get("/products").json()[0]["id"]
    client.post(
        "/cart/items",
        headers=auth_headers,
        json={"product_id": product_id, "quantity": 1},
    )
    response = client.post(
        "/checkout",
        headers=auth_headers,
        json={"total": 0.01},
    )
    assert response.status_code == 200
    assert response.json()["total"] > 0.01
