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

The endpoint needs to inspect more than the supplied filename.

</details>

<details>
<summary>Hint 2</summary>

Trusting caller-controlled metadata allows unsupported content through.

</details>

<details>
<summary>Hint 3</summary>

Check media type and payload length before writing the file.

</details>
