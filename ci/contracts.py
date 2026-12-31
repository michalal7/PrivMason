"""Cumulative PrivMason product contracts. Only return public error codes."""

import json
import re
import stat
import subprocess
from pathlib import Path
from urllib.parse import unquote

BASE = {"README.md", ".gitignore", "LICENSE"}
CATALOG = ".agents/plugins/marketplace.json"
PACKAGE = "plugins/privmason"
MANIFEST = f"{PACKAGE}/plugin.json"
SKILLS = f"{PACKAGE}/skills"
DESIGN = f"{SKILLS}/privacy-by-design"
REF = f"{DESIGN}/references"
AUDIT = f"{SKILLS}/privacy-audit"
FEEDBACK = f"{SKILLS}/privacy-feedback"
REPORT = "tests/results/v0.1.md"

# Each row adds one required method and its complete set of new files.
STAGES = [
    ("entry", {CATALOG, MANIFEST, f"{PACKAGE}/README.md", f"{DESIGN}/SKILL.md",
               f"{REF}/scope.md", f"{REF}/templates/context.md", "tests/test_package.py"}),
    ("decision", {f"{REF}/decision.md", f"{REF}/templates/finding.md"}),
    ("law", {f"{REF}/evidence.md", f"{REF}/law/eu-scope.md", f"{REF}/law/eu-controls.md",
             f"{REF}/law/eu-transfers.md", f"{REF}/law/de.md"}),
    ("technology", {f"{REF}/technology/{name}.md" for name in ("web", "api", "storage", "cloud", "ai")}),
    ("memory", {f"{REF}/memory.md", f"{REF}/templates/context.example.json"}),
    ("audit", {f"{REF}/limitations.md", f"{AUDIT}/SKILL.md", f"{AUDIT}/references/report.md"}),
    ("feedback", {f"{FEEDBACK}/SKILL.md", f"{FEEDBACK}/references/issue.md"}),
    ("integration", {f"{REF}/superpowers.md"}),
    ("cases", {"tests/acceptance.md", "tests/test_catalog.py"}),
]


def required_ids(through: int) -> set[str]:
    return {("test_catalog.Catalog." if method == "cases" else "test_package.Package.")
            + "test_" + method for method, _ in STAGES[:through]}


def required_paths(through: int) -> set[str]:
    paths = {f"tests/cases/T{i}.md" for i in range(1, min(through, 8) + 1)}
    for _, additions in STAGES[:through]:
        paths.update(additions)
    return paths


PR_TARGETS = {0: 2, 2: 4, 4: 7, 7: 9, 9: 9}


def milestone(paths: set[str]) -> int:
    product = {p for p in paths - BASE - {REPORT, "CONTRIBUTING.md"}
               if not p.startswith(("ci/", ".github/"))}
    if BASE <= paths:
        for stage in PR_TARGETS:
            if product == required_paths(stage):
                return stage
    raise ValueError("BASE_STAGE")


def pr_target(base_paths: set[str]) -> int:
    return PR_TARGETS[milestone(base_paths)]


def git(root, *args):
    return subprocess.run(["git", *args], cwd=root, check=True, capture_output=True).stdout


def tracked_paths(root, ref):
    paths = git(root, "ls-tree", "-r", "--name-only", "-z", ref)
    return set(paths.decode("utf-8").split("\0")) - {""}


def git_target(root: Path, base: str) -> int:
    if not re.fullmatch(r"[a-fA-F0-9]{40}(?:[a-fA-F0-9]{24})?", base):
        raise ValueError("BASE_ID")
    # Reject tag IDs and SHA-256 abbreviations even if Git resolves them.
    if git(root, "rev-parse", "--verify", base + "^{commit}").strip() != base.lower().encode():
        raise ValueError("BASE_ID")
    git(root, "merge-base", "--is-ancestor", base, "HEAD")
    return pr_target(tracked_paths(root, base))


def valid_pr_head(root: Path, through: int) -> bool:
    """The committed head must match this milestone and be usable as the next base."""
    try:
        paths = tracked_paths(root, "HEAD")
        return (milestone(paths) == through
                and (through == 9 or REPORT not in paths)
                and not git(root, "--no-optional-locks", "status", "--porcelain", "--untracked-files=no"))
    except (OSError, ValueError, subprocess.CalledProcessError):
        return False


def checked_mode(path):
    info = path.lstat()
    if stat.S_ISLNK(info.st_mode) or (
        getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
    ):
        raise ValueError("REDIRECT")
    return info.st_mode


