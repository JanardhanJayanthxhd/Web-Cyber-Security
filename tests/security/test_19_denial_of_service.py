def test_bulk_product_endpoint_rejects_excessive_limits(client):
    response = client.get("/products/bulk", params={"limit": 1000})
    assert response.status_code == 400
