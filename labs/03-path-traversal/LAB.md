# Lab 03: path traversal

## Scenario

The profile picture upload endpoint trusts the supplied upload filename.

## How to reproduce

1. Register and log in.
2. Upload a harmless PNG with a filename containing parent-directory components.
3. Check whether the file appears outside the upload directory.

```bash
pytest tests/security/test_03_path_traversal.py
```

## STRIDE category

Tampering.

## OWASP 2025 category

Path traversal.

## What fixed means

Uploads remain inside the configured upload directory even when caller-controlled names contain path components.

## Hints

<details>
<summary>Hint 1</summary>

The original filename is used as a filesystem path.

</details>

<details>
<summary>Hint 2</summary>

Parent-directory components change the resolved destination.

</details>

<details>
<summary>Hint 3</summary>

Use server-controlled names and verify the resolved destination stays under the upload root.

</details>
