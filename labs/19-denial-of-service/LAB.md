# Lab 19: denial of service

## Scenario

A bulk product endpoint accepts an unbounded caller-controlled limit.

## How to reproduce

1. Call the bulk endpoint with an extremely large limit.
2. Observe that the request is accepted.

```bash
pytest tests/security/test_19_denial_of_service.py
```

## STRIDE category

Denial of service.

## OWASP 2025 category

Unrestricted resource consumption.

## What fixed means

The endpoint rejects excessive limits and keeps work bounded.

## Hints

<details>
<summary>Hint 1</summary>

The caller controls the size of the query result.

</details>

<details>
<summary>Hint 2</summary>

Large result sets consume CPU, memory, and bandwidth.

</details>

<details>
<summary>Hint 3</summary>

Validate and cap the requested limit before querying.

</details>
