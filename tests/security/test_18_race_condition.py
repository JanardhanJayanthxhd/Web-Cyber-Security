from concurrent.futures import ThreadPoolExecutor


def test_concurrent_checkout_cannot_exceed_stock(client, auth_headers):
    product_id = client.get("/products").json()[0]["id"]
    client.post(
        "/cart/items",
        headers=auth_headers,
        json={"product_id": product_id, "quantity": 1},
    )

    def checkout_once():
        return client.post("/checkout", headers=auth_headers, json={}).status_code

    with ThreadPoolExecutor(max_workers=2) as executor:
        statuses = list(executor.map(lambda _: checkout_once(), range(2)))
    assert sorted(statuses).count(200) == 1
