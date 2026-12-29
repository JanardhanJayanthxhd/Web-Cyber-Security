# Lab 13: session and token storage/revocation

## Scenario

The logout operation reports success but does not revoke the server-side session.

## How to reproduce

1. Log in and save the bearer token.
2. Call logout with that token.
3. Use the same token to access a protected endpoint.

```bash
pytest tests/security/test_13_session_tokens.py
```

## STRIDE category

Information disclosure.

## OWASP 2025 category

Authentication failures.

## What fixed means

Logout removes the active server-side session and the token is unusable afterward.

## Hints

<details>
<summary>Hint 1</summary>

A successful response does not prove that server state changed.

</details>

<details>
<summary>Hint 2</summary>

Session validity is checked against stored records.

</details>

<details>
<summary>Hint 3</summary>

Delete the matching session record during logout.

</details>
