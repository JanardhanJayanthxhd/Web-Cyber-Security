# Lab 22: vulnerable dependencies

## Scenario

The application pins dependency versions with known security advisories.

## How to reproduce

1. Inspect `requirements.txt`.
2. Run the advisory test.

```bash
pytest tests/security/test_22_dependencies.py
```

## STRIDE category

Tampering.

## OWASP 2025 category

Vulnerable and outdated components.

## What fixed means

Dependencies use supported, patched versions and the advisory test exits successfully.

## Hints

<details>
<summary>Hint 1</summary>

The dependency file contains explicit version pins.

</details>

<details>
<summary>Hint 2</summary>

Old framework pins can carry known vulnerabilities.

</details>

<details>
<summary>Hint 3</summary>

Update to maintained versions and rerun the advisory scanner.

</details>
