#!/usr/bin/env python3
import importlib.util
import json
import py_compile
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PROJECTS = [
    {
        "id": "covid-analysis",
        "path": "data-analysis/covid-vaccination-analysis",
        "entry": "main.py",
        "notes": "Tkinter/matplotlib data project.",
    },
    {
        "id": "td1-basics",
        "path": "data-analysis/td1-basics",
        "entry": "main.py",
        "notes": "Console TD1 basics menu.",
    },
    {
        "id": "2048",
        "path": "games/2048",
        "entry": "main.py",
        "notes": "Requires the school/course library eniseboard.",
    },
    {
        "id": "tetris-sawblades",
        "path": "games/tetris-sawblades",
        "entry": "main.py",
        "notes": "Guizero/tkinter Tetris and sawblades package.",
    },
    {
        "id": "pong",
        "path": "games/pong",
        "entry": "main.py",
        "notes": "Guizero Pong game.",
    },
    {
        "id": "arcade-menu",
        "path": "games/arcade-menu",
        "entry": "main.py",
        "notes": "GUI launcher for Pong, Morpion/Tic-Tac-Toe, and Flappy Bird.",
    },
]

IMPORT_ALIASES = {
    "PIL": "Pillow",
    "sklearn": "scikit-learn",
}


def import_names(source):
    names = set()
    for line in source.splitlines():
        stripped = line.strip()
        if stripped.startswith("import "):
            chunk = stripped.removeprefix("import ")
            for part in chunk.split(","):
                names.add(part.strip().split(" ")[0].split(".")[0])
        elif stripped.startswith("from "):
            chunk = stripped.removeprefix("from ")
            names.add(chunk.split(" ")[0].split(".")[0])
    return sorted(name for name in names if name and name != "__future__")


def check_project(project):
    project_dir = ROOT / project["path"]
    entry = project_dir / project["entry"]
    result = {
        "id": project["id"],
        "path": project["path"],
        "syntax": "ok",
        "missing_imports": [],
        "warnings": [],
        "notes": project["notes"],
    }

    if not entry.exists():
        result["syntax"] = "missing"
        result["warnings"].append(f"Missing entry file: {entry}")
        return result

    try:
        py_compile.compile(str(entry), doraise=True)
    except py_compile.PyCompileError as exc:
        result["syntax"] = "error"
        result["warnings"].append(str(exc))
        return result

    source = entry.read_text(encoding="utf-8", errors="replace")
    for name in import_names(source):
        if name in {"atexit", "csv", "functools", "math", "os", "random", "time", "tkinter"}:
            continue
        if name == "winsound":
            if not (project_dir / "winsound.py").exists() and importlib.util.find_spec(name) is None:
                result["missing_imports"].append("winsound")
                result["warnings"].append("winsound is Windows-only; add a local shim or test this script on Windows.")
            continue
        if importlib.util.find_spec(name) is None:
            result["missing_imports"].append(IMPORT_ALIASES.get(name, name))

    return result


def main():
    results = [check_project(project) for project in PROJECTS]

    if "--json" in sys.argv:
        print(json.dumps(results, indent=2))
        return 0

    failed = False
    for result in results:
        label = f"{result['id']} ({result['path']})"
        if result["syntax"] == "ok" and not result["missing_imports"]:
            print(f"[OK] {label}")
        else:
            failed = True
            print(f"[CHECK] {label}")
            print(f"  syntax: {result['syntax']}")
            if result["missing_imports"]:
                print(f"  missing imports: {', '.join(sorted(set(result['missing_imports'])))}")
        for warning in result["warnings"]:
            print(f"  warning: {warning}")
        print(f"  notes: {result['notes']}")

    print()
    print("Run a project with: python3 scripts/run_project.py <project-id>")
    print("List project ids with: python3 scripts/run_project.py --list")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
