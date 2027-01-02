"""Read-only checks for the Swift Cycle source repository, never for an adopted project."""
import argparse
from collections import Counter
from collections.abc import Mapping
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import posixpath
import re
import shutil
import subprocess
import sys
import uuid
import xml.etree.ElementTree as ET
from urllib.parse import unquote, urlsplit

try:
    import mistune
    import yaml
    if not mistune.__version__.startswith("3."):
        raise ImportError("expected Mistune 3")
except ImportError as exc:
    print(f"TOOL: {exc} (need mistune 3 and PyYAML)", file=sys.stderr)
    sys.exit(2)

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = "skills/swift-cycle/"
TEMPLATES = PACKAGE + "templates/"
PROFILE = PACKAGE + "references/document-profiles.md"
STANDARD = "docs/engineering_standard.md"
LANDINGS = ("README.md", "README.zh-CN.md")
GUIDES = ("docs/MANUAL.md", "docs/MANUAL.zh-CN.md")
RELEASE = "v2.3.0"
RELEASE_SERIES = RELEASE.removeprefix("v").rsplit(".", 1)[0]
GROUPS = ("project-setup", "health", "requirements", "design", "planning", "implementation",
          "documentation", "experience", "delivery", "automatic")
# One permission order for the entry, manuals and landing pages. Handoff is a
# standalone message, checked separately from commands that accept arguments.
COMMAND_GROUPS = {
    "readonly-commands": (
        ("help", "readonly-commands"), ("status", "project-setup"), ("health", "health"),
        ("review", "health"), ("upgrade", "readonly-commands"), ("cleanup", "documentation"),
        ("accept", "delivery"),
    ),
    "task-commands": (
        ("requirements", "requirements"), ("design", "design"), ("plan", "planning"),
        ("docs", "documentation"), ("lessons", "experience"),
    ),
    "project-commands": (
        ("init", "project-setup"), ("adopt", "project-setup"), ("implement", "implementation"),
    ),
    "handoff": (("handoff", "handoff"),),
    "api-commands": (("api", "api-commands"), ("usage", "api-commands")),
}
ACTIVE_ROUTES = tuple(route for group in COMMAND_GROUPS.values() for route in group)
PASSIVE_COUNT = 18
REFERENCES = {
    "adoption-and-routing", "api", "development", "document-profiles", "governance-boundaries",
    "lifecycle-and-closeout", "superpowers-bridge", "verification", "zh-CN",
}
SCOPE = {"Read only": "read", "Writes": "write", "只读": "read", "写入": "write"}
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
PARSER = mistune.create_markdown(renderer="ast", plugins=["table", "strikethrough"])


def walk(nodes):
    for node in nodes:
        yield node
        yield from walk(node.get("children", []))


def label(node):
    return "".join(n.get("raw", "") for n in walk([node]) if n["type"] in ("text", "codespan"))


def redirected(p):
    return p.is_symlink() or p.is_junction()


def files(root, subtree):
    """Reject redirected paths. Do not follow a link into another checkout."""
    directory = root / subtree
    if any(redirected(p) for p in [directory, *directory.parents] if p.is_relative_to(root)):
        raise ValueError(f"{subtree}: expected a local directory, found a link")
    for p in sorted(directory.iterdir()):
        if redirected(p):
            raise ValueError(f"{p}: unexpected link")
        if p.is_dir():
            yield from files(root, p.relative_to(root))
        elif p.is_file():
            yield p.relative_to(root).as_posix()


def manifest(root):
    return {p[len(PACKAGE):]: hashlib.sha256((root / p).read_bytes()).hexdigest()
            for p in files(root, PACKAGE)}


class Page(HTMLParser):
    """Parse real headings, link targets, HTML anchors and tables in document order."""

    def __init__(self, text):
        super().__init__()
        self.headings, self.links, self.ids = [], [], []
        self.anchors, self.tables, self.sections = set(), {}, {}
        self.section_nodes = {}
        self.summaries = {}
        self.hrefs = set()
        self.blocks = PARSER(text)
        pending = []
        section = None
        for t in walk(self.blocks):
            kind = t["type"]
            if kind in ("block_html", "inline_html"):
                if kind == "block_html" and section not in self.tables:
                    for summary in re.findall(r"<summary>(.*?)</summary>", t["raw"], re.S | re.I):
                        self.summaries.setdefault(section, []).append(summary.strip())
                count = len(self.ids)
                self._hrefs = []
                self.feed(t["raw"])
                if self._hrefs:
                    t["hrefs"] = self._hrefs
                    self.hrefs.update(self._hrefs)
                t["ids"] = self.ids[count:]
                pending.extend(t["ids"])
            elif kind in ("link", "image"):
                self.links.append(t["attrs"]["url"])
                if kind == "link":
                    self.hrefs.add(t["attrs"]["url"])
            elif kind == "heading":
                title = label(t).strip()
                section = (t["attrs"]["level"], title)
                self.headings.append(section)
                self.sections.update(dict.fromkeys(pending, section))
                self.section_nodes.update(dict.fromkeys(pending, t))
                pending.clear()
                base = re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
                slug, i = base, 0
                while slug in self.anchors:
                    i += 1
                    slug = f"{base}-{i}"
                self.anchors.add(slug)
            elif kind == "table":
                rows = [n["children"] for n in walk([t]) if n["type"] == "table_row"]
                self.tables.setdefault(section, []).append(rows)
        self.close()
        self.anchors.update(self.ids)

    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k in ("href", "src"):
                self.links.append(v or "")
                if tag == "a" and k == "href" and v:
                    self._hrefs.append(v)
            elif (k == "id" or (k == "name" and tag == "a")) and v:
                self.ids.append(v)

    def titles(self, level):
        return [name for n, name in self.headings if n == level]


def resolve_path(source, path):
    return posixpath.normpath(posixpath.join(posixpath.dirname(source), unquote(path)))


def check_links(f, page, pages, paths, errors):
    for url in page.links:
        if not url.strip() or "\\" in url or re.match(r"^[a-zA-Z]:", url):
            errors.append(f"{f}: expected a URL or relative link, got {url!r}")
            continue
        u = urlsplit(url)
        if u.scheme in ("https", "http", "mailto", "codex") or u.netloc:
            continue
        if u.scheme:
            errors.append(f"{f}: unexpected link scheme in {url!r}")
            continue
        if f == TEMPLATES + "README.md" and re.fullmatch(
                r"\{\{(LICENSE_PATH|DOC_URL|SUPPORT_URL|ROADMAP_URL|PREVIEW_IMAGE)\}\}", unquote(url)):
            continue
        target = resolve_path(f, u.path) if u.path else f
        fragment = unquote(u.fragment)
        if target not in paths:
            found = next((p for p in paths if p.casefold() == target.casefold()), "missing")
            errors.append(f"{f}: expected exact path {target!r} from {url!r}, found {found!r}")
        elif fragment and (target not in pages or fragment not in pages[target].anchors):
            errors.append(f"{f}: expected #{fragment} in {target}, found no such anchor")


def template_columns(standard):
    """The approved H2 order lives in the standard, not in this script."""
    required = {}
    name = None
    for t in standard.blocks:
        if t["type"] == "heading":
            found = re.fullmatch(r"4\.\d+ (\S+\.md)：.*", label(t))
            name = found[1].replace("{N}", "1") if found else None
        elif name and t["type"] == "table" and label(t["children"][0]).startswith("必填栏目"):
            required[name] = [label(n["children"][0]) for n in walk([t]) if n["type"] == "table_row"]
        elif name == "DEVLOG.md" and t["type"] == "block_code":
            required[name] = re.findall(r"^## (.+)$", t["raw"], re.M)
    return required


