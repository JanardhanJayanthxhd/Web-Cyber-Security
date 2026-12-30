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
