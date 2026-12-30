#!/usr/bin/env bash
set -euo pipefail

cd "$(git rev-parse --show-toplevel)"
rm -rf data
mkdir -p data
export SECURITY_LAB_JWT_SECRET="${SECURITY_LAB_JWT_SECRET:-reset-db-only-secret}"
python -c "from src.database import Base, engine; Base.metadata.create_all(bind=engine); from main import seed_database; seed_database()"
#!/usr/bin/env bash
set -euo pipefail

rm -rf data
mkdir -p data
python -c "from src.database import Base, engine; Base.metadata.create_all(bind=engine)"