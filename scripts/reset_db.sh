#!/bin/bash
# Reset and reseed the SQLite database

# Ensure we're in the right directory
cd "$(dirname "$0")"

# Run the database setup script
python setup.py reset