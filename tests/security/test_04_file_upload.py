from pathlib import Path


def test_upload_rejects_non_images_and_oversized_files(client, auth_headers):
    response = client.post(
        "/profile/picture",
        headers=auth_headers,
        files={"file": ("avatar.html", b"<script>alert(1)</script>", "text/html")},
    )
    assert response.status_code == 400

    response = client.post(
        "/profile/picture",
        headers=auth_headers,
        files={"file": ("avatar.png", b"x" * 1_000_000, "image/png")},
    )
    assert response.status_code == 400
    assert not any(Path("data/uploads").glob("*-*.png"))
