# Lab 04: file upload

## Scenario

The profile picture endpoint accepts arbitrary upload types and unbounded file sizes.

## How to reproduce

1. Register and log in.
2. Upload a text/HTML file as a profile picture.
3. Upload a file larger than the intended limit.

```bash
pytest tests/security/test_04_file_upload.py
```

## Testing examples

First, log in and save a bearer token:

```bash
TOKEN=$(curl -s -X POST http://127.0.0.1:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"alice","password":"Shopper!Pass123"}' \
  | python -c "import sys, json; print(json.load(sys.stdin)['access_token'])")
```

> **Note:** On Windows PowerShell, use `curl.exe` instead of `curl`.

### Example 1: Upload a disallowed HTML file (`text/html`)

```bash
printf "<script>alert(1)</script>" > avatar.html
curl -i -X POST \
  -H "Authorization: Bearer $TOKEN" \
  -F "file=@avatar.html;type=text/html" \
  http://127.0.0.1:8000/profile/picture
```

- **With vulnerability (`lab/04-file-upload`):** Returns `200 OK` with `{"filename":"<user_id>-<uuid>.jpg"}` and saves the HTML payload inside `data/uploads/`.
- **Without vulnerability (`main`):** Returns `400 Bad Request` (`{"detail":"Only PNG and JPEG uploads are allowed"}`) and writes nothing to disk.

### Example 2: Upload an oversized image (`1,000,000` bytes)

```bash
python -c "open('big.png', 'wb').write(b'x' * 1_000_000)"
curl -i -X POST \
  -H "Authorization: Bearer $TOKEN" \
  -F "file=@big.png;type=image/png" \
  http://127.0.0.1:8000/profile/picture
```

- **With vulnerability (`lab/04-file-upload`):** Returns `200 OK` and writes the entire 1 MB file to `data/uploads/` without checking size.
- **Without vulnerability (`main`):** Returns `400 Bad Request` (`{"detail":"Upload is too large"}`).

### Automated check

```bash
pytest tests/security/test_04_file_upload.py
```

- **With vulnerability:** Fails (accepts `text/html` and oversized files).
- **Without vulnerability:** Passes.

Clean up temporary files afterwards (`rm -f avatar.html big.png`).

## STRIDE category

Tampering.

## OWASP 2025 category

Unrestricted resource consumption.

## What fixed means

The endpoint accepts only approved image types and rejects uploads that exceed the configured size limit.

## Hints

<details>
<summary>Hint 1</summary>

The endpoint trusts only caller-provided upload metadata.

</details>

<details>
<summary>Hint 2</summary>

Media type and payload length are distinct checks.

</details>

<details>
<summary>Hint 3</summary>

Validate both before writing the file.

</details>
