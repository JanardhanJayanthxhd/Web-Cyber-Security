#!/usr/bin/env bash
set -euo pipefail

cd "$(git rev-parse --show-toplevel)"
rm -rf data
mkdir -p data
PYTHON="${PYTHON:-python3}"
PYTHON_ARGS=()
if ! command -v "$PYTHON" >/dev/null 2>&1 || ! "$PYTHON" -c "import sqlalchemy" >/dev/null 2>&1; then
  if command -v python.exe >/dev/null 2>&1 && python.exe -c "import sqlalchemy" >/dev/null 2>&1; then
    PYTHON=python.exe
  elif command -v py.exe >/dev/null 2>&1; then
    PYTHON=py.exe
    PYTHON_ARGS=(-3)
  else
    PYTHON=python
  fi
fi
export SECURITY_LAB_JWT_SECRET="${SECURITY_LAB_JWT_SECRET:-reset-db-only-secret}"
"$PYTHON" "${PYTHON_ARGS[@]}" -c "from src.database import Base, engine; Base.metadata.create_all(bind=engine); from main import seed_database; seed_database()"
#!/usr/bin/env bash
set -euo pipefail

rm -rf data
mkdir -p data
python -c "from src.database import Base, engine; Base.metadata.create_all(bind=engine)"