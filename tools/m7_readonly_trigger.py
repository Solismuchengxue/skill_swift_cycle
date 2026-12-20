"""One stdin event, one stdout result. Only isolated, stable fixtures under repo tmp/."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys


MAX_JSON = 64 * 1024
MAX_SOURCE = 256 * 1024
FILES = {"python": "main.py", "node": "index.mjs"}
ID = re.compile(r"[a-z][a-z0-9_-]{0,47}")
ROOT = Path.cwd().resolve()
TMP = ROOT / "tmp"


def unique_object(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate key")
    return obj


def parse(raw):
    if len(raw) > MAX_JSON:
        raise ValueError("oversize input")
    obj = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique_object)
    if not isinstance(obj, dict):
        raise ValueError("expected an object")
    return obj


def event_from(raw):
    obj = parse(raw)
    if set(obj) != {"event", "projects"}:
        raise ValueError("unexpected keys")
    event, names = obj["event"], obj["projects"]
    if not isinstance(names, list) or not 1 <= len(names) <= 32:
        raise ValueError("bad project list")
    if not all(isinstance(item, str) and ID.fullmatch(item) for item in [event, *names]):
        raise ValueError("invalid identifier")
    if len(set(names)) != len(names):
        raise ValueError("duplicate projects")
    return event, names


def checkout_root():
    """Only the repository tools directory may supply the runner."""
    source = Path(__file__).resolve(strict=True)
    if source.name != "m7_readonly_trigger.py" or source.parent.name != "tools":
        return None
    marker = source.with_name("check_repository.py")
    if (marker.is_symlink() or not marker.is_file()
            or not any(p.name == marker.name for p in source.parent.iterdir())):
        return None
    return source.parents[1]


def fixture_file(path, limit):
    """Require local, non-linked components below tmp/. Caller owns the quiescent tree."""
    absolute = path.absolute()
    if absolute.parts[:len(TMP.parts)] != TMP.parts:
        raise ValueError("outside tmp/ or non-exact path")
    relative = absolute.relative_to(TMP)
    if len(relative.parts) < 2:
        raise ValueError("missing fixture directory")
    cursor = ROOT
    for part in ("tmp", *relative.parts):
        if part in (".", "..") or ":" in part or part.endswith((".", " ")):
            raise ValueError("unsafe component")
        if re.fullmatch(r"(?i:con|aux|prn|nul|com[0-9]|lpt[0-9])(?:\..*)?", part):
            raise ValueError("device name")
        # Windows path lookup is ordinarily case-insensitive. Compare immediate
        # entry names before opening anything; never descend into other projects.
        with os.scandir(cursor) as children:
            if not any(child.name == part for child in children):
                raise ValueError("no exact directory entry")
        cursor /= part
        info = cursor.lstat()
        if (stat.S_ISLNK(info.st_mode) or
                getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT):
            raise ValueError("linked component")
        if stat.S_ISDIR(info.st_mode):
            for marker in (".git", "AGENTS.override.md"):
                item = cursor / marker
                if item.exists() or item.is_symlink() or item.is_junction():
                    raise ValueError("not an isolated fixture")
    if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_size > limit:
        raise ValueError("not a bounded, single-link file")
    with cursor.open("rb") as stream:
        if not os.path.samestat(info, os.fstat(stream.fileno())):
            raise ValueError("file changed")
        raw = stream.read(limit + 1)
    if len(raw) != info.st_size:
        raise ValueError("size changed")
    return raw


def syntax_check(stack, source):
    """Compile from stdin, never import the fixture, run it, or consume its commands."""
    if stack == "python":
        cmd = [sys.executable, "-I", "-B", "-S", "-W", "ignore", "-c",
               "import sys; compile(sys.stdin.buffer.read().decode('utf-8-sig'), 'main.py', 'exec')"]
    else:
        node = shutil.which("node.exe" if os.name == "nt" else "node")
        if not node or not Path(node).is_absolute() or Path(node).resolve().is_relative_to(ROOT):
            raise OSError("no external node")
        cmd = [node, "--input-type=module", "--check"]
    env = {k: os.environ[k] for k in ("SystemRoot", "WINDIR", "TEMP", "TMP", "TMPDIR") if k in os.environ}
    env["NODE_DISABLE_COMPILE_CACHE"] = "1"
    result = subprocess.run(cmd, cwd=ROOT, env=env, input=source, capture_output=True, timeout=5)
    if result.returncode == 0:
        return "pass"
    if result.returncode == 1 and re.search(
            rb"(?m)^(SyntaxError|IndentationError|TabError):", result.stderr):
        return "fail"
    raise OSError("runtime failed")


def check(base, name, entry):
    row = {"project": name, "status": "blocked", "verdict": None}
    if not isinstance(entry, dict) or set(entry) != {"stack", "read_only"} or entry["read_only"] is not True:
        return dict(row, reason="no_permission")
    stack = entry["stack"]
    if not isinstance(stack, str) or stack not in FILES:
        return dict(row, reason="unsupported_check")
    try:
        source = fixture_file(base / "projects" / name / FILES[stack], MAX_SOURCE)
        if not source.decode("utf-8-sig").strip():
            raise ValueError("empty source")
    except (OSError, ValueError):
        return dict(row, reason="source_unavailable")
    try:
        verdict = syntax_check(stack, source)
    except (OSError, subprocess.TimeoutExpired):
        return dict(row, reason="runtime_unavailable")
    return dict(row, status="complete", verdict=verdict, check=stack,
                source_sha256=hashlib.sha256(source).hexdigest())


def run(base, event, names):
    if event != "regression":
        return [{"project": name, "status": "not_triggered", "verdict": None} for name in names]
    try:
        root = checkout_root()
        if root is None or root.parts != ROOT.parts:
            raise ValueError("run from repository root")
        policy = parse(fixture_file(base / "policy.json", MAX_JSON))
    except (OSError, ValueError, RecursionError):
        return [{"project": name, "status": "blocked", "verdict": None,
                 "reason": "policy_unavailable"} for name in names]
    return [check(base, name, policy.get(name)) for name in names]


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--fixtures", type=Path, required=True,
                        help="Trusted tmp/<case> with policy.json and projects/<id>/main.py or index.mjs")
    args = parser.parse_args()
    try:
        event, names = event_from(sys.stdin.buffer.read(MAX_JSON + 1))
    except (ValueError, RecursionError):
        print(json.dumps({"error": "invalid_event", "results": []}))
        return 2
    rows = run(args.fixtures, event, names)
    print(json.dumps({"event": event, "results": rows}, sort_keys=True))
    if any(row["status"] == "blocked" for row in rows):
        return 2
    return int(any(row["verdict"] == "fail" for row in rows))


if __name__ == "__main__":
    sys.exit(main())
