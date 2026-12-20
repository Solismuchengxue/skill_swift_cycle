"""Single synthetic design-link contract; never an installer or a consumer-project runner."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import stat
import tempfile

OLD = b"[API](design-v17.md#api)"
NEW = b"[API](design-v18.md#interfaces)"
EXIT = {"checked": 0, "unchanged": 0, "migrated": 0, "replayed": 0,
        "failed": 1, "rolled_back": 1, "blocked": 2, "recovery_failed": 3}


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def lines(data):
    """Deliberately small fixture grammar. Don't interpret examples as live interfaces."""
    s = data.decode("utf-8-sig")
    require(not re.search(r"(?m)^ {0,3}(?:~{3,}|\x60{3,})|<|\x00", s), "unsupported markup")
    return s.splitlines()


def entry(readme):
    pattern = re.compile(r"\[[^\[\]\n]+\]\(([\w-]+\.md)#([\w-]+)\)")
    found = [m.groups() for line in lines(readme) if (m := pattern.fullmatch(line))]
    require(len(found) == 1, "expected one standalone local section link")
    return found[0]


def section(design, anchor):
    titles = [i for i, line in enumerate(design) if line == "## " + anchor]
    require(len(titles) == 1, f"missing or ambiguous #{anchor}")
    start = titles[0] + 1
    end = next((i for i in range(start, len(design)) if design[i].startswith("#")), len(design))
    return design[start:end]


def check_link(readme: bytes, design: bytes, required="stable"):
    """Literal standalone [label](name.md#token), ## token and contract: VALUE; no slugger."""
    _, anchor = entry(readme)
    body = section(lines(design), anchor)
    contracts = [line for line in body if line.startswith("contract:")]
    require(contracts == ["contract: " + required], f"#{anchor}: expected contract: {required}")
    return anchor


def unique(pairs):
    require(len(dict(pairs)) == len(pairs), "duplicate evidence field")
    return dict(pairs)


def exact(parent, name):
    match = next((p for p in parent.iterdir() if p.name == name), None)
    require(match is not None, f"missing path with exact spelling: {name}")
    return match


def source_root():
    """Anchor fixture scope to this program, never to a marker supplied in cwd."""
    source = Path(__file__).resolve(strict=True)
    require(source.name == "m6_project_migration.py", "unexpected verifier filename")
    require(source.parent.name == "tools", "verifier must be in repository tools/")
    root = source.parents[1]
    tools = exact(root, "tools")
    require(tools.is_dir() and not tools.is_symlink() and not tools.is_junction(),
            "not the Swift Cycle source repository")
    marker = exact(tools, "check_repository.py")
    require(marker.is_file() and not marker.is_symlink(), "missing repository checker")
    return root


def local_case(path):
    root = source_root()
    cwd = Path.cwd().resolve(strict=True)
    require(cwd.parts == root.parts, "run from this verifier's source repository root")
    base = root / "tmp"
    case = Path(path).absolute()
    require(case.parts[:len(base.parts)] == base.parts and len(case.parts) > len(base.parts)
            and ".." not in case.parts, "outside tmp/ or non-exact path")
    directory = root
    for name in case.parts[len(root.parts):]:
        directory = exact(directory, name)
        require(not directory.is_symlink() and not directory.is_junction() and directory.is_dir(),
                "redirected or missing directory")
        for marker in (".git", "AGENTS.override.md"):
            p = directory / marker
            require(not p.exists() and not p.is_symlink() and not p.is_junction(), "not an isolated fixture")
    return directory


def read(p):
    p = exact(p.parent, p.name)
    require(not p.is_symlink() and not p.is_junction() and p.is_file()
            and p.stat().st_nlink == 1, f"missing or redirected {p.name}")
    return p.read_bytes()


def replace(p, expected, new):
    """Same-directory rename. Don't overwrite a detected concurrent edit."""
    info = p.stat()
    require(info.st_mode & stat.S_IWUSR and
            not getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_READONLY, "read-only entry")
    require(read(p) == expected, "entry changed before replacement")
    out = tempfile.NamedTemporaryFile(dir=p.parent, delete=False)
    candidate = Path(out.name)
    try:
        with out:
            out.write(new)
        require(read(candidate) == new and read(p) == expected, "entry changed before replacement")
        candidate.replace(p)
    except (OSError, ValueError):
        candidate.unlink(missing_ok=True)
        raise


