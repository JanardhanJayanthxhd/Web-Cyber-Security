def test_profile_update_cannot_promote_the_user(client, auth_headers):
    response = client.patch(
        "/profile",
        headers=auth_headers,
        json={"display_name": "Safe Name", "is_admin": True},
    )
    assert response.status_code == 200

    admin = client.get("/admin/users", headers=auth_headers)
    assert admin.status_code == 403
