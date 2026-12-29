# Lab 22: vulnerable dependencies

## Scenario

The application pins older framework versions instead of supported patched versions.

## How to reproduce

1. Inspect `requirements.txt`.
2. Observe the old FastAPI and Uvicorn pins.
3. Run the dependency policy test.

```bash
pytest tests/security/test_22_dependencies.py
```

## STRIDE category

Tampering.

## OWASP 2025 category

Vulnerable and outdated components.

## What fixed means

Dependencies use supported, patched versions and remain pinned for reproducible installs.

## Hints

<details>
<summary>Hint 1</summary>

The dependency file contains an explicit version policy.

</details>

<details>
<summary>Hint 2</summary>

Old framework pins can carry known vulnerabilities.

</details>

<details>
<summary>Hint 3</summary>

Choose maintained versions and update the lock-compatible pins together.

</details>
