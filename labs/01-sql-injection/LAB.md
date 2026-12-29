# Lab 01: SQL injection

## Scenario
The product search endpoint accepts text that is later used in a database query.
Try to make the search return records that do not match the supplied text.

## How to reproduce

1. Start the app.
2. Call `GET /products?search=%27%20OR%201%3D1%20--`.
3. Observe whether unrelated products are returned.

```bash
pytest tests/security/test_01_sql_injection.py
```

## STRIDE category

Tampering.

## OWASP 2025 category

Injection.

## What fixed means

The endpoint accepts ordinary search text only and always returns only products whose names match that text. The database receives user input separately from query structure.

<details>
<summary>Hint 1</summary>

Compare how the search text is placed into the SQL statement with how ordinary values are handled elsewhere in the application.

</details>

<details>
<summary>Hint 2</summary>

Database query structure should be fixed before user input is introduced.

</details>

<details>
<summary>Hint 3</summary>

Look for a query API that binds values as parameters instead of assembling SQL text.

</details>