# Lab 05: cross-site scripting

## Scenario

Product reviews are returned without protecting browsers from active markup.

## How to reproduce

1. Register and log in.
2. Submit a review containing a harmless script marker.
3. Retrieve the review and observe that the markup remains active.

```bash
pytest tests/security/test_05_xss.py
```

## STRIDE category

Tampering.

## OWASP 2025 category

Cross-site scripting.

## What fixed means

Review content is safely encoded or sanitized before it is stored or rendered.

## Hints

<details>
<summary>Hint 1</summary>

Review content is exposed unchanged.

</details>

<details>
<summary>Hint 2</summary>

Markup characters have special meaning in HTML.

</details>

<details>
<summary>Hint 3</summary>

Encode for the output context or use a conservative sanitizer.

</details>
