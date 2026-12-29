# Lab 15: password reset

## Scenario

Password reset tokens are predictable and can be guessed.

## How to reproduce

1. Register a user.
2. Request a password reset.
3. Inspect the stored reset token.
4. Observe that it follows a predictable pattern.

```bash
pytest tests/security/test_15_password_reset.py
```

## STRIDE category

Information disclosure.

## OWASP 2025 category

Authentication failures.

## What fixed means

Reset tokens are high-entropy, short-lived, single-use values that cannot be predicted.

## Hints

<details>
<summary>Hint 1</summary>

The token is derived directly from account information.

</details>

<details>
<summary>Hint 2</summary>

Security tokens need entropy independent of user identifiers.

</details>

<details>
<summary>Hint 3</summary>

Generate a cryptographically random value and store only a short-lived record.

</details>
