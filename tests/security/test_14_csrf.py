def test_profile_settings_rejects_untrusted_origin(client, auth_headers):
    response = client.post(
        "/profile/settings",
        headers={
            **auth_headers,
            "Origin": "http://evil.example",
            "X-CSRF-Token": "csrf-1",
        },
        json={"display_name": "Changed"},
    )
    assert response.status_code == 403
