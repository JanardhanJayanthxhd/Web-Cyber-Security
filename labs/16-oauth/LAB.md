# Lab 16: OAuth

## Scenario

The OAuth callback accepts a provider code without requiring a matching request state.

## How to reproduce

1. Start an OAuth flow and obtain a provider code.
2. Submit the callback with attacker-controlled state.
3. Observe that the callback completes.

```bash
pytest tests/security/test_16_oauth.py
```

## STRIDE category

Spoofing.

## OWASP 2025 category

Authentication failures.

## What fixed means

The callback requires state that was issued for the initiating browser flow and rejects mismatches.

## Hints

<details>
<summary>Hint 1</summary>

The provider code is not enough to identify a browser session.

</details>

<details>
<summary>Hint 2</summary>

State must be created before the redirect and checked on return.

</details>

<details>
<summary>Hint 3</summary>

Compare callback state against the stored value and enforce expiry.

</details>
