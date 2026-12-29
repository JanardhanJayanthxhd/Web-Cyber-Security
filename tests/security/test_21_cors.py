def test_cors_does_not_allow_untrusted_origins(client):
    response = client.options(
        "/products",
        headers={
            "Origin": "http://evil.example",
            "Access-Control-Request-Method": "GET",
        },
    )
    assert "access-control-allow-origin" not in response.headers