def check_outline(f, page, expected, errors):
    actual = page.titles(2)
    if f == TEMPLATES + "README.md":
        if actual[-1:] == ["⭐ Star History"]:
            actual = actual[:-1]
        extra = ["⚙️ 配置与数据", "🔄 更新与迁移", "⏸️ 暂停、恢复与卸载"]
        expected = expected[:-1] + [item for item in extra if item in actual] + expected[-1:]
    if actual != expected:
        errors.append(f"{f}: expected H2 {expected!r}, got {actual!r}")


def resource_key(path):
    name = path.rstrip("/")
    return name.count("/"), posixpath.basename(name).casefold()


def linked_paths(source, nodes):
    """Only actual link destinations count as routes. Images are checked separately."""
    for node in walk(nodes):
        urls = [node["attrs"]["url"]] if node["type"] == "link" else node.get("hrefs", ())
        for url in urls:
            parts = urlsplit(url)
            if not parts.scheme and not parts.netloc and parts.path:
                yield resolve_path(source, parts.path)


def check_profiles(pages, columns, errors):
    """Cross-check the source tables, never impose their layout on an adopted project."""
    entry = PACKAGE + "SKILL.md"
    prefix = PACKAGE + "references/"
    references = {p for p in pages if p.startswith(prefix)}
    linked = references.intersection(linked_paths(entry, pages[entry].blocks))
    required = {prefix + name + ".md" for name in REFERENCES}
    if references != required or linked != references:
        errors.append(f"{entry}: expected reference set, differences {sorted(required ^ references)}, "
                      f"unlinked {sorted(references - linked)}")

    # The guide is optional in a user project. ADR decisions have a separate outline.
    documents = {p.replace("M1_PLAN.md", "M{N}_PLAN.md") for p in columns} | {"docs/MANUAL.md"}
    tables = [rows for heading, group in pages[STANDARD].tables.items()
              if heading and heading[0] == 2 and heading[1].startswith("3.") for rows in group]
    names = [label(row[0]).strip() for row in tables[0]] if tables else []
    expected = sorted(documents, key=resource_key)
    if names != expected:
        errors.append(f"{STANDARD}: expected section 3 paths {expected}, got {names}")

    profile = pages[PROFILE]
    tables = [rows for group in profile.tables.values() for rows in group]
    count = len(profile.titles(2))
    if count != 6 or len(tables) != 2:
        errors.append(f"{PROFILE}: expected six H2s and two tables, got {count} and {len(tables)}")
    if len(tables) != 2:
        return
    duties, options = tables
    expected = sorted(documents | {"tmp/"}, key=resource_key)
    actual = [label(row[0]).strip() for row in duties]
    if actual != expected:
        errors.append(f"{PROFILE}: expected responsibility paths {expected}, got {actual}")
    # Only the directory must occur in both tables. Other conditions may vary.
    names = [label(row[0]).strip() for row in options]
    subset = [p for p in expected if p in names or p == "tmp/"]
    if names != subset:
        errors.append(f"{PROFILE}: expected conditional paths {subset}, got {names}")
    for name, row in zip(actual, duties):
        targets = linked_paths(PROFILE, [row[-1]])
        templates = {p for p in targets if p.startswith(TEMPLATES)}
        wanted = set() if name == "tmp/" else {TEMPLATES + name.replace("{N}", "1")}
        if templates != wanted:
            errors.append(f"{PROFILE}: {name} expected templates {sorted(wanted)}, got {sorted(templates)}")


ENTRY_HEADING = re.compile(
    r"首次使用|第一次使用|第一次试用|试一次|快速开始|安装和试用|"
    r"\b(?:first use|quick ?start|getting started|install and try it)\b", re.I)


def has_entry_section(page):
    return any(ENTRY_HEADING.search(label(node)) for node in page.blocks if node["type"] == "heading")


def entry_findings(page):
    """Review signals on one Markdown draft. Never follow links or run examples."""
    depth = None
    for block in page.blocks:
        if block["type"] == "heading":
            level = block["attrs"]["level"]
            if depth is None or level <= depth:
                depth = level if ENTRY_HEADING.search(label(block)) else None
        for node in walk([block]):
            kind = node["type"]
            if kind == "link":
                url = urlsplit(node["attrs"]["url"])
                name = label(node).strip()
                if (not url.scheme and not url.netloc and url.path
                        and re.fullmatch(r"[\w.-]+\.(?:py|ps1|sh|js|ts|md|json|toml|yaml|yml)", name, re.I)
                        and name != posixpath.basename(unquote(url.path))):
                    yield "file label differs from local target: " + name
            if depth is None or kind not in ("block_code", "codespan", "text"):
                continue
            for line in node["raw"].splitlines():
                if re.search(r"(?<![\w./])(?:[A-Za-z]:[\\/]|/(?:home|Users)/)[\w.-]+[\\/]", line):
                    yield "machine-specific path in first use"
                if kind != "text" and re.search(
                        r"(?:^|[\s'\x22])(?:\.[\\/])?tests?[\\/](?:verify[_\w.-]*\.py|fixtures[\\/])", line):
                    yield "maintenance example in first use"


def check_command_groups(f, page, errors):
    """Check examples in their own sections. Fences and prose cannot supply a missing command."""
    groups = {k: [] for k in COMMAND_GROUPS if k != "handoff"}
    section = None
    for block in page.blocks:
        # A stand-alone <a> is usually inline HTML inside a paragraph.
        if block["type"] in ("paragraph", "block_html"):
            for node in walk([block]):
                for key in node.get("ids", ()):
                    section = key if key in groups else None
        if section and block["type"] == "list":
            for item in block["children"]:
                body = next(iter(item["children"]), {})
                first = next(iter(body.get("children", ())), {})
                code = first["raw"] if first.get("type") == "codespan" else ""
                if f in GUIDES:
                    prefix, _, code = code.partition(" ")
                    code = code.partition(" ")[0] if prefix == "$swift-cycle" else ""
                groups[section].append(code)
    for key, actual in groups.items():
        expected = [name for name, _ in COMMAND_GROUPS[key]]
        if actual != expected:
            errors.append(f"{f}#{key}: expected commands {expected}, got {actual}")


def check_homepage(f, page, guide, errors):
    """Inspect actual top-level lists, independently of translations and code samples."""
    if not has_entry_section(page):
        errors.append(f"{f}: no recognized first-use heading")
    errors.extend(f"{f}: {finding}" for finding in entry_findings(page))
    passive = []
    for key in ("active", "automatic"):
        where = f"{f}#{key}"
        heading = page.section_nodes.get(key)
        if not heading or heading["attrs"]["level"] != 2:
            errors.append(f"{where}: expected an anchored H2")
            continue
        items = []
        group_sizes = []
        inside = False
        for block in page.blocks:
            if block["type"] == "heading":
                inside = block is heading
            elif inside and block["type"] == "list" and not block["attrs"]["ordered"]:
                group_sizes.append(len(block["children"]))
                items.extend(block["children"])
        count = len(ACTIVE_ROUTES) if key == "active" else PASSIVE_COUNT
        if len(items) != count:
            errors.append(f"{where}: expected {count} entries, got {len(items)}")
            continue
        if key == "active" and group_sizes != [len(g) for g in COMMAND_GROUPS.values()]:
            errors.append(f"{where}: unexpected permission groups {group_sizes}")
        seen = set()
        for i, item in enumerate(items, 1):
            location = f"{where} item {i}"
            first = next(iter(item.get("children", [])), {})
            parts = first.get("children", [])
            if not parts or parts[0]["type"] != "strong":
                errors.append(f"{location}: expected a bold task title")
                continue
            title = label(parts[0]).strip()
            if not title or title in seen:
                errors.append(f"{location}: expected a unique task title, got {title!r}")
            seen.add(title)
            if key == "automatic":
                passive.append(title)
            description = "".join(label(part) for part in parts[1:])
            if not any(c.isalnum() for c in description):
                errors.append(f"{location}: missing description for {title!r}")
            if key == "active":
                command, route = ACTIVE_ROUTES[i - 1]
                expected = guide + "#" + route
                if title != f"$swift-cycle {command}":
                    errors.append(f"{location}: expected $swift-cycle {command}, got {title!r}")
                links = [n["attrs"]["url"] for n in walk([parts[0]]) if n["type"] == "link"]
                if links != [expected]:
                    errors.append(f"{location}: expected {expected}, got {links}")
    return passive


def check_capability_map(root, names, pages, home, passive, errors):
    suffix = "_en" if home == "README.md" else ""
    path = f"docs/images/swift_cycle_capabilities{suffix}.svg"
    for doc in ([home] if suffix else [home, "DESIGN.md"]):
        maps = [n for n in walk(pages[doc].blocks) if n["type"] == "image"
                and "swift_cycle_capabilities" in n["attrs"]["url"]]
        if len(maps) != 1 or maps[0]["attrs"]["url"] != path or RELEASE_SERIES not in label(maps[0]).split():
            errors.append(f"{doc}: expected {RELEASE_SERIES} capability map {path}")
    if path not in names:
        errors.append(f"{path}: missing capability map")
        return
    try:
        svg = ET.fromstring((root / path).read_text("utf-8"))
    except (ET.ParseError, ValueError) as exc:
        errors.append(f"{path}: invalid SVG: {exc}")
        return
    ns = "{http://www.w3.org/2000/svg}"
    if svg.tag != ns + "svg":
        errors.append(f"{path}: expected SVG root")
        return
    for key, token in (("source", str(len(ACTIVE_ROUTES))), ("stable", RELEASE)):
        nodes = svg.findall(f"{ns}text[@id='{key}']")
        if len(nodes) != 1 or token not in (nodes[0].text or "").split():
            errors.append(f"{path}: expected {key} label with {token}")

    commands = [name for name, _ in ACTIVE_ROUTES]
    actions, checks = [], []
    for key in ("setup", "design", "build", "verify", "learn", "handover", "core"):
        group = svg.find(f"{ns}g[@id='{key}']")
        if group is None:
            errors.append(f"{path}: missing module {key}")
            continue
        actions.extend(group.get("data-actions", "").split())
        indices = group.get("data-checks", "").split()
        checks.extend(indices)
        expected = [name for i, name in enumerate(passive, 1) if str(i) in indices]
        if group.findtext(ns + "title") != " · ".join(expected):
            errors.append(f"{path}: {key} checks must match {home}")
        if key != "core":
            for kind in ("action", "check"):
                text = group.findtext(f"{ns}text[@class='{kind}']", "").strip()
                if not text or text in commands or "$swift-cycle" in text:
                    errors.append(f"{path}: {key} missing {kind} description")
    if Counter(actions) != Counter(commands):
        errors.append(f"{path}: active skills must match {home}")
    if Counter(checks) != Counter(map(str, range(1, len(passive) + 1))):
        errors.append(f"{path}: passive checks must match {home}")
    for edge in ("setup-design", "design-build", "build-verify", "repair", "verify-learn",
                 "learn-core", "core-design", "learn-handover", "handover-setup"):
        line = svg.find(f"{ns}g[@id='flow']/{ns}path[@id='{edge}']")
        if line is None or not line.get("d") or not line.get("marker-end"):
            errors.append(f"{path}: missing arrow {edge}")


def navigation(f, page, errors):
    if "⭐ Star History" in page.titles(2) and page.headings[-1] != (2, "⭐ Star History"):
        errors.append(f"{f}: expected Star History last, got {page.headings[-1]}")
    if f in LANDINGS:
        guide = GUIDES[LANDINGS.index(f)]
        passive = check_homepage(f, page, guide, errors)
        for url in (guide, guide + "#active", guide + "#automatic", "tools/README.md", "#active", "#automatic"):
            if url not in page.hrefs:
                errors.append(f"{f}: missing navigation to {url}")
        return passive
    for key in ("automatic", "preview", "roadmap"):
        present = key in page.ids
        link = "#" + key in page.hrefs
        if (present != link or (present and page.sections.get(key, (0,))[0] != 3)
                or (not present and (key == "roadmap" or f in GUIDES))):
            errors.append(f"{f}: expected matching navigation, anchor and H3 for #{key}, "
                          f"got id={present}, link={link}")


def task_signature(f, page, errors):
    result = {}
    for key in GROUPS:
        section = page.sections.get(key)
        tables = page.tables.get(section, [])
        name = f"{f}#{key}"
        if (not section or section[0] != 3 or "#" + key not in page.hrefs
                or len(tables) != 1 or not tables[0]):
            errors.append(f"{name}: expected linked H3 and one populated task table, "
                          f"found {section}, {len(tables)} table(s)")
            continue
        summaries = page.summaries.get(section, [])
        if key == "automatic":
            pattern = r"^(\d+) triggers?\b" if f == GUIDES[0] else r"^展开\s*(\d+)\s*种触发条件"
        else:
            pattern = r"(\d+)\s+prompts?$" if f == GUIDES[0] else r"(\d+)\s*个示例$"
        count = re.search(pattern, summaries[0]) if len(summaries) == 1 else None
        if not count or int(count[1]) != len(tables[0]):
            declared = count[1] if count else "missing or ambiguous"
            errors.append(f"{name}: summary count {declared}, table has {len(tables[0])} rows")
        signatures = []
        seen = set()
        release_rows = []
        for i, row in enumerate(tables[0], 1):
            cells = [label(c).strip() for c in row]
            where = f"{name} row {i}"
            if len(cells) != 2 or not all(cells):
                errors.append(f"{where}: expected task and result, got {cells}")
                continue
            left, right = row
            title = next((label(n) for n in walk([left]) if n["type"] == "strong"), "")
            if not title or title in seen:
                errors.append(f"{where}: expected a unique task, got {title!r}")
            seen.add(title)
            mode = "auto"
            if key != "automatic":
                scope = next((label(n) for n in walk([right]) if n["type"] == "strong"), "")
                mode = SCOPE.get(scope)
                if not mode or not cells[1].removeprefix(scope).strip(" ·"):
                    errors.append(f"{where}: expected read/write boundary and result, got {cells[1]!r}")
                if not any(n["type"] == "codespan" and n["raw"].strip() for n in walk([left])):
                    errors.append(f"{where}: expected a prompt for {title!r}, found none")
            links = tuple(n["attrs"]["url"] for n in walk(row) if n["type"] == "link")
            if title.endswith(" · v1.9.0"):
                release_rows.append((mode, links))
            versions = tuple(re.findall(r"M\d+|v\d+\.\d+\.\d+", title))
            signatures.append((mode, versions, links))
        if key in {"project-setup", "health", "documentation", "automatic"}:
            anchor = "bounded-alignment" if key == "documentation" else "version-impact"
            target = "../" + PACKAGE + "references/governance-boundaries.md#" + anchor
            expected = "auto" if key == "automatic" else "read"
            if not any(mode == expected and target in links for mode, links in release_rows):
                errors.append(f"{name}: missing v1.9.0 route ({expected}, #{anchor})")
        result[key] = (re.findall(r"M\d+", section[1]), signatures)
    return result


def metadata(root, errors):
    f = PACKAGE + "SKILL.md"
    entry = (root / f).read_text("utf-8")
    if len(entry.splitlines()) >= 500:
        errors.append(f"{f}: expected <500 lines, got {len(entry.splitlines())}")
    match = FRONTMATTER.match(entry)
    values = yaml.safe_load(match[1]) if match else None
    if not isinstance(values, dict) or values.get("name") != "swift-cycle" or not (
            isinstance(values.get("description"), str) and values["description"].strip()):
        errors.append(f"{f}: expected swift-cycle and a nonempty description in the frontmatter")
    f = PACKAGE + "agents/openai.yaml"
    host = yaml.safe_load((root / f).read_text("utf-8"))
    if not isinstance(host, dict):
        errors.append(f"{f}: expected a YAML mapping, got {type(host).__name__}")
        return
    policy = host.get("policy")
    if not isinstance(policy, dict) or policy.get("allow_implicit_invocation") is not False:
        errors.append(f"{f}: expected boolean false for allow_implicit_invocation, got {policy!r}")
    for field in ("display_name", "short_description", "default_prompt"):
        ui = host.get("interface")
        value = ui.get(field) if isinstance(ui, dict) else None
        if not isinstance(value, str) or not value.strip():
            errors.append(f"{f}: expected nonempty string for {field}, got {value!r}")


def check_git(root, errors):
    def git(*args, codes=(0,)):
        proc = subprocess.run(["git", "--no-optional-locks", *args], cwd=root, capture_output=True)
        if proc.returncode not in codes:
            raise ValueError(f"git {args[0]}: {proc.stderr.decode('utf-8', 'replace').strip()}")
        return proc.stdout.decode("utf-8").splitlines()

    if not (root / ".git").exists():
        return "N/A (no .git)"
    if not shutil.which("git"):
        raise FileNotFoundError(2, "git not found", "git")
    if Path(git("rev-parse", "--show-toplevel")[0]).resolve() != root:
        raise ValueError("unexpected Git root")
    local = ["DEVLOG.md", "METHODOLOGY.md", "tmp/"]
    records = ["TODO.md", *local]
    tracked = git("ls-files", "--", *records)
    ignored = git("check-ignore", "--no-index", "--", *records, codes=(0, 1))
    if tracked != ["TODO.md"] or ignored != local:
        errors.append(f"Git: expected tracked TODO.md and ignored {local}, got tracked {tracked}, ignored {ignored}")
    return "checked"


def check_design_tree(page, names, errors):
    """Check maintained inventories only, not template examples or prose."""
    trees = [b["raw"] for b in page.blocks if b["type"] == "block_code"
             and b["raw"].startswith("skill_swift_cycle/\n")]
    if len(trees) != 1:
        errors.append("DESIGN.md: expected one repository tree")
        return
    parents = []
    listed = Counter()
    for line in trees[0].splitlines():
        row = re.fullmatch(r"((?:│   |    )*)[├└]── (.+)", line)
        if not row:
            continue
        depth = len(row[1]) // 4
        del parents[depth:]
        name = re.split(r"\s+#", row[2], maxsplit=1)[0].rstrip()
        if depth != len(parents):
            errors.append(f"DESIGN.md: missing parent for {name}")
            continue
        if name.endswith("/"):
            parents.append(name[:-1])
        else:
            listed[("/".join(parents), name)] += 1
    for folder, pattern in (("docs", r"MANUAL(?:\.zh-CN)?\.md"),
                            ("docs/milestones", r"M[1-9]\d*_PLAN\.md"),
                            ("tools", r"[^/]+\.py"),
                            ("tests", r"[^/]+\.(?:py|mjs)"),
                            (PACKAGE + "scripts", r"[^/]+\.mjs")):
        expected = Counter(Path(n).name for n in names
                           if Path(n).parent.as_posix() == folder
                           and re.fullmatch(pattern, Path(n).name))
        actual = Counter({name: count for (parent, name), count in listed.items()
                          if parent == folder and re.fullmatch(pattern, name)})
        if expected != actual:
            errors.append(f"DESIGN.md: {folder} missing {sorted(expected - actual)}, "
                          f"extra or repeated {sorted(actual - expected)}")


def plan_routes(page):
    guide = page.tables.get((2, "设计文档导读"), [])
    return set(linked_paths("DESIGN.md", [cell for table in guide for row in table for cell in row]))


def compare_documents(before, after):
    """Index both snapshots once. Check only changed documents and direct inbound links."""
    changed = {f for f in before.keys() | after.keys()
               if f not in before or f not in after or before[f] != after[f]}
    plans = "docs/milestones/"
    indexes = ("DESIGN.md", "docs/ROADMAP.md")
    affected = {f for f in changed if f.lower().endswith(".md")}
    cache = {}
    snapshots = []
    for fileset in (before, after):
        paths = set(fileset) | {p.as_posix() for f in fileset for p in Path(f).parents}
        pages = {}
        for f, text in fileset.items():
            if text is None or not changed:
                continue  # Non-Markdown asset: only existence matters.
            if (f, text) not in cache:
                cache[f, text] = Page(FRONTMATTER.sub("", text) if f == PACKAGE + "SKILL.md" else text)
            pages[f] = cache[f, text]
        snapshots.append((paths, pages))
    targets = changed | (snapshots[0][0] ^ snapshots[1][0])
    for (f, _), page in cache.items():
        for url in page.links:
            part = urlsplit(url)
            if not part.scheme and not part.netloc and part.path and resolve_path(f, part.path) in targets:
                affected.add(f)
                break
        if f.startswith(plans) and changed.intersection(indexes):
            affected.add(f)

    def findings(paths, pages):
        errors = []
        for f in sorted(affected.intersection(pages)):
            page = pages[f]
            check_links(f, page, pages, paths, errors)
            if f.startswith(plans):
                match = re.fullmatch(r"docs/milestones/(M[1-9][0-9]*)_PLAN\.md", f)
                if not match:
                    errors.append(f"{f}: expected M<number>_PLAN.md")
                elif not page.titles(1) or page.titles(1)[0].split()[:1] != [match[1]]:
                    errors.append(f"{f}: expected H1 starting with {match[1]}")
        selected = {f for f in affected.intersection(pages) if f.startswith(plans)}
        if selected:
            design, road = indexes
            for index, routes in ((design, plan_routes(pages[design]) if design in pages else set()),
                                  (road, set(linked_paths(road, pages[road].blocks)) if road in pages else set())):
                errors.extend(f"{index}: missing plan route {f}" for f in sorted(selected - routes))
        return Counter(errors)

    old, new = (findings(*pair) for pair in snapshots)
    for f in (*LANDINGS, *indexes, "TODO.md", PACKAGE + "SKILL.md"):
        if f in before and f not in after:
            new[f"{f}: required entry removed"] += 1
    review = 0
    if "TODO.md" in changed:
        pending, current = (pending_text(s.get("TODO.md", ""))[0] for s in (before, after))
        review = (pending - current).total()
    return dict(status="block" if new - old else "warn" if review else "pass",
                changed=sorted(changed), checked=sorted(affected), review_count=review,
                added=new - old, existing=new & old, removed=old - new)


