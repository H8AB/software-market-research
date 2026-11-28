#!/usr/bin/env python3
"""Copy the canonical skill into a project, without changing global settings."""
import argparse
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]


def install(agent, project):
    destination = Path(project).resolve() / {"codex": ".agents", "claude": ".claude"}[agent] / "skills" / "software-market-research"
    if destination.exists() or destination.is_symlink():
        raise ValueError("Destination exists; review or remove it before reinstalling: " + str(destination))
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(ROOT / "skills" / "software-market-research", destination,
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    return destination


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("agent", choices=("codex", "claude"))
    parser.add_argument("--project", required=True)
    args = parser.parse_args()
    try:
        print(install(args.agent, args.project))
    except (OSError, ValueError) as exc:
        print("Error: " + str(exc), file=sys.stderr)
        sys.exit(1)
