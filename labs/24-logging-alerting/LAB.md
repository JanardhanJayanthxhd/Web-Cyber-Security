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

Successful and failed authentication have different monitoring value.

</details>

<details>
<summary>Hint 2</summary>

Security events should be emitted without exposing passwords or tokens.

</details>

<details>
<summary>Hint 3</summary>

Record the failed username and a stable event message in the security logger.

</details>
