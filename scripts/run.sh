#!/usr/bin/env bash
set -euo pipefail

export SECURITY_LAB_HOST="${SECURITY_LAB_HOST:-127.0.0.1}"
export SECURITY_LAB_JWT_SECRET="${SECURITY_LAB_JWT_SECRET:-$(python -c 'import secrets; print(secrets.token_urlsafe(32))')}"
if [[ "$SECURITY_LAB_HOST" != "127.0.0.1" && "$SECURITY_LAB_HOST" != "localhost" ]]; then
  echo "Refusing to bind outside 127.0.0.1" >&2
  exit 1
fi

exec python -m uvicorn main:app --host "$SECURITY_LAB_HOST" --port 8000
