#!/bin/sh
set -eu

python /app/scripts/manage_database.py migrate "${SYNOPTIC_DATABASE:-/data/synoptic.db}"
exec "$@"
