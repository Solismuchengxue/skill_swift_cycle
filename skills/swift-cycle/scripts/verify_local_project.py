"""Verify an already identified Windows desktop project without Git metadata."""

import argparse
from contextlib import closing
import json
import ntpath
import os
from pathlib import Path
import re
import sqlite3
import sys


def canonical_windows_path(path):
    path = path.replace("/", "\\")
    if path[:8].casefold() == "\\\\?\\unc\\":
        path = "\\\\" + path[8:]
    elif path.startswith("\\\\?\\"):
        path = path[4:]
    drive, tail = ntpath.splitdrive(path)
    if (not re.fullmatch(r"[A-Za-z]:|\\\\[^\\?.]+[^\\]*\\[^\\]+", drive)
            or not tail.startswith("\\") or "\x00" in path
            or any(part in (".", "..") for part in tail.split("\\"))):
        raise ValueError("Expected an absolute Windows path.")
    return ntpath.normcase(ntpath.normpath(path))


def unique_fields(pairs):
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise ValueError("Duplicate project registration field.")
    return fields


def verify_project(database, project_id, cwd):
    """Read a single project registration and verify the root used for creation."""
    if not project_id.strip():
        raise ValueError("Missing project ID.")
    location = database.absolute().as_uri() + "?mode=ro"
    with closing(sqlite3.connect(location, uri=True, timeout=1.0)) as connection:
        matches = connection.execute(
            """
            SELECT entry.value, entry.type
            FROM settings, json_each(settings.value) AS entry
            WHERE settings.key = 'local-projects' AND entry.key = ?
            """,
            (project_id,),
        ).fetchall()
    if len(matches) != 1:
        raise ValueError("The local desktop project registration is not unique.")

    value, kind = matches[0]
    if kind != "object":
        raise ValueError("Invalid project record.")
    project = json.loads(value, object_pairs_hook=unique_fields)
    if not isinstance(project, dict) or project.get("id") != project_id:
        raise ValueError("The desktop project registration has a mismatched identity.")
    if any(project.get(key, "local") != "local" for key in ("hostId", "projectKind")):
        raise ValueError("Project registration conflicts with the local host.")
    roots = project.get("rootPaths")
    if not isinstance(roots, list) or len(roots) != 1 or not isinstance(roots[0], str):
        raise ValueError("The desktop project must have exactly one root.")

    root = roots[0]
    if canonical_windows_path(root) != canonical_windows_path(cwd):
        raise ValueError("The desktop project root does not match the source directory.")
    return {"projectId": project_id, "hostId": "local", "path": root}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-id", required=True)
    parser.add_argument("--cwd", required=True)
    args = parser.parse_args()
    if os.name != "nt":
        parser.error("The local desktop project fallback requires Windows.")

    codex_home = os.environ.get("CODEX_HOME")
    home = Path(codex_home) if codex_home else Path.home() / ".codex"
    try:
        project = verify_project(home / ".codex-global-state.sqlite", args.project_id, args.cwd)
    except (ValueError, TypeError, sqlite3.Error) as error:
        print(f"Local project could not be verified: {error}", file=sys.stderr)
        return 1
    print(json.dumps(project))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
