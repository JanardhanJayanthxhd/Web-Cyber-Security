# Lab 10: weak password hashing

## Scenario

Registered passwords are stored using a fast unsalted hash.

## How to reproduce

1. Register a user.
2. Inspect the stored password hash through the test database.
3. Observe that it is a single unsalted SHA-256 digest.

```bash
pytest tests/security/test_10_weak_password.py
```

## STRIDE category

Information disclosure.

## OWASP 2025 category

Cryptographic failures.

## What fixed means

Passwords are stored using a salted adaptive password-hashing function with a suitable work factor.

## Hints

<details>
<summary>Hint 1</summary>

Fast general-purpose hashes are not designed for password storage.

</details>

<details>
<summary>Hint 2</summary>

Password hashes should contain both a unique salt and a costly work factor.

</details>

<details>
<summary>Hint 3</summary>

Use a dedicated password-hashing API or a key derivation function configured for passwords.

</details>
