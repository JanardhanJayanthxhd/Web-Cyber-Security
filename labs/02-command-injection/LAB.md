# Lab 02: command injection

## Scenario

The backup endpoint builds a shell command from a source path. A value containing shell syntax can cause additional harmless commands to run.

## How to reproduce

1. Register and log in.
2. Send a backup request whose source includes `; touch data/command-injection-marker`.
3. Check whether the marker file was created inside the project.

```bash
pytest tests/security/test_02_command_injection.py
```

## STRIDE category

Tampering.

## OWASP 2025 category

Injection.

## What fixed means

The backup operation cannot execute shell syntax supplied by a user, and it handles only an approved project directory.

## Hints

<details>
<summary>Hint 1</summary>

The backup operation is being passed to a shell even though only a file path is needed.

</details>

<details>
<summary>Hint 2</summary>

Shell metacharacters should never be interpreted from application input.

</details>

<details>
<summary>Hint 3</summary>

Prefer a library operation or an argument vector that does not invoke a command interpreter.

</details>
