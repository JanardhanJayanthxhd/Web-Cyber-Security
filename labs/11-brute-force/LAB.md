# Lab 11: brute-force and rate limiting

## Scenario

The login endpoint permits unlimited invalid authentication attempts.

## How to reproduce

1. Register or identify a valid account.
2. Submit repeated invalid passwords.
3. Observe that the endpoint continues returning authentication failures without throttling.

```bash
pytest tests/security/test_11_brute_force.py
```

## STRIDE category

Denial of service.

## OWASP 2025 category

Authentication failures.

## What fixed means

Repeated invalid login attempts are throttled and the endpoint returns a limiting response after the configured threshold.

## Hints

<details>
<summary>Hint 1</summary>

Authentication is a repeated operation that can be automated.

</details>

<details>
<summary>Hint 2</summary>

Track attempts by account or request origin within a bounded window.

</details>

<details>
<summary>Hint 3</summary>

Return a retry-related status after the threshold and reset state after success.

</details>
