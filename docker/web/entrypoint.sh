#!/usr/bin/env bash
set -e

# Attente Postgres (simple, sans dépendance externe)
python - <<'PY'
import os, time
import psycopg
host=os.getenv("POSTGRES_HOST","db")
port=os.getenv("POSTGRES_PORT","5432")
db=os.getenv("POSTGRES_DB","miam")
user=os.getenv("POSTGRES_USER","miam")
pwd=os.getenv("POSTGRES_PASSWORD","miam")

for i in range(60):
    try:
        psycopg.connect(host=host, port=port, dbname=db, user=user, password=pwd).close()
        break
    except Exception:
        time.sleep(1)
else:
    raise SystemExit("Postgres not ready")
PY

exec "$@"
