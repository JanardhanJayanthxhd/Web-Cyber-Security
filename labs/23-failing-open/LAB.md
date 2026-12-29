# Lab 23: failing open on errors

## Scenario

The backup endpoint reports success even when validation or processing fails.

## How to reproduce

1. Send a backup request with an invalid or missing source.
2. Observe a success response.

```bash
pytest tests/security/test_23_fail_open.py
```

## STRIDE category

Tampering.

## OWASP 2025 category

Failing open.

## What fixed means

Errors produce explicit failure responses and never become success-shaped fallback behavior.

## Hints

<details>
<summary>Hint 1</summary>

The endpoint catches broad failures and hides them.

</details>

<details>
<summary>Hint 2</summary>

Success should be returned only after a backup is actually created.

</details>

<details>
<summary>Hint 3</summary>

Reject invalid input explicitly and let unexpected errors become observable failures.

</details>