def change_report(root, base, target):
    """Read Git objects as data. Never check out or run a candidate."""
    def git(*args, data=None):
        result = subprocess.run(["git", "--no-optional-locks", "--no-replace-objects", "--no-lazy-fetch", *args],
                                cwd=root, input=data, capture_output=True)
        if args[0] == "merge-base" and result.returncode == 1:
            raise ValueError("baseline is not a known ancestor of the candidate; check commit order and history depth")
        if result.returncode:
            raise ValueError(f"git {args[0]} failed: {result.stderr.decode('utf-8', 'replace').strip()}")
        return result.stdout

    def resolve(ref):
        if not re.fullmatch(r"(?:HEAD|[0-9a-fA-F]{7,64})(?:[~^][0-9]+)*", ref):
            raise ValueError("expected HEAD or a commit ID, optionally followed by ~N or ^N")
        return git("rev-parse", "--verify", "--end-of-options", ref + "^{commit}").decode().strip()

    def in_scope(path):
        if "/" not in path:
            return path not in ("DEVLOG.md", "METHODOLOGY.md", ".git")
        return path.partition("/")[0] in ("skills", "tests", "tools", "docs")

    def decode(raw):
        if b"\0" in raw:
            raise ValueError("binary Markdown")
        return raw.decode("utf-8").replace("\r\n", "\n")

    def committed(commit):
        from io import BytesIO
        names, ids = {}, {}
        for row in git("ls-tree", "-rz", commit).split(b"\0"):
            if not row:
                continue
            meta, raw = row.split(b"\t", 1)
            path = raw.decode("utf-8")
            if not in_scope(path):
                continue
            if not meta.startswith(b"100"):
                raise ValueError(f"unsupported Git entry: {path}")
            names[path] = None
            if path.lower().endswith(".md"):
                ids[path] = meta.split()[2]
        stream = BytesIO(git("cat-file", "--batch", data=b"".join(oid + b"\n" for oid in ids.values())))
        for path, oid in ids.items():
            found, kind, size = stream.readline().split()
            if found != oid or kind != b"blob":
                raise ValueError(f"missing blob: {path}")
            names[path] = decode(stream.read(int(size)))
            if stream.read(1) != b"\n":
                raise ValueError(f"incomplete blob: {path}")
        return names

    def working():
        if git("ls-files", "-u", "-z"):
            raise ValueError("unmerged index")
        names = {}
        for path in root.iterdir():
            if path.name in ("docs", "tools", "tests", "skills"):
                names.update(dict.fromkeys(files(root, path.name)))
            elif in_scope(path.name) and path.is_file() and not redirected(path):
                names[path.name] = None
        listed = git("ls-files", "--cached", "--others", "--exclude-standard", "-z")
        allowed = set(listed.decode("utf-8").split("\0"))
        names = {path: None for path in names if path in allowed}
        for path in names:
            if path.lower().endswith(".md"):
                names[path] = decode((root / path).read_bytes())
        return names

    if Path(git("rev-parse", "--show-toplevel").decode().strip()).resolve() != root:
        raise ValueError("expected the Git root")
    start, end = resolve(base), resolve(target if target is not None else "HEAD")
    git("merge-base", "--is-ancestor", start, end)
    old = committed(start)
    if not {"TODO.md", "DESIGN.md", "docs/ROADMAP.md", PACKAGE + "SKILL.md"} <= old.keys():
        raise ValueError("not a Swift Cycle baseline")
    new = committed(end) if target is not None else working()
    return dict(base=start, candidate=end if target is not None else "worktree", **compare_documents(old, new))


def check(root, baseline=None):
    errors = []
    skill = manifest(root)
    modules = {"scripts/api.mjs", "scripts/api-usage.mjs",
               "scripts/strict-json.mjs", "scripts/verify.mjs", "scripts/verify-local-project.mjs"}
    runtime = {p for p in skill if p.startswith("scripts/") or
               (p != "agents/openai.yaml" and not p.endswith(".md"))}
    if runtime != modules:
        errors.append(f"{PACKAGE}unexpected runtime inventory: {sorted(runtime ^ modules)}")
    if baseline is not None:
        for path in sorted(skill.keys() | baseline.keys()):
            if baseline.get(path) != skill.get(path):
                errors.append(f"{PACKAGE}{path}: expected {baseline.get(path, 'absent')}, "
                              f"got {skill.get(path, 'absent')}")
    names = {p.name for p in root.iterdir() if not redirected(p) and p.is_file()
             and p.name not in ("DEVLOG.md", "METHODOLOGY.md")}
    for tree in ("docs", "tools", "tests", "skills"):
        names.update(files(root, tree))
    required = {*LANDINGS, *GUIDES, STANDARD, PROFILE, "AGENTS.md", "TODO.md", "DESIGN.md", "docs/ROADMAP.md",
                PACKAGE + "SKILL.md", PACKAGE + "agents/openai.yaml"}
    missing = required - names
    if missing:
        errors.append(f"expected repository paths with exact case, missing {sorted(missing)}")
        return errors, "incomplete tree"
    metadata(root, errors)
    paths = names | {str(p.as_posix()) for f in names for p in Path(f).parents}
    pages = {}
    for f in sorted(names):
        if f.lower().endswith(".md"):
            text = (root / f).read_text("utf-8")
            pages[f] = Page(FRONTMATTER.sub("", text) if f == PACKAGE + "SKILL.md" else text)
    for f, page in pages.items():
        check_links(f, page, pages, paths, errors)
        for key, n in Counter(page.ids).items():
            if n > 1:
                errors.append(f"{f}: expected a unique #{key}, got {n}")
        if len(page.titles(1)) != 1:
            errors.append(f"{f}: expected one H1, got {page.titles(1)}")
        previous = 0
        for level, title in page.headings:
            if level > previous + 1:
                errors.append(f"{f}: expected at most H{previous + 1}, got H{level} {title}")
            previous = level
        if f == PACKAGE + "SKILL.md" or f in GUIDES:
            check_command_groups(f, page, errors)
        if f in LANDINGS or f in GUIDES or f == TEMPLATES + "README.md":
            passive = navigation(f, page, errors)
            if f in LANDINGS:
                check_capability_map(root, names, pages, f, passive, errors)
    check_design_tree(pages["DESIGN.md"], names, errors)
    # A valid link elsewhere does not make a plan accessible from the reading guide.
    routes = plan_routes(pages["DESIGN.md"])

    plans = {f for f in pages if f.startswith("docs/milestones/")}
    if plans - routes:
        errors.append(f"DESIGN.md: missing plan routes in reading guide {sorted(plans - routes)}")
    columns = template_columns(pages[STANDARD])
    if len(columns) != 10 or not all(columns.values()):
        errors.append(f"{STANDARD}: expected ten nonempty core outlines, got {list(columns)}")
    check_profiles(pages, columns, errors)
    for key, expected in columns.items():
        f = TEMPLATES + key
        if f not in pages:
            errors.append(f"{STANDARD}: expected {f}, missing")
        else:
            check_outline(f, pages[f], expected, errors)
    for f in pages:
        if f in ("DESIGN.md", "TODO.md", "docs/ROADMAP.md"):
            check_outline(f, pages[f], columns.get(f, []), errors)
        if f.startswith("docs/milestones/"):
            if not re.fullmatch(r"docs/milestones/M[1-9]\d*_PLAN\.md", f):
                errors.append(f"expected M{{N}}_PLAN.md (positive integer), got {f}")
            else:
                check_outline(f, pages[f], columns.get("docs/milestones/M1_PLAN.md", []), errors)
    en, zh = (task_signature(f, pages[f], errors) for f in GUIDES)
    for key in GROUPS:
        if key not in en or key not in zh:
            continue
        en_version, en_rows = en[key]
        zh_version, zh_rows = zh[key]
        name = f"{GUIDES[1]}#{key}"
        if en_version != zh_version or len(en_rows) != len(zh_rows):
            errors.append(f"{name}: {GUIDES[0]} has {en_version}, {len(en_rows)} rows, "
                          f"got {zh_version}, {len(zh_rows)} rows")
        for i, (a, b) in enumerate(zip(en_rows, zh_rows), 1):
            if a != b:
                errors.append(f"{name} row {i}: expected {GUIDES[0]} signature {a}, got {b}")
    git = check_git(root, errors)
    summary = (f"{len(pages)} Markdown files, {len(skill)} package files, {len(columns)} outlines, "
               f"{sum(len(t[1]) for t in en.values())} guide rows, Git {git}")
    return errors, summary


TASKS = mistune.create_markdown(renderer="ast", plugins=["table", "strikethrough", "task_lists"])


def body_text(node, *, allow_quotes=False):
    """Read active Markdown content. A new TODO may put its next action in a quote."""
    hidden = []

    def inline(token):
        kind = token["type"]
        if kind in ("strikethrough", "image", "table_head", "heading"):
            return ""
        if kind == "block_quote" and not allow_quotes:
            return ""
        if kind == "inline_html":
            # Mistune emits separate opening and closing tokens around the deleted text.
            raw = token["raw"]
            tag = re.match(r"<(/?)(del|s|strike|blockquote)(?=[\s>/])", raw, re.I)
            if tag and not raw.endswith("/>"):
                name = tag[2].lower()
                if not tag[1]:
                    hidden.append(name)
                elif hidden and hidden[-1] == name:
                    hidden.pop()
            return ""
        if kind in ("text", "codespan"):
            return "" if hidden else token["raw"]
        if kind in ("linebreak", "softbreak"):
            return "" if hidden else " "
        return "".join(inline(child) for child in token.get("children", ()))

    return inline(node)


def pending_text(text, *, checked=None):
    """Count open task labels. Keep visible prose separately for explicitly named items."""
    tasks, lines = Counter(), []

    def visit(nodes):
        for node in nodes:
            kind, children = node["type"], node.get("children", ())
            if kind == "task_list_item":
                parts = [n for n in children if n["type"] != "list"]
                if not node["attrs"]["checked"]:
                    title = " ".join(" ".join(body_text(n) for n in parts).split())
                    if title:
                        tasks[title] += 1
                    visit(parts)
                elif checked is not None:
                    title = " ".join(" ".join(body_text(n) for n in parts).split())
                    if title:
                        checked[title] += 1
                visit(n for n in children if n["type"] == "list")
            elif kind in ("paragraph", "block_text", "table_cell"):
                lines.append(" ".join(body_text(node).split()))
            elif kind in ("list", "list_item", "table", "table_body", "table_row"):
                visit(children)

    visit(TASKS(text))
    return tasks, lines


def _entry(pages, override, default, unknown):
    if override is not None:
        if override in pages:
            return override
        unknown.add(default)
        return None
    hits = [p for p in pages if posixpath.basename(p).casefold() == default.casefold()]
    if len(hits) > 1:
        unknown.add(default)
    elif hits:
        return hits[0]
    return None


def _routes(pages, start, plans, unknown):
    """Shortest navigation depth, ignoring images, invalid fragments and external URLs."""
    depth = {start: 0}
    queue = [start]
    for source in queue:
        for href in pages[source].hrefs:
            try:
                link = urlsplit(href)
                if link.netloc:
                    # Mistune percent-encodes brackets in authority components.
                    urlsplit("//" + unquote(link.netloc))
            except ValueError:
                unknown.add(source)
                continue
            if link.scheme or link.netloc or not link.path:
                continue
            dest = resolve_path(source, link.path)
            if dest not in pages or dest in depth:
                continue
            if link.fragment and unquote(link.fragment) not in pages[dest].anchors:
                continue
            depth[dest] = depth[source] + 1
            queue.append(dest)
    return {p: depth.get(p) for p in sorted(plans)}


def _task_delta(before, after, unknown, impact, work):
    old_done, done = Counter(), Counter()
    old = pending_text(before, checked=old_done)[0]
    work["task_bytes"] = len(before.encode())
    if impact and before == after:
        if not (old or old_done):
            unknown.add("task-format")
        return {}
    new = pending_text(after, checked=done)[0]
    work["task_bytes"] += len(after.encode())
    if not (old or new or old_done or done):
        unknown.add("task-format")
    lost, gained = old - new, new - old
    closed = lost & (done - old_done)

    def ids(labels):
        return Counter(m[0] for s in labels.elements()
                       if (m := re.match(r"[A-Z]+-?\d+(?=\s|[:：])", s)))

    # Only a unique stable identifier supports a rewrite hint. Never guess from similarity.
    changed = 0
    old_ids, new_ids = ids(old + old_done), ids(new + done)
    for key, count in (ids(lost - closed) & ids(gained)).items():
        if old_ids[key] == new_ids[key] == 1:
            changed += count
    counts = dict(checked=closed.total(), rewritten=changed,
                  missing=lost.total() - closed.total() - changed)
    return {k: v for k, v in counts.items() if v}


def _status_signals(pages, committed, changed, impact):
    claims, stale = {}, set()
    # A changed confirmation can conflict with an unchanged page. Expand only then.
    for path in sorted(pages, key=lambda p: p not in changed):
        if impact and path not in changed and not claims:
            break
        page = pages[path]
        for node in page.blocks:
            if node["type"] not in ("paragraph", "list", "table"):
                continue
            for part in walk([node]):
                if part["type"] not in ("paragraph", "block_text", "table_cell"):
                    continue
                text = body_text(part).strip()
                if any(t["type"] == "codespan" and t["raw"].strip() == text for t in walk([part])):
                    continue
                if committed and re.match(r"^(当前修订|本次修订|当前版本)未提交(?=$|[，。、；,.;\s])", text):
                    stale.add(path)
                match = re.match(r"^([A-Z]+-?\d+)\s*[:：]?\s*(已确认|等待确认|待确认)(?=$|[，。、；,.;\s])", text)
                if match:
                    claims.setdefault(match[1], {}).setdefault(match[2] == "已确认", set()).add(path)
    return stale, {key: sorted(states[True] | states[False])
                   for key, states in claims.items()
                   if len(states) == 2 and changed.intersection(states[True] | states[False])}


def _review_scopes(pages, criteria, issues, unknown):
    """Scope labels are supplied by the reviewer. Existence never certifies the evidence."""
    gaps = []
    if not isinstance(criteria, dict) or not criteria or not all(
            isinstance(k, str) and k.strip() for k in criteria):
        unknown.add("criteria")
        return gaps
    for key, row in criteria.items():
        if not isinstance(row, dict) or not isinstance(row.get("source"), str) or row["source"] not in pages:
            unknown.add(key)
            continue
        required, claimed, evidence = (row.get(k) for k in ("required", "claimed", "evidence"))
        if not required or not isinstance(evidence, dict) or not all(
                isinstance(group, list) and all(isinstance(s, str) and s.strip() for s in group)
                for group in (required, claimed)):
            unknown.add(key)
            continue
        version, verified = row.get("version"), row.get("verified", {})
        if not isinstance(verified, dict) or (("version" in row or verified) and
                                              (not isinstance(version, str) or not version.strip())):
            unknown.add(key)
            continue
        for scope in sorted(set(required) | set(claimed)):
            item = f"{key}/{scope}"
            if scope in claimed and scope not in required:
                issues.add(("outside-scope", item))
            if scope not in evidence:
                gaps.append(item)
                if scope in claimed:
                    issues.add(("unsupported-claim", item))
                continue
            ref = evidence[scope]
            if not isinstance(ref, str):
                unknown.add(item)
                continue
            name, _, anchor = ref.partition("#")
            if name not in pages or not anchor or anchor not in pages[name].anchors:
                unknown.add(item)
            elif version:
                actual = verified.get(scope)
                if not isinstance(actual, str) or not actual.strip():
                    unknown.add(item)
                elif actual != version:
                    issues.add(("version-mismatch", item))
    return sorted(gaps)


class _ReviewPages(Mapping):
    """Parse only accessed pages. The cache lives for one comparison."""
    def __init__(self, snapshot, cache, work):
        self.docs = {p: t for p, t in snapshot.items() if p.lower().endswith(".md") and isinstance(t, str)}
        self.cache = cache
        self.work = work

    def __iter__(self):
        return iter(self.docs)

    def __len__(self):
        return len(self.docs)

    def __contains__(self, path):
        return path in self.docs

    def __getitem__(self, path):
        text = self.docs[path]
        key = (path, text)
        if key not in self.cache:
            self.cache[key] = Page(text)
            self.work["pages"] += 1
            self.work["page_bytes"] += len(text.encode())
        return self.cache[key]


def review_summary(report):
    """Compact projection for a reviewer. Keep every warning and evidence gap."""
    compact = {k: v for k, v in report.items() if k not in ("routes", "work") and v}
    compact["route_count"] = len(report["routes"])
    compact["unreachable_count"] = sum(d is None for d in report["routes"].values())
    return compact


def review_cost(report, *, tokenizer=None):
    """Measure the two JSON payloads, never infer usage from bytes or parser work."""
    full = {k: v for k, v in report.items() if k != "work"}
    result = {}
    for key, value in (("full", full), ("summary", review_summary(report))):
        payload = json.dumps(value, ensure_ascii=False, separators=(",", ":"))
        tokens = None
        if tokenizer is not None:
            tokens = tokenizer(payload)
            if type(tokens) is not int or tokens < 0:
                raise ValueError("expected a non-negative offline token count")
        result[key] = dict(utf8_bytes=len(payload.encode()), offline_tokens=tokens)
    return result


def review_snapshot(before, after, *, ledger=None, index=None, plans=None, committed=False,
                    criteria=None, impact=False):
    """Isolated review of two in-memory Markdown mappings. No I/O or CI enforcement."""
    unknown, issues = set(), set()
    skipped = []
    if criteria is None:
        skipped.append("acceptance")
    if not committed:
        skipped.append("commit-claim")
    for snapshot in (before, after):
        unknown.update(p for p, text in snapshot.items() if p.lower().endswith(".md")
                       and (not isinstance(text, str) or not text.strip()))
    work = dict(pages=0, page_bytes=0, task_bytes=0)
    old = _ReviewPages(before, {}, work)
    new = _ReviewPages(after, old.cache if impact else {}, work)
    if not impact:
        for pages in (old, new):
            for path in pages:
                pages[path]
    changed = {p for p in new if before.get(p) != after[p]}
    if not new:
        unknown.add("documents")

    def plan_paths(pages):
        return {p for p in pages if re.fullmatch(r"M[1-9]\d*_PLAN\.md", posixpath.basename(p))}

    def design_paths(pages):
        return {p for p in pages if posixpath.basename(p).lower() in ("prd.md", "design.md", "blueprint.md")}

    def navigation_start(pages):
        start = _entry(pages, index, "ROADMAP.md", unknown)
        if not start and index is None and "ROADMAP.md" not in unknown:
            return _entry(pages, None, "README.md", unknown)
        return start

    selected = set(plans) if plans is not None else plan_paths(new)
    if plans is None:
        issues.update(("plan-removed", p) for p in plan_paths(old) - after.keys())

    design = design_paths(new)
    if design_paths(old) - after.keys():
        issues.add(("entry-change", "design"))
    profile = "milestones" if selected else "design" if design else "minimal"
    routes = {}
    if selected:
        unknown.update(selected - new.keys())
        start = navigation_start(new)
        if not start:
            unknown.add("navigation")
        else:
            routes = _routes(new, start, selected & new.keys(), unknown)
            shared = selected & old.keys()
            prior_start = navigation_start(old) if shared else None
            previous = _routes(old, prior_start, shared, unknown) if prior_start else {}
            if shared and not prior_start:
                unknown.add("navigation-baseline")
            issues.update(("unreachable", p) for p, depth in routes.items()
                          if depth is None and (p not in shared or previous.get(p) is not None))

    else:
        skipped.append("navigation")

    current = _entry(new, ledger, "TODO.md", unknown)
    prior = _entry(old, ledger, "TODO.md", unknown) if ledger is None or ledger in old else None
    tasks = {}
    if prior and current:
        tasks = _task_delta(before[prior], after[current], unknown, impact, work)
    elif prior or current:
        unknown.add("task-baseline")
    elif "TODO.md" not in unknown:
        skipped.append("tasks")

    stale, conflicts = _status_signals(new, committed, changed, impact)
    issues.update(("commit-claim", p) for p in stale & changed)
    issues.update(("status-conflict", key) for key in conflicts)
    gaps = [] if criteria is None else _review_scopes(new, criteria, issues, unknown)
    status = "unverified" if unknown else "review" if issues or tasks or gaps else "pass"
    return dict(work=work, status=status, profile=profile, ledger=current, routes=routes, tasks=tasks,
                skipped=skipped, conflicts=conflicts, issues=sorted(issues), gaps=gaps,
                unverified=sorted(unknown))


def todo_changes(before, after, keep=()):
    """Return review candidates, never infer completion or authorization from wording."""
    old, prior = pending_text(before)
    new, current = pending_text(after)
    if not (old or keep):
        raise ValueError("No open checkboxes in the earlier TODO. Specify --keep-open for prose.")
    review = [f"TODO.md: review {count} changed or removed open task(s): {title}"
              for title, count in (old - new).items()]
    for item in dict.fromkeys(keep):
        phrase = " ".join(item.split())
        count = sum(line.count(phrase) for line in prior)
        if not phrase or not count:
            raise ValueError(f"Expected a visible phrase in the earlier TODO: {item!r}")
        if sum(line.count(phrase) for line in current) < count:
            review.append(f"TODO.md: review missing or changed text: {phrase}")
    return review


