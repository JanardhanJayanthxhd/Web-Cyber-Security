#!/bin/bash
# Reset and reseed the SQLite database

# Ensure we're in the right directory
cd "$(dirname "$0")"

# Run the database setup script
python setup.py reset
#!/usr/bin/env bash
set -euo pipefail

rm -rf data
mkdir -p data
python -c "from src.database import Base, engine; Base.metadata.create_all(bind=engine)"