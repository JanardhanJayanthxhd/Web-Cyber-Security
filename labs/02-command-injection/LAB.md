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

## Testing examples

First, log in and save a bearer token:

```bash
TOKEN=$(curl -s -X POST http://127.0.0.1:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"alice","password":"Shopper!Pass123"}' \
  | python -c "import sys, json; print(json.load(sys.stdin)['access_token'])")
```

> **Note:** On Windows PowerShell, use `curl.exe` instead of `curl`. For the vulnerable branch on native Windows (`cmd.exe`), shell syntax such as `;` and `touch` behaves differently—use Git Bash/WSL for the exact commands below, or replace `; touch ...` with `&echo pwned>data/ci-check.txt`.

### Example 1: Semicolon command injection creating a marker file

```bash
rm -f data/command-injection-marker
curl -i -X POST \
  -H "Authorization: Bearer $TOKEN" \
  "http://127.0.0.1:8000/profile/backup?source=tests/functional%3B%20touch%20data/command-injection-marker"
ls -la data/command-injection-marker
```

- **With vulnerability (`lab/02-command-injection`):** Returns `200 OK` (`{"status":"created"}`) and creates `data/command-injection-marker`.
- **Without vulnerability (`main`):** Returns `400 Bad Request` (`{"detail":"Source must be a project directory"}`) and does **not** create the marker file.

### Example 2: Chained command execution with output redirection

```bash
rm -f data/ci-check.txt
curl -i -X POST \
  -H "Authorization: Bearer $TOKEN" \
  "http://127.0.0.1:8000/profile/backup?source=tests/functional%20%26%26%20echo%20pwned%20%3E%20data/ci-check.txt"
cat data/ci-check.txt
```

- **With vulnerability (`lab/02-command-injection`):** Returns `200 OK` and writes `pwned` into `data/ci-check.txt`.
- **Without vulnerability (`main`):** Returns `400 Bad Request` (`{"detail":"Source must be a project directory"}`) and `data/ci-check.txt` does not exist.

### Automated check

```bash
pytest tests/security/test_02_command_injection.py
```

- **With vulnerability:** Fails (creates the marker / returns `200`).
- **Without vulnerability:** Passes (`400` and no marker file).

Clean up any test files afterwards (`rm -f data/command-injection-marker data/ci-check.txt`). A valid backup (`source=tests/functional`) returns `200 OK` in both cases.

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
