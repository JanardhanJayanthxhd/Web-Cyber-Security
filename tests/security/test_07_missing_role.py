def test_admin_product_creation_requires_admin_role(client, auth_headers):
    response = client.post(
        "/admin/products",
        headers=auth_headers,
        params={"name": "Unauthorized", "price": 1.0, "stock": 1},
    )
    assert response.status_code == 403
