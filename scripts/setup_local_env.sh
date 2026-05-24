#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

python3 -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

echo
echo "Local environment ready."
echo "Activate it with: source .venv/bin/activate"
echo "Check projects with: python3 scripts/check_projects.py"
echo "Run a project with: python3 scripts/run_project.py <project-id>"
