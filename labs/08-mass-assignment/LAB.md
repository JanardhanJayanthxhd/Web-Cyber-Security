# Lab 08: mass assignment

## Scenario

The profile update endpoint accepts a role field even though that field is reserved for administrative account management.

## How to reproduce

1. Register and log in as an ordinary user.
2. Submit a profile update that sets `is_admin` to `true`.
3. Attempt an administrative endpoint.

```bash
pytest tests/security/test_08_mass_assignment.py
```

## STRIDE category

Elevation of privilege.

## OWASP 2025 category

Mass assignment.

## What fixed means

Client profile updates can change only profile fields intended for users. Privileged fields remain unchanged.

## Hints

<details>
<summary>Hint 1</summary>

The request model contains a field that is not part of ordinary profile editing.

</details>

<details>
<summary>Hint 2</summary>

Server-side assignment should use an explicit allowlist.

</details>

<details>
<summary>Hint 3</summary>

Remove the privileged field from request handling and assign only `display_name`.

</details>
