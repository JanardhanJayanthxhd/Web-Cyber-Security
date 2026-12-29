from pathlib import Path


def test_backup_source_cannot_execute_commands(client, auth_headers):
    marker = Path("data") / "command-injection-marker"
    marker.unlink(missing_ok=True)
    payload = f"tests/functional; touch {marker.as_posix()}"

    try:
        response = client.post(
            "/profile/backup",
            headers=auth_headers,
            params={"source": payload},
        )
        assert response.status_code in {400, 422}
        assert not marker.exists()
    finally:
        marker.unlink(missing_ok=True)
