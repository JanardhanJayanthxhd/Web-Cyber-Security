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

`main` reads `SECURITY_LAB_JWT_SECRET` for JWT signing. Set it before starting:

```bash
export SECURITY_LAB_JWT_SECRET="$(python -c 'import secrets; print(secrets.token_urlsafe(32))')"
```

The seed users are `alice` and `bob`, both with the fake password `Shopper!Pass123`.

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

- [x] Lab 01 SQL injection
- [x] Lab 02 command injection
- [x] Lab 03 path traversal
- [x] Lab 04 file upload
- [x] Lab 05 XSS
- [x] Lab 06 IDOR
- [x] Lab 07 missing role checks
- [x] Lab 08 mass assignment
- [x] Lab 09 SSRF
- [x] Lab 10 weak password hashing
- [x] Lab 11 brute force/rate limiting
- [x] Lab 12 JWT flaws
- [x] Lab 13 session and token storage/revocation
- [x] Lab 14 CSRF
- [x] Lab 15 password reset
- [x] Lab 16 OAuth
- [x] Lab 17 price tampering
- [x] Lab 18 race condition
- [x] Lab 19 denial of service
- [x] Lab 20 secrets in git
- [x] Lab 21 security misconfiguration and CORS
- [x] Lab 22 vulnerable dependencies
- [x] Lab 23 failing open on errors
- [x] Lab 24 logging and alerting
