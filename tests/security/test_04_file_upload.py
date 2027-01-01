from pathlib import Path


def test_upload_rejects_html_content_type(client, auth_headers):
    """Ensure HTML files are blocked from profile picture uploads."""
    response = client.post(
        "/profile/picture",
        headers=auth_headers,
        files={"file": ("avatar.html", b"<script>alert(1)</script>", "text/html")},
    )
    assert response.status_code == 400


def test_upload_rejects_python_script_content_type(client, auth_headers):
    """Ensure executable or script MIME types are rejected."""
    response = client.post(
        "/profile/picture",
        headers=auth_headers,
        files={"file": ("shell.py", b"print('pwned')", "text/x-python")},
    )
    assert response.status_code == 400


def test_upload_rejects_oversized_png_file(client, auth_headers):
    """Ensure PNG uploads at or over 1 MB are rejected."""
    uploads_dir = Path("data") / "uploads"
    before = set(uploads_dir.iterdir()) if uploads_dir.exists() else set()
    try:
        response = client.post(
            "/profile/picture",
            headers=auth_headers,
            files={"file": ("avatar.png", b"x" * 1_000_000, "image/png")},
        )
        assert response.status_code == 400
    finally:
        if uploads_dir.exists():
            for f in set(uploads_dir.iterdir()) - before:
                f.unlink(missing_ok=True)


def test_upload_rejects_oversized_jpeg_file(client, auth_headers):
    """Ensure JPEG uploads larger than 1 MB are rejected."""
    uploads_dir = Path("data") / "uploads"
    before = set(uploads_dir.iterdir()) if uploads_dir.exists() else set()
    try:
        response = client.post(
            "/profile/picture",
            headers=auth_headers,
            files={"file": ("photo.jpg", b"y" * 1_500_000, "image/jpeg")},
        )
        assert response.status_code == 400
    finally:
        if uploads_dir.exists():
            for f in set(uploads_dir.iterdir()) - before:
                f.unlink(missing_ok=True)


def test_upload_accepts_valid_small_png(client, auth_headers):
    """Verify a small PNG upload is accepted and stored safely."""
    uploads_dir = Path("data") / "uploads"
    before = set(uploads_dir.iterdir()) if uploads_dir.exists() else set()
    try:
        response = client.post(
            "/profile/picture",
            headers=auth_headers,
            files={"file": ("avatar.png", b"\x89PNG\r\n\x1a\nsmall-png-data", "image/png")},
        )
        assert response.status_code == 200
        assert "filename" in response.json()
    finally:
        if uploads_dir.exists():
            for f in set(uploads_dir.iterdir()) - before:
                f.unlink(missing_ok=True)
