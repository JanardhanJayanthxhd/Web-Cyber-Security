# Lab 21: security misconfiguration and CORS

## Scenario

The API permits browser requests from every origin.

## How to reproduce

1. Send a preflight request with an untrusted origin.
2. Observe permissive CORS headers.

```bash
pytest tests/security/test_21_cors.py
```

## STRIDE category

Information disclosure.

## OWASP 2025 category

Security misconfiguration.

## What fixed means

CORS permits only the intended local frontend origin.

## Hints

<details>
<summary>Hint 1</summary>

The CORS policy is configured at application startup.

</details>

<details>
<summary>Hint 2</summary>

Wildcard origins broaden browser trust.

</details>

<details>
<summary>Hint 3</summary>

Allow-list the exact local frontend origin.

</details>
