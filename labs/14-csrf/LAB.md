# Lab 14: cross-site request forgery

## Scenario

The profile settings endpoint uses cookie authentication but does not validate a CSRF token.

## How to reproduce

1. Log in through the cookie login endpoint.
2. Send a profile settings update from an untrusted origin without a valid CSRF token.
3. Observe that the update is accepted.

```bash
pytest tests/security/test_14_csrf.py
```

## STRIDE category

Tampering.

## OWASP 2025 category

Cross-site request forgery.

## What fixed means

Cookie-authenticated state changes validate an approved origin and a server-issued CSRF token.

## Hints

<details>
<summary>Hint 1</summary>

Cookies are automatically attached to browser requests.

</details>

<details>
<summary>Hint 2</summary>

Browser origin metadata and an application token provide independent checks.

</details>

<details>
<summary>Hint 3</summary>

Validate both origin and CSRF token before changing profile state.

</details>
