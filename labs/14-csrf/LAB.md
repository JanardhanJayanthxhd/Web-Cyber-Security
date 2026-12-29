# Lab 14: cross-site request forgery

## Scenario

The profile settings endpoint changes account data without checking a browser request's origin or CSRF token.

## How to reproduce

1. Authenticate normally.
2. Send a settings update with an untrusted origin.
3. Observe that the update is accepted.

```bash
pytest tests/security/test_14_csrf.py
```

## STRIDE category

Tampering.

## OWASP 2025 category

Cross-site request forgery.

## What fixed means

State-changing requests validate an approved origin and a server-issued CSRF token.

## Hints

<details>
<summary>Hint 1</summary>

Authentication alone does not prove that the request was intentionally made by the user.

</details>

<details>
<summary>Hint 2</summary>

Browser requests carry origin metadata and can carry an application CSRF token.

</details>

<details>
<summary>Hint 3</summary>

Validate both origin and CSRF token before changing profile state.

</details>
