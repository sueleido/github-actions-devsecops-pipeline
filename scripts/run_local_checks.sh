#!/usr/bin/env bash
set -euo pipefail

echo "[1/3] Checking Python syntax..."
python3 -m py_compile app/main.py

echo "[2/3] Running unit tests..."
python3 -m unittest discover -s tests -v

echo "[3/3] Checking optional local Docker & Trivy..."
if command -v docker >/dev/null 2>&1; then
  docker build -t devsecops-demo:local .
  if command -v trivy >/dev/null 2>&1; then
    trivy image --severity CRITICAL,HIGH --ignore-unfixed devsecops-demo:local
  else
    echo "Trivy not installed locally; skipping container scan."
  fi
else
  echo "Docker not installed locally; skipping image build."
fi

echo "Local DevSecOps checks passed."
