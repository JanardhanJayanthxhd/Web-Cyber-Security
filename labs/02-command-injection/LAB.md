# Lab 02: command injection

## Scenario

The backup endpoint builds a shell command from a caller-controlled source path.

## How to reproduce

1. Register and log in.
2. Submit a source containing shell syntax that creates a harmless marker.
3. Check whether the marker was created inside the project.

```bash
pytest tests/security/test_02_command_injection.py
```

## STRIDE category

Tampering.

## OWASP 2025 category

Injection.

## What fixed means

The backup operation cannot execute shell syntax supplied by a user and handles only an approved project directory.

## Hints

<details>
<summary>Hint 1</summary>

The value is passed to a command interpreter.

</details>

<details>
<summary>Hint 2</summary>

Shell metacharacters have meaning only because the application invokes a shell.

</details>

<details>
<summary>Hint 3</summary>

Use a library operation or argument passing that never invokes a shell.

</details>
