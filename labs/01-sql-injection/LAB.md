# Lab 01: SQL injection

## Scenario

The product search endpoint builds SQL from caller-controlled search text.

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

Search text is bound separately from SQL structure and cannot change which records the query selects.

## Hints

<details>
<summary>Hint 1</summary>

Search input is combined with query text before the database receives it.

</details>

<details>
<summary>Hint 2</summary>

Query structure and data values should not share the same string.

</details>

<details>
<summary>Hint 3</summary>

Use an ORM filter or a parameterized statement.

</details>
