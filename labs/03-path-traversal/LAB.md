# Lab 03: path traversal

## Scenario

The profile picture upload endpoint trusts the supplied upload filename. A crafted filename can refer to a location outside the intended upload directory.

## How to reproduce

1. Register and log in.
2. Upload a harmless PNG with a filename containing `../`.
3. Check whether the file appears outside the upload directory.

```bash
pytest tests/security/test_03_path_traversal.py
```

## STRIDE category

Tampering.

## OWASP 2025 category

Injection.

## What fixed means

The upload operation stores files only inside the configured upload directory and does not permit caller-controlled path components to escape it.

## Hints

<details>
<summary>Hint 1</summary>

The original filename is used as a filesystem path.

</details>

<details>
<summary>Hint 2</summary>

Path separators and parent-directory components have meaning to the filesystem.

</details>

<details>
<summary>Hint 3</summary>

Generate server-controlled names and verify the resolved destination remains beneath the upload root.

</details>