def run(path, mode="review", *, required="stable"):
    receipt = {"writes": [], "checks": []}

    def result(status, reason):
        return {**receipt, "status": status, "reason": reason}

    def verify(data, name):
        design = read(case / name)
        anchor = check_link(data, design, required=required if mode == "inspect-link" else "stable")
        receipt["checks"].append(name + "#" + anchor)
        return design

    try:
        case = local_case(path)
        if mode == "inspect-link":
            # Independent project check; no migration policy, fixture ledger or version needed.
            try:
                data = read(case / "README.md")
                name, anchor = entry(data)
                require(re.fullmatch(r"[a-z0-9_-]+", anchor), "expected literal lowercase H2 id")
                require(not re.fullmatch(r"(?:aux|prn|con|nul|com\d|lpt\d)\.md", name, re.I),
                        "reserved document name")
                verify(data, name)
                return result("checked", "link and section contract verified")
            except (OSError, ValueError) as exc:
                return result("failed", str(exc))

        policy_raw = read(case / "AGENTS.md")
        rules = lines(policy_raw)
        policy = ["M6 fixture: design-link", "source: v1.7.0"]
        require(rules in (policy, policy + ["records: JOURNAL.md"]), "unknown fixture or source")
        if rules == policy:
            task, history = read(case / "TODO.md"), read(case / "DEVLOG.md")
        else:
            task = history = read(case / "JOURNAL.md")
        require(any(re.match(r"^- \[ \] \S", ln) for ln in lines(task)), "missing open work")
        require(any(re.match(r"^- [^\s\[]", ln) for ln in lines(history)), "missing history")
        page = case / "README.md"
        current = read(page)
        receipt["before_sha256"] = sha256(current).hexdigest()
        if mode in ("check", "check-target"):
            try:
                name = entry(current)[0] if mode == "check" else "design-v18.md"
                require(name in ("design-v17.md", "design-v18.md"), "unknown project document")
                verify(current, name)
            except ValueError as exc:
                return result("failed", str(exc))
            return result("checked", "link and section contract verified")

        raw = read(case / "evidence.json")
        evidence = json.loads(raw, object_pairs_hook=unique)
        fields = {"loaded", "target", "source_sha256", "target_sha256", "recovery_sha256", "allow"}
        require(isinstance(evidence, dict) and set(evidence) == fields, "incomplete or unknown evidence")
        require(evidence["loaded"] == "v1.7.0" and evidence["target"] in ("v1.7.0", "v1.8.0"),
                "unverified project version")
        backup = read(case / "recovery.md")
        source, target = read(case / "design-v17.md"), read(case / "design-v18.md")
        for key, data in (("source", source), ("target", target), ("recovery", backup)):
            digest = sha256(data).hexdigest()
            require(evidence[key + "_sha256"] == digest, key + " digest mismatch")
            receipt[key + "_sha256"] = digest
        require(evidence["target"] != evidence["loaded"] or source == target, "conflicting version bytes")
        # Replace only the one live row. Preserve BOM, all line endings and quoted history.
        body = backup.removeprefix(b"\xef\xbb\xbf")
        rows = body.splitlines(keepends=True)
        active = [i for i, row in enumerate(rows) if row.rstrip(b"\r\n") == OLD]
        require(len(active) == 1, "expected one original entry")
        rows[active[0]] = NEW + rows[active[0]][len(OLD):]
        candidate = backup[:len(backup) - len(body)] + b"".join(rows)
        require(current in (backup, candidate), "entry differs from recovery point")
        check_link(backup, source)
        receipt["checks"].append("recovery:design-v17.md#api")
        headings = lines(target)
        if "## api" in headings:
            require(current == backup, "conflicting entry")
            check_link(current, target)
            receipt["checks"].append("design-v18.md#api")
            return result("unchanged", "same bytes" if source == target else "used section compatible")
        section(headings, "interfaces")
        if current == candidate:
            check_link(current, target)
            receipt["checks"].append("design-v18.md#interfaces")
            return result("replayed", "already migrated")
        require(mode == "apply" and evidence["allow"] == "README.md:design-link",
                "missing #api; need --apply and README.md:design-link permission")
        require(read(case / "AGENTS.md") == policy_raw and read(case / "evidence.json") == raw
                and read(case / "recovery.md") == backup
                and read(case / "design-v17.md") == source and read(case / "design-v18.md") == target,
                "evidence changed")
        replace(page, backup, candidate)
    except (ValueError, OSError, RecursionError) as exc:
        return result("blocked", str(exc))

    receipt["writes"].append("README.md:migrate")
    try:
        actual = read(page)
        receipt["candidate_sha256"] = sha256(actual).hexdigest()
        require(actual == candidate, "entry changed during verification")
        require(verify(actual, entry(actual)[0]) == target, "target changed")
        return result("migrated", "updated one link and verified live section")
    except (OSError, ValueError) as first:
        receipt["failure"] = str(first)
        try:
            require(read(case / "recovery.md") == backup, "recovery point changed")
            replace(page, candidate, backup)
            receipt["writes"].append("README.md:restore")
            restored = read(page)
            receipt["restored_sha256"] = sha256(restored).hexdigest()
            require(restored == backup and verify(restored, entry(restored)[0]) == source,
                    "restored bytes or source changed")
            return result("rolled_back", "original bytes and effective link verified")
        except (OSError, ValueError) as error:
            return result("recovery_failed", str(error))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    cli.add_argument("fixture", type=Path)
    opt = cli.add_mutually_exclusive_group()
    cli.add_argument("--require", help="expected contract value (only with --inspect-link)")
    for name in ("apply", "check", "check-target", "inspect-link"):
        opt.add_argument("--" + name, dest="mode", action="store_const", const=name)
    args = cli.parse_args()
    if args.require is not None and (args.mode != "inspect-link" or not args.require.strip()):
        cli.error("--require must be non-blank and used only with --inspect-link")
    outcome = run(args.fixture, args.mode, required=args.require or "stable")
    print(json.dumps(outcome, sort_keys=True))
    raise SystemExit(EXIT[outcome["status"]])
