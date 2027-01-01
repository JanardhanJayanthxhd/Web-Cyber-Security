from pathlib import Path


def test_upload_filename_cannot_escape_upload_directory(client, auth_headers):
    """Ensure a ../ filename cannot write files into data/."""
    outside = Path("data") / "path-traversal-marker.txt"
    outside.unlink(missing_ok=True)
    uploads_dir = Path("data") / "uploads"
    before = set(uploads_dir.iterdir()) if uploads_dir.exists() else set()

    try:
        response = client.post(
            "/profile/picture",
            headers=auth_headers,
            files={"file": ("../path-traversal-marker.txt", b"marker", "image/png")},
        )
        assert response.status_code in {200, 400}
        assert not outside.exists()
    finally:
        outside.unlink(missing_ok=True)
        if uploads_dir.exists():
            for f in set(uploads_dir.iterdir()) - before:
                f.unlink(missing_ok=True)


def test_upload_cannot_traverse_multiple_levels_to_root(client, auth_headers):
    """Ensure deeper ../../ traversal cannot write into the project root."""
    outside = Path("root-traversal-marker.txt")
    outside.unlink(missing_ok=True)
    uploads_dir = Path("data") / "uploads"
    before = set(uploads_dir.iterdir()) if uploads_dir.exists() else set()

    try:
        response = client.post(
            "/profile/picture",
            headers=auth_headers,
            files={"file": ("../../root-traversal-marker.txt", b"marker", "image/png")},
        )
        assert response.status_code in {200, 400}
        assert not outside.exists()
    finally:
        outside.unlink(missing_ok=True)
        if uploads_dir.exists():
            for f in set(uploads_dir.iterdir()) - before:
                f.unlink(missing_ok=True)


def test_upload_cannot_use_absolute_destination_path(client, auth_headers, tmp_path):
    """Ensure an absolute filename cannot write outside data/uploads."""
    target = tmp_path / "absolute-escape.txt"
    uploads_dir = Path("data") / "uploads"
    before = set(uploads_dir.iterdir()) if uploads_dir.exists() else set()

    try:
        response = client.post(
            "/profile/picture",
            headers=auth_headers,
            files={"file": (str(target), b"marker", "image/png")},
        )
        assert response.status_code in {200, 400}
        assert not target.exists()
    finally:
        target.unlink(missing_ok=True)
        if uploads_dir.exists():
            for f in set(uploads_dir.iterdir()) - before:
                f.unlink(missing_ok=True)


def test_upload_cannot_escape_with_backslash_traversal(client, auth_headers):
    """Ensure Windows-style backslash traversal cannot leave data/uploads."""
    outside = Path("data") / "backslash-traversal-marker.txt"
    outside.unlink(missing_ok=True)
    uploads_dir = Path("data") / "uploads"
    before = set(uploads_dir.iterdir()) if uploads_dir.exists() else set()

    try:
        response = client.post(
            "/profile/picture",
            headers=auth_headers,
            files={"file": ("..\\backslash-traversal-marker.txt", b"marker", "image/png")},
        )
        assert response.status_code in {200, 400}
        assert not outside.exists()
    finally:
        outside.unlink(missing_ok=True)
        if uploads_dir.exists():
            for f in set(uploads_dir.iterdir()) - before:
                f.unlink(missing_ok=True)


def test_upload_saves_valid_image_inside_upload_directory(client, auth_headers):
    """Verify valid image uploads still succeed and stay inside data/uploads."""
    uploads_dir = Path("data") / "uploads"
    before = set(uploads_dir.iterdir()) if uploads_dir.exists() else set()

    try:
        response = client.post(
            "/profile/picture",
            headers=auth_headers,
            files={"file": ("avatar.png", b"png-bytes", "image/png")},
        )
        assert response.status_code == 200
        saved_name = response.json()["filename"]
        saved_path = (uploads_dir / saved_name).resolve()
        assert uploads_dir.resolve() in saved_path.parents
        assert saved_path.exists()
    finally:
        if uploads_dir.exists():
            for f in set(uploads_dir.iterdir()) - before:
                f.unlink(missing_ok=True)
