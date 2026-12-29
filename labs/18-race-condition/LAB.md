# Lab 18: race condition

## Scenario

Checkout can process the same cart concurrently, allowing duplicate orders or stock checks to race.

## How to reproduce

1. Add one item to a cart.
2. Submit two checkout requests concurrently.
3. Observe whether more than one order is accepted.

```bash
pytest tests/security/test_18_race_condition.py
```

## STRIDE category

Tampering.

## OWASP 2025 category

Business logic.

## What fixed means

Concurrent checkout operations cannot both consume the same cart or stock state.

## Hints

<details>
<summary>Hint 1</summary>

The cart state is read and changed across multiple operations.

</details>

<details>
<summary>Hint 2</summary>

Two threads can pass the stock check before either removes the cart.

</details>

<details>
<summary>Hint 3</summary>

Serialize or atomically claim the checkout state before modifying stock.

</details>
