#!/bin/sh
set -e

echo "**** ENTRYPOINT STARTED ****"

wait_for_url() {
  url="$1"
  name="$2"
  max_tries=60

  echo "WAIT: ${name} at ${url}"
  i=1
  while [ "$i" -le "$max_tries" ]; do
    if curl -fsS "$url" >/dev/null 2>&1; then
      echo "READY: ${name} after ${i} attempt(s)"
      return 0
    fi
    echo "WAIT: attempt ${i}/${max_tries} for ${name}"
    sleep 1
    i=$((i + 1))
  done

  echo "ERROR: ${name} not ready at ${url}"
  exit 1
}

case "${RTE}" in
  dev)
    echo "Starting in development mode"
    uv run python app/app.py
    ;;
  test)
    echo "Running tests"

    psql -h "$PGHOST" -U "$PGUSER" -d "$PGDATABASE" -f /app/dbfiles/provisioning.sql

    echo "Seeding database..."
    uv run python scripts/seed_db.py

    uv run gunicorn -b 0.0.0.0:5000 app.app:app &

    wait_for_url "http://127.0.0.1:5000/health" "app"
    wait_for_url "http://nginx/health" "nginx"

    export BASE_URL="http://nginx"
    uv run pytest tests/ -v --cov=app --cov-report=term-missing
    ;;
  *)
    echo "Starting in production mode"
    uv run gunicorn --bind 0.0.0.0:5000 app.app:app
    ;;
esac
