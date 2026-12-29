# Lab 06: insecure direct object reference

## Scenario

The order detail endpoint retrieves an order by identifier without confirming ownership.

## How to reproduce

1. Create an order as one user.
2. Authenticate as another user.
3. Request the first user's order identifier.

```bash
pytest tests/security/test_06_idor.py
```

## STRIDE category

Information disclosure.

## OWASP 2025 category

Broken access control.

## What fixed means

An authenticated user can retrieve only orders associated with their account.

## Hints

<details>
<summary>Hint 1</summary>

The lookup accepts an object identifier and a request user.

</details>

<details>
<summary>Hint 2</summary>

Object ownership is an authorization decision, not a convenience filter.

</details>

<details>
<summary>Hint 3</summary>

Add the authenticated user's identifier to the database lookup.

</details>