def read_files(root: Path, expected: set[str], optional: set[str]) -> dict[str, str]:
    """Descend only into expected directories, preserving the actual spelling."""
    allowed = expected | optional
    top = {path.split("/")[0].casefold() for path in allowed}
    files = {}

    def visit(directory, prefix):
        for entry in directory.iterdir():
            if not prefix and entry.name.casefold() not in top:
                continue
            path = prefix + entry.name
            mode = checked_mode(entry)
            if stat.S_ISDIR(mode) and any(p.startswith(path + "/") for p in allowed):
                visit(entry, path + "/")
            elif stat.S_ISREG(mode) and path in allowed:
                files[path] = entry.read_text(encoding="utf-8")
            else:
                raise ValueError("UNEXPECTED")

    checked_mode(root)
    visit(root, "")
    if not expected <= files.keys():
        raise ValueError("MISSING")
    return files


def metadata_ok(files):
    manifest = json.loads(files[MANIFEST])
    catalog = json.loads(files[CATALOG])
    if not isinstance(manifest, dict) or not isinstance(catalog, dict):
        return False
    plugins = catalog.get("plugins")
    if not isinstance(plugins, list) or len(plugins) != 1 or not isinstance(plugins[0], dict):
        return False
    plugin = plugins[0]
    return (
        set(manifest) == {"$schema", "name", "version", "description"}
        and manifest["$schema"] == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
        and manifest["name"] == plugin.get("name") == "privmason"
        and manifest["version"] == "0.1.0"
        and isinstance(manifest["description"], str) and manifest["description"].strip() != ""
        and catalog.get("name") == "privmason-local"
        and plugin.get("source") == {"source": "local", "path": "./plugins/privmason"}
        and plugin.get("policy") == {"installation": "AVAILABLE", "authentication": "ON_INSTALL"}
        and plugin.get("category") == "Productivity"
    )


# Inline links, link definitions and the plain/code relative paths used by skills.
LINK = re.compile(r"(?:\]\(\s*|^ {0,3}\[[^\]\n]+\]:\s*)(?:<([^>\n]+)>|([^\s)]+))", re.M)
RELATIVE = re.compile(
    r"`((?:\.\.?/|references/)[^`\n]+)`"
    r"|(?:^|[\s(])((?:\.\.?/|references/)[^\s`()<>\"']+)", re.M
)
SHARED = {
    f"{AUDIT}/SKILL.md": ("scope", "decision", "evidence", "limitations", "memory"),
    f"{FEEDBACK}/SKILL.md": ("limitations", "memory"),
}


def reference_path(target):
    return unquote(re.split(r"[?#]", target, 1)[0])


def reference_error(source, target, files):
    if re.match(r"(?:https?://|mailto:)", target, re.I):
        return None
    local = reference_path(target)
    if not local:
        return None
    if local.startswith("/") or "\\" in local or ":" in local:
        return "REF_OUTSIDE"
    parts = source.removeprefix(PACKAGE + "/").split("/")[:-1]
    segments = local.split("/")
    for index, part in enumerate(segments):
        if part == "..":
            if not parts:
                return "REF_OUTSIDE"
            parts.pop()
        elif part not in ("", "."):
            parts.append(part)
            if index < len(segments) - 1:
                prefix = f"{PACKAGE}/{'/'.join(parts)}/"
                if not any(path.startswith(prefix) for path in files):
                    return "REF_MISSING"
    if f"{PACKAGE}/{'/'.join(parts)}" not in files:
        return "REF_MISSING"
    return None


def reference_errors(files):
    errors = set()
    for path, body in files.items():
        if not path.startswith(PACKAGE + "/") or not path.endswith(".md"):
            continue
        targets = {angle or bare for angle, bare in LINK.findall(body)}
        for code, plain in RELATIVE.findall(body):
            # Preserve suffixes inside code spans. Only plain prose has sentence punctuation.
            target = code or plain.rstrip(".,;:!?")
            if ".md" in target or ".json" in target:
                targets.add(target)
        paths = {reference_path(target) for target in targets}
        for name in SHARED.get(path, ()):
            if f"../privacy-by-design/references/{name}.md" not in paths:
                errors.add("REF_REQUIRED")
        for target in targets:
            error = reference_error(path, target, files)
            if error:
                errors.add(error)
    return sorted(errors)


def validate(root, expected, optional):
    try:
        files = read_files(root, expected, optional)
    except (OSError, ValueError):
        return ["TREE_INVALID"]
    try:
        if not metadata_ok(files):
            return ["METADATA_INVALID"]
    except (ValueError, RecursionError):
        return ["METADATA_INVALID"]
    return reference_errors(files)


def validate_package(root: Path) -> list[str]:
    """Validate a T8 catalog root without requiring any repository tests."""
    expected = {p for p in required_paths(8) if not p.startswith("tests/")}
    return validate(root, expected, set())


def validate_tree(root: Path, through: int) -> list[str]:
    return validate(root, required_paths(through), {REPORT} if through == 9 else set())
