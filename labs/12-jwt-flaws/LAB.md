# Lab 12: JWT flaws

## Scenario

The JWT reader accepts an unsigned token whose header declares the `none` algorithm.

## How to reproduce

1. Construct a JWT-shaped token with `{"alg":"none"}`.
2. Supply a valid-looking payload and an empty signature.
3. Call the JWT account endpoint.

```bash
pytest tests/security/test_12_jwt_flaws.py
```

## STRIDE category

Elevation of privilege.

## OWASP 2025 category

Authentication failures.

## What fixed means

Only expected, correctly signed JWT algorithms are accepted and signature verification is mandatory.

## Hints

<details>
<summary>Hint 1</summary>

The algorithm is supplied by the token itself.

</details>

<details>
<summary>Hint 2</summary>

An unsigned token should never be treated as authenticated.

</details>

<details>
<summary>Hint 3</summary>

Allow-list the algorithm and always verify the signature using a trusted server secret.

</details>
