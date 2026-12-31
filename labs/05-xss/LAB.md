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

## Testing examples

First, log in and save a bearer token:

```bash
TOKEN=$(curl -s -X POST http://127.0.0.1:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"alice","password":"Shopper!Pass123"}' \
  | python -c "import sys, json; print(json.load(sys.stdin)['access_token'])")
```

> **Note:** On Windows PowerShell, use `curl.exe` instead of `curl` and escape inner quotes in JSON payloads (or use `Invoke-RestMethod`).

### Example 1: Stored `<script>` tag in a product review

```bash
curl -i -X POST http://127.0.0.1:8000/reviews \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"product_id":1,"body":"<script>alert(1)</script>"}'

curl -s http://127.0.0.1:8000/reviews/product/1
```

- **With vulnerability (`lab/05-xss`):** Both responses contain raw `"<script>alert(1)</script>"`.
- **Without vulnerability (`main`):** Both responses return HTML-escaped text: `"&lt;script&gt;alert(1)&lt;/script&gt;"`.

### Example 2: Inline event handler (`<img onerror=...>`)

```bash
curl -i -X POST http://127.0.0.1:8000/reviews \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"product_id":1,"body":"<img src=x onerror=alert(1)>"}'

curl -s http://127.0.0.1:8000/reviews/product/1
```

- **With vulnerability (`lab/05-xss`):** Stores and returns raw `"<img src=x onerror=alert(1)>"`.
- **Without vulnerability (`main`):** Returns `"&lt;img src=x onerror=alert(1)&gt;"`.

### Automated check

```bash
pytest tests/security/test_05_xss.py
```

- **With vulnerability:** Fails (`<script` is returned unescaped).
- **Without vulnerability:** Passes.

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
