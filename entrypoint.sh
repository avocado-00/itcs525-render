#!/usr/bin/env sh
set -eu

echo "APP_ENV=${APP_ENV:-prod}"
if [ "${APP_ENV:-prod}" = "dev" ]; then
    echo "Starting FastAPI dev server..."
    exec fastapi dev main.py --host 0.0.0.0 --port "${PORT:-5000}"
else
    echo "Starting FastAPI production server..."
    exec fastapi run main.py --host 0.0.0.0 --port "${PORT:-5000}"
fi
