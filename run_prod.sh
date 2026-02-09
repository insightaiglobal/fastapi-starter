#!/bin/bash

cd "$(dirname "$0")"

git fetch origin
git reset --hard origin/main

source venv/bin/activate

pip install --upgrade pip
pip install -r requirements.txt

exec gunicorn app.main:app \
  -k uvicorn.workers.UvicornWorker \
  --workers 1 \
  --bind 0.0.0.0:8000 \
  --timeout 120