# Lab 20: secrets in git

## Scenario

A local environment file containing a fake secret was committed to the repository.

## How to reproduce

1. Run `git ls-files`.
2. Inspect the tracked environment file.
3. Observe that a credential-like value is present.

```bash
pytest tests/security/test_20_secrets_in_git.py
```

## STRIDE category

Information disclosure.

## OWASP 2025 category

Secrets management.

## What fixed means

Environment files containing secrets are untracked and ignored, and no credential-like value remains in tracked files.

## Hints

<details>
<summary>Hint 1</summary>

Git tracks files independently of whether they contain runtime configuration.

</details>

<details>
<summary>Hint 2</summary>

Review ignore rules and tracked file names.

</details>

<details>
<summary>Hint 3</summary>

Remove the secret file from tracking and add an appropriate ignore rule.

</details>
