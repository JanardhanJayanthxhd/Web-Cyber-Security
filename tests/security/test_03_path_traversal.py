from pathlib import Path


def test_upload_filename_cannot_escape_upload_directory(client, auth_headers):
    outside = Path("data") / "path-traversal-marker.txt"
    outside.unlink(missing_ok=True)
    filename = "../path-traversal-marker.txt"

    try:
        response = client.post(
            "/profile/picture",
            headers=auth_headers,
            files={"file": (filename, b"marker", "image/png")},
        )
        assert response.status_code in {200, 400}
        assert not outside.exists()
    finally:
        outside.unlink(missing_ok=True)