def run_receipt(run_id, argv, program_sha256, exit_code, stdout, stderr):
    """Bind an invocation to program and stream bytes. Hash the fields before adding the receipt hash."""
    if not run_id.strip() or not re.fullmatch("[a-f0-9]{64}", program_sha256):
        raise ValueError("Expected a run identifier and a program SHA-256")
    payload = dict(run_id=run_id, argv=list(argv), program_sha256=program_sha256, exit=exit_code,
                   stdout=stdout.decode("utf-8"), stderr=stderr.decode("utf-8"),
                   stdout_sha256=hashlib.sha256(stdout).hexdigest(), stderr_sha256=hashlib.sha256(stderr).hexdigest())
    encoded = json.dumps(payload, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return {**payload, "receipt_sha256": hashlib.sha256(encoded).hexdigest()}


def read_receipt(text):
    """Only one trusted JSON object. A repeated key must not silently replace the original."""
    def unique(pairs):
        result = dict(pairs)
        if len(result) != len(pairs):
            raise ValueError("Duplicate receipt field")
        return result

    return json.loads(text, object_pairs_hook=unique)


def prepare_evidence(receipt, note):
    """Build the proposed update from an original run_receipt, without writing to the project."""
    if not isinstance(receipt, dict):
        raise ValueError("Expected one original receipt")
    run, argv, status = (receipt.get(k) for k in ("run_id", "argv", "exit"))
    if (not isinstance(run, str) or not re.fullmatch(r"[a-zA-Z0-9_.:-]+", run)
            or run.lower() in ("null", "undefined") or type(status) is not int
            or not isinstance(argv, list) or not argv or not all(isinstance(v, str) for v in argv)
            or not argv[0].strip() or not all(isinstance(receipt.get(k), str)
                                             for k in ("program_sha256", "stdout", "stderr"))):
        raise ValueError("Missing or invalid receipt fields")
    expected = run_receipt(run, argv, receipt["program_sha256"], status,
                           receipt["stdout"].encode("utf-8"), receipt["stderr"].encode("utf-8"))
    if receipt != expected:
        raise ValueError("Receipt or stream digest mismatch; check the original run")
    if not note.strip() or re.search(r"(?ai)\x00|\b(?:undefined|null)\b|\{\{|\$\{|[a-f0-9]{64}", note):
        raise ValueError("Supply a result note without placeholders or hand-copied digests")
    keys = ("run_id", "exit", "program_sha256", "stdout_sha256", "stderr_sha256", "receipt_sha256")
    # Only field names use ASCII word boundaries. Separators can contain Unicode spaces.
    field = rf"(?ai:\b(?:{'|'.join(keys)}))"
    if re.search(field + r"""[`'"*_”’]*\s*[:=：＝]""", note):
        raise ValueError("Leave generated run fields out of the result note")
    return note.rstrip() + "\n\n" + " ".join(f"`{k}={expected[k]}`" for k in keys) + "\n"


def check_new_todo(text, root):
    """Only for a new Chinese TODO draft. Do not impose this outline on an existing ledger."""
    expected = template_columns(Page((root / STANDARD).read_text("utf-8"))).get("TODO.md")
    if not expected or "\x00" in text or re.search(r"\{\{.+?\}\}", text):
        raise ValueError("Missing TODO outline or unfilled template fields")
    headings, sections, depth = [], [], 0
    for node in TASKS(text):
        if node["type"] == "heading":
            level = node["attrs"]["level"]
            if level > depth + 1:
                raise ValueError("New TODO: skipped a heading level")
            depth = level
            if level <= 2:
                headings.append((level, label(node).strip()))
            if level == 2:
                sections.append(False)
        elif sections and node["type"] in ("paragraph", "list", "table", "block_quote"):
            sections[-1] |= any(c.isalnum() for c in body_text(node, allow_quotes=True))
    if (not headings or headings[0][0] != 1 or not headings[0][1]
            or headings[1:] != [(2, title) for title in expected]):
        raise ValueError(f"New TODO: expected one title and these H2 headings in order: {expected!r}")
    for name, present in zip(expected, sections):
        if not present:
            raise ValueError(f"New TODO: empty section {name!r}")


def check_skill_read(source, outputs):
    """Compare one trusted entry with ordered, unwrapped tool returns. Report counts only."""
    source = source.replace("\r\n", "\n")
    match = FRONTMATTER.match(source)
    meta = yaml.safe_load(match[1]) if match else None
    if not isinstance(meta, dict) or meta.get("name") != "swift-cycle" or not source[match.end():].strip():
        return 2, "UNKNOWN: expected a complete trusted Swift Cycle entry"
    if not outputs or any(not part for part in outputs):
        return 2, "UNKNOWN: missing return text"
    expected = source.splitlines()
    pos = 0
    for part in outputs:
        for line in part.splitlines():
            if pos >= len(expected) or line != expected[pos]:
                return 1, f"MISMATCH: first difference at line {pos + 1}, matched {pos}/{len(expected)}"
            pos += 1
    if pos != len(expected):
        return 1, f"PARTIAL: matched {pos}/{len(expected)}, resume at line {pos + 1}"
    return 0, f"COMPLETE: matched {pos} lines of returned text only"


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--root", type=Path, default=ROOT)
    mode = cli.add_mutually_exclusive_group()
    mode.add_argument("--changes-from", metavar="BASE", help="compare Markdown with a trusted Git commit")
    cli.add_argument("--to", metavar="COMMIT", help="compare a committed candidate instead of the working tree")
    mode.add_argument("--baseline", type=Path, help="compare package paths and SHA-256 with a trusted JSON manifest")
    mode.add_argument("--print-manifest", action="store_true", help="print the package manifest only")
    mode.add_argument("--prepare-evidence", nargs=2, type=Path, metavar=("RECEIPT", "NOTE"),
                      help="render an update from one trusted receipt JSON and a result note, without writing")
    mode.add_argument("--new-todo", type=Path, help="check only a new Chinese TODO draft before creation")
    mode.add_argument("--check-entry", type=Path, help="screen one trusted Markdown draft for onboarding risks")
    mode.add_argument("--check-skill-read", nargs="+", type=Path, metavar="FILE",
                      help="compare trusted SKILL.md with ordered raw response files")
    cli.add_argument("--quick-validator", type=Path, help="path to the official quick_validate.py")
    cli.add_argument("--show-receipt", action="store_true", help="print the quick validator's run receipt as JSON")
    cli.add_argument("--todo-before", type=Path, help="review open tasks against an earlier TODO.md snapshot")
    cli.add_argument("--keep-open", action="append", default=[], help="visible pending text to retain (repeatable)")
    args = cli.parse_args()
    if args.show_receipt and not args.quick_validator:
        cli.error("--show-receipt requires --quick-validator")
    if args.keep_open and not args.todo_before:
        cli.error("--keep-open requires --todo-before")
    if sys.version_info < (3, 12):
        print("TOOL: Python 3.12+ required", file=sys.stderr)
        return 2
    root = args.root.resolve()
    if args.to is not None and args.changes_from is None:
        cli.error("--to requires --changes-from")
    if args.changes_from is not None:
        if args.quick_validator or args.todo_before:
            cli.error("Run the full repository check separately")
        try:
            report = change_report(root, args.changes_from, args.to)
        except (OSError, ValueError, RecursionError) as exc:
            print(json.dumps(dict(status="unverified", reason=str(exc))))
            return 2
        print(json.dumps(report, sort_keys=True))
        return int(report["status"] == "block")
    try:
        if (args.print_manifest or args.prepare_evidence or args.new_todo or args.check_entry or args.check_skill_read) and (
                args.quick_validator or args.todo_before):
            cli.error("Output and draft modes cannot run repository checks")
        if args.check_skill_read:
            entry, *parts = args.check_skill_read
            if any(path.samefile(entry) for path in parts):
                cli.error("The reference cannot serve as its own return")
            code, message = check_skill_read(entry.read_text("utf-8-sig"),
                                             [part.read_text("utf-8-sig") for part in parts])
            print(message)
            return code
        if args.check_entry:
            page = Page(args.check_entry.read_text("utf-8-sig"))
            findings = Counter(entry_findings(page))
            for finding, count in findings.items():
                print(f"REVIEW ({count}): {finding}", file=sys.stderr)
            if not has_entry_section(page):
                print("NOT CHECKED: no recognized first-use heading", file=sys.stderr)
                return 2
            if not findings:
                print("No entry signals. Verify the actual user task and version separately.")
            return int(bool(findings))
        if args.prepare_evidence:
            source, note = args.prepare_evidence
            proof = read_receipt(source.read_text("utf-8-sig"))
            print(prepare_evidence(proof, note.read_text("utf-8-sig")), end="")
            return 0
        if args.new_todo:
            check_new_todo(args.new_todo.read_text("utf-8-sig"), root)
            print("OK (new TODO outline only): section content still needs review")
            return 0
        if args.print_manifest:
            print(json.dumps(manifest(root), ensure_ascii=False, sort_keys=True, indent=2))
            return 0
        if args.quick_validator and not args.quick_validator.is_file():
            print(f"TOOL: missing validator {args.quick_validator}", file=sys.stderr)
            return 2
        baseline = None
        if args.baseline:
            baseline = json.loads(args.baseline.read_text("utf-8-sig"))
            if not isinstance(baseline, dict) or not baseline or not all(
                    isinstance(v, str) and re.fullmatch("[0-9a-f]{64}", v) for v in baseline.values()):
                raise ValueError(f"{args.baseline}: expected path to SHA-256 mapping")
        errors, summary = check(root, baseline)
        if baseline is not None:
            summary += ", baseline checked"
        if args.todo_before:
            todo = root / "TODO.md"
            if redirected(todo) or args.todo_before.samefile(todo):
                raise ValueError("Use a separate earlier snapshot and a local TODO.md")
            errors.extend(todo_changes(args.todo_before.read_text("utf-8-sig"),
                                       todo.read_text("utf-8-sig"), args.keep_open))
            summary += ", pending text compared"
        if args.quick_validator:
            validator = args.quick_validator.resolve()
            program = hashlib.sha256(validator.read_bytes()).hexdigest()
            tool = subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", str(validator),
                                   str(root / PACKAGE)], capture_output=True)
            if program != hashlib.sha256(validator.read_bytes()).hexdigest():
                raise ValueError("quick_validate changed during execution")
            if args.show_receipt:
                proof = run_receipt(uuid.uuid4().hex, [validator.name, PACKAGE], program,
                                    tool.returncode, tool.stdout, tool.stderr)
                print(json.dumps(proof, ensure_ascii=False, sort_keys=True))
            if tool.returncode:
                summary += f", quick_validate failed (exit {tool.returncode})"
                output = (tool.stdout or tool.stderr).decode("utf-8", errors="replace")
                errors.append(f"quick_validate: expected exit 0, got {tool.returncode}: {output}")
            else:
                summary += ", quick_validate passed"
        else:
            summary += ", quick_validate not run"
    except FileNotFoundError as exc:
        if exc.filename == "git":
            print("TOOL: git not found", file=sys.stderr)
            return 2
        print(f"INPUT: {exc}", file=sys.stderr)
        return 3
    except (OSError, ValueError, yaml.YAMLError) as exc:
        print(f"INVALID: {exc}", file=sys.stderr)
        return 1
    for message in errors:
        print(f"FAIL: {message}", file=sys.stderr)
    print(("FAIL" if errors else "OK") + f" (structure only): {summary}. Behavior and translation not evaluated.")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
