# Lab 07: missing role checks

## Scenario

Administrative endpoints are authenticated but do not verify that the authenticated account has the administrator role.

## How to reproduce

1. Register and log in as an ordinary user.
2. Call an administrative endpoint.
3. Observe that the operation succeeds.

```bash
pytest tests/security/test_07_missing_role.py
```

## STRIDE category

Elevation of privilege.

## OWASP 2025 category

Broken access control.

## What fixed means

Administrative operations require both authentication and the administrator role.

## Hints

<details>
<summary>Hint 1</summary>

Authentication confirms identity, but it does not confirm authorization.

</details>

<details>
<summary>Hint 2</summary>

The current account has a role field that is not consulted.

</details>

<details>
<summary>Hint 3</summary>

Apply a role-checking dependency to every administrative route.

</details>
