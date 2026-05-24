#!/usr/bin/env python3
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PROJECTS = {
    "covid-analysis": "data-analysis/covid-vaccination-analysis",
    "td1-basics": "data-analysis/td1-basics",
    "2048": "games/2048",
    "tetris-sawblades": "games/tetris-sawblades",
    "pong": "games/pong",
    "arcade-menu": "games/arcade-menu",
}


def list_projects():
    print("Available projects:")
    for project_id, path in PROJECTS.items():
        print(f"  {project_id:<18} {path}")


def main():
    if len(sys.argv) != 2 or sys.argv[1] in {"-h", "--help"}:
        print("Usage: python3 scripts/run_project.py <project-id>")
        print("       python3 scripts/run_project.py --list")
        return 2

    if sys.argv[1] == "--list":
        list_projects()
        return 0

    project_id = sys.argv[1]
    if project_id not in PROJECTS:
        print(f"Unknown project id: {project_id}", file=sys.stderr)
        list_projects()
        return 2

    project_dir = ROOT / PROJECTS[project_id]
    entry = project_dir / "main.py"
    if not entry.exists():
        print(f"Missing entry file: {entry}", file=sys.stderr)
        return 1

    env = os.environ.copy()
    env["PYTHONPATH"] = str(ROOT)
    return subprocess.call([sys.executable, "main.py"], cwd=project_dir, env=env)


if __name__ == "__main__":
    raise SystemExit(main())
