# Lab 09: server-side request forgery

## Scenario

The preview endpoint fetches an arbitrary caller-provided URL from the server.

## How to reproduce

1. Start the included local fake service.
2. Point the preview endpoint at a private path on that service.
3. Observe that the server returns data from the requested path.

```bash
pytest tests/security/test_09_ssrf.py
```

## STRIDE category

Information disclosure.

## OWASP 2025 category

Server-side request forgery.

## What fixed means

The preview endpoint permits only an approved local HTTP root and rejects unapproved destinations and paths.

## Hints

<details>
<summary>Hint 1</summary>

The request is made from the server, not the caller's browser.

</details>

<details>
<summary>Hint 2</summary>

Destination scheme, host, port, and path all need to be constrained.

</details>

<details>
<summary>Hint 3</summary>

Use an allowlist and validate the parsed URL before making the request.

</details>
