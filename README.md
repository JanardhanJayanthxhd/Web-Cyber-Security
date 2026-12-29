# Security Lab

A deliberately vulnerable FastAPI and SQLite shop used to practice backend security one vulnerability at a time.

## Requirements

- Python 3.10+
- Node.js 18+ only if using the React frontend

## Setup

```bash
python -m pip install -r requirements.txt
./scripts/reset_db.sh
./scripts/run.sh
```

The API binds only to `127.0.0.1:8000`. The app refuses to run with another host.

Frontend:

```bash
cd frontend
npm install
npm run dev
```

The frontend is a small Vite/React development UI. The API remains available at `http://127.0.0.1:8000`.

## Switching labs

```bash
git switch lab/01-sql-injection
git switch -c fix/01-name
```

Run the functional tests on every branch:

```bash
pytest tests/functional
```

Run a lab's exploit test:

```bash
pytest tests/security/test_01_sql_injection.py
```

The exploit test should fail on the lab branch and pass on `main`.

## SSH forwarding

From your laptop:

```bash
ssh -L 8000:127.0.0.1:8000 user@phone
```

Open `http://127.0.0.1:8000` locally. Never expose the app to a public interface.

## Progress

- [ ] Lab 01 SQL injection
- [ ] Lab 02 command injection
- [ ] Lab 03 path traversal
- [ ] Lab 04 file upload
- [ ] Lab 05 XSS
- [ ] Lab 06 IDOR
- [ ] Lab 07 missing role checks
- [ ] Lab 08 mass assignment
- [ ] Lab 09 SSRF
- [ ] Lab 10 weak password hashing
- [ ] Lab 11 brute force/rate limiting
- [ ] Lab 12 JWT flaws
- [ ] Lab 13 session and token storage/revocation
- [ ] Lab 14 CSRF
- [ ] Lab 15 password reset
- [ ] Lab 16 OAuth
- [ ] Lab 17 price tampering
- [ ] Lab 18 race condition
- [ ] Lab 19 denial of service
- [ ] Lab 20 secrets in git
- [ ] Lab 21 security misconfiguration and CORS
- [ ] Lab 22 vulnerable dependencies
- [ ] Lab 23 failing open on errors
- [ ] Lab 24 logging and alerting
