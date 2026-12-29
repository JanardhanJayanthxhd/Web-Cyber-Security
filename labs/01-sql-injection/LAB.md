# Lab 01: SQL Injection

## Scenario
A vulnerable endpoint allows users to input a product ID. The application constructs SQL queries by concatenating user input, enabling injection attacks.

## How to Reproduce
1. Register as a normal user.
2. Log in.
3. Access the product detail page with ID parameter.
4. Inject a malicious payload to make the query return all products.

## STRIDE Category
Injection

## OWASP 2025 Category
A03: Injection

## What "Fixed" Means
The application should use parameterized queries or an ORM that automatically handles quoting, preventing injection.

## Hints
<details>
<summary>Hint 1</summary>
Use prepared statements with placeholders.
</details>
<details>
<summary>Hint 2</summary>
Never concatenate user input directly into SQL strings.
</details>
<details>
<summary>Hint 3</summary>
Validate and sanitize input, but the primary defense is parameterization.
</details>