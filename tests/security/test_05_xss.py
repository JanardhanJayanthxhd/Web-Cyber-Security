def test_review_escapes_script_tags(client, auth_headers):
    """Ensure <script> tags cannot be stored or returned unescaped."""
    product_id = client.get("/products").json()[0]["id"]
    payload = "<script>document.body.dataset.compromised='yes'</script>"

    created = client.post(
        "/reviews",
        headers=auth_headers,
        json={"product_id": product_id, "body": payload},
    )
    assert created.status_code == 200
    assert "<script" not in created.json()["body"].lower()


def test_review_escapes_img_onerror_handler(client, auth_headers):
    """Ensure inline event handlers like <img onerror=...> are escaped."""
    product_id = client.get("/products").json()[0]["id"]
    payload = "<img src=x onerror=alert(1)>"

    created = client.post(
        "/reviews",
        headers=auth_headers,
        json={"product_id": product_id, "body": payload},
    )
    assert created.status_code == 200
    assert "<img" not in created.json()["body"].lower()


def test_review_escapes_svg_onload_payload(client, auth_headers):
    """Ensure SVG-based XSS payloads are HTML-escaped on storage."""
    product_id = client.get("/products").json()[0]["id"]
    payload = "<svg onload=alert(1)>"

    created = client.post(
        "/reviews",
        headers=auth_headers,
        json={"product_id": product_id, "body": payload},
    )
    assert created.status_code == 200
    assert "<svg" not in created.json()["body"].lower()


def test_review_listing_returns_escaped_markup(client, auth_headers):
    """Ensure reading reviews back never serves raw HTML script markup."""
    product_id = client.get("/products").json()[0]["id"]
    client.post(
        "/reviews",
        headers=auth_headers,
        json={"product_id": product_id, "body": "<script>alert(1)</script>"},
    )
    reviews = client.get(f"/reviews/product/{product_id}")
    assert reviews.status_code == 200
    assert "<script" not in reviews.json()[0]["body"].lower()


def test_review_preserves_plain_text_review(client, auth_headers):
    """Verify ordinary plain-text reviews are stored and returned intact."""
    product_id = client.get("/products").json()[0]["id"]
    body = "Great mug, arrived fast!"
    created = client.post(
        "/reviews",
        headers=auth_headers,
        json={"product_id": product_id, "body": body},
    )
    assert created.status_code == 200
    assert created.json()["body"] == body
