def test_backup_rejects_missing_source_instead_of_succeeding(client, auth_headers):
    response = client.post(
        "/profile/backup",
        headers=auth_headers,
        params={"source": ""},
    )
    assert response.status_code == 400
