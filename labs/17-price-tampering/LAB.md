# Lab 17: price tampering

## Scenario

Checkout trusts a client-provided total instead of deriving the amount from product prices.

## How to reproduce

1. Add a product to the cart.
2. Submit checkout with an artificially low `total`.
3. Observe that the order uses the supplied amount.

```bash
pytest tests/security/test_17_price_tampering.py
```

## STRIDE category

Tampering.

## OWASP 2025 category

Business logic.

## What fixed means

The order total is derived from server-side product prices and approved coupons, never from a client total.

## Hints

<details>
<summary>Hint 1</summary>

The checkout request includes a field that duplicates server-owned business data.

</details>

<details>
<summary>Hint 2</summary>

Client input may influence identifiers and quantities, but prices should come from trusted records.

</details>

<details>
<summary>Hint 3</summary>

Remove client total handling and calculate the order from product rows.

</details>
