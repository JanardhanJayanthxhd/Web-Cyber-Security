# Security Lab

## Setup

```bash
# Clone repo (or copy this folder)
cd security-lab

# Install dependencies (requires Python 3.10+)
python -m pip install -r requirements.txt

# Create and seed the SQLite database
./scripts/reset_db.sh

# Start the app (FastAPI on 8000)
./scripts/run.sh
```

## Switching Labs

```bash
# Checkout a lab branch (e.g., first lab)
git checkout lab/01-sql-injection

# Create a fix branch for your work
git checkout -b fix/01-name

# After fixing, run the security test
pytest tests/security/test_01_sql_injection.py

# When green, discard the temporary fix and return to main
git checkout main
```

## Running Tests

```bash
# Functional tests (should pass on main)
pytest tests/functional/

# Security exploit tests (fail on lab branches)
pytest tests/security/
```

## SSH Port Forwarding (from laptop)

Forward port 8000 on your laptop to the phone's localhost:

```bash
ssh -L 8000:127.0.0.1:8000 user@phone
```

Then open `http://127.0.0.1:8000` on your laptop.

## Progress Checklist

- [ ] Lab 01 (SQL injection) - done
- [ ] Lab 02 (Command injection) - done
- [ ] Lab 03 (Path traversal) - done