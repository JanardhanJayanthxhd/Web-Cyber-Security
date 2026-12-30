# Lab 24: logging and alerting

## Scenario

Failed authentication attempts are not recorded for security monitoring.

## How to reproduce

1. Submit an invalid login.
2. Inspect the security log.
3. Observe that no alerting record was written.

```bash
pytest tests/security/test_24_logging_alerting.py
```

## STRIDE category

Repudiation.

## OWASP 2025 category

Security logging and monitoring failures.

## What fixed means

Authentication failures are written to a security log with enough information for alerting.

## Hints

<details>
<summary>Hint 1</summary>

Failed authentication has security monitoring value.

</details>

<details>
<summary>Hint 2</summary>

Security events should not expose passwords or tokens.

</details>

<details>
<summary>Hint 3</summary>

Record a stable event message and the failed username.

</details>
