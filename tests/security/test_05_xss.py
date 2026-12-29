def test_review_content_cannot_include_active_script_markup(client, auth_headers):
    product_id = client.get("/products").json()[0]["id"]
    payload = "<script>document.body.dataset.compromised='yes'</script>"

    created = client.post(
        "/reviews",
        headers=auth_headers,
        json={"product_id": product_id, "body": payload},
    )
    assert created.status_code == 200
    assert "<script" not in created.json()["body"].lower()

    reviews = client.get(f"/reviews/product/{product_id}")
    assert "<script" not in reviews.json()[0]["body"].lower()
