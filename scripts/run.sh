#!/usr/bin/env bash
set -euo pipefail

export SECURITY_LAB_HOST="${SECURITY_LAB_HOST:-127.0.0.1}"
PYTHON="${PYTHON:-python3}"
PYTHON_ARGS=()
if ! command -v "$PYTHON" >/dev/null 2>&1 || ! "$PYTHON" -c "import uvicorn" >/dev/null 2>&1; then
  if command -v python.exe >/dev/null 2>&1 && python.exe -c "import uvicorn" >/dev/null 2>&1; then
    PYTHON=python.exe
  elif command -v py.exe >/dev/null 2>&1; then
    PYTHON=py.exe
    PYTHON_ARGS=(-3)
  else
    PYTHON=python
  fi
fi
export SECURITY_LAB_JWT_SECRET="${SECURITY_LAB_JWT_SECRET:-$("$PYTHON" "${PYTHON_ARGS[@]}" -c 'import secrets; print(secrets.token_urlsafe(32))')}"
if [[ "$SECURITY_LAB_HOST" != "127.0.0.1" && "$SECURITY_LAB_HOST" != "localhost" ]]; then
  echo "Refusing to bind outside 127.0.0.1" >&2
  exit 1
fi

exec "$PYTHON" "${PYTHON_ARGS[@]}" -m uvicorn main:app --host "$SECURITY_LAB_HOST" --port 8000
