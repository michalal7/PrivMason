"""Prepare or verify a local catalog from a full commit ID."""

import os
import re
import stat
import subprocess
import sys
import tempfile
from pathlib import Path

import contracts

ROOT = Path(__file__).resolve().parents[1]
FILES = {p for p in contracts.required_paths(8) if not p.startswith("tests/")}
DIRS = {p.as_posix() for name in FILES for p in Path(name).parents if p != Path(".")}


def git(*args):
    return subprocess.run(
        ["git", "--no-replace-objects", *args], cwd=ROOT,
        env=dict(os.environ, GIT_ALLOW_PROTOCOL="", GIT_NO_LAZY_FETCH="1"),
        check=True, capture_output=True,
    ).stdout


def contents(ref):
    if not re.fullmatch(r"[a-fA-F0-9]{40}(?:[a-fA-F0-9]{24})?", ref):
        raise ValueError
    if git("rev-parse", "--verify", ref + "^{commit}").strip() != ref.lower().encode():
        raise ValueError

    # Only use known, case-exact paths as filesystem names.
    ids = {}
    for entry in git("ls-tree", "-r", "-t", "-z", ref).split(b"\0"):
        if not entry:
            continue
        header, name = entry.split(b"\t", 1)
        if name.split(b"/", 1)[0].lower() not in (b"plugins", b".agents"):
            continue
        path = os.fsdecode(name)
        mode, kind, oid = header.split()
        if kind == b"tree":
            if mode != b"040000" or path not in DIRS:
                return {}
            continue
        if (mode not in (b"100644", b"100755") or kind != b"blob"
                or path not in FILES or path in ids):
            return {}
        ids[path] = oid.decode("ascii")
    if ids.keys() != FILES:
        return {}
    blobs = {oid: git("cat-file", "blob", oid) for oid in set(ids.values())}
    return {path: blobs[oid] for path, oid in ids.items()}


def check_target(out, prepare):
    # Inspect the original path before resolving aliases and '..'.
    for directory in reversed(out.parents):
        if not stat.S_ISDIR(contracts.checked_mode(directory)):
            raise ValueError
    # Extended Windows paths can denote the clone under a different anchor.
    parent = out.parent.resolve(strict=True)
    if any(path.samefile(ROOT) for path in (parent, *parent.parents)):
        raise ValueError
    try:
        mode = contracts.checked_mode(out)
    except FileNotFoundError:
        if prepare:
            return
        raise
    if prepare or not stat.S_ISDIR(mode) or out.samefile(ROOT):
        raise ValueError


def write_files(root, files):
    for directory in sorted(DIRS):
        (root / directory).mkdir()
    for name, body in files.items():
        with (root / name).open("xb") as file:
            file.write(body)


def matches(root, files):
    seen = set()

    def visit(directory):
        for entry in directory.iterdir():
            name = entry.relative_to(root).as_posix()
            mode = contracts.checked_mode(entry)
            if name in DIRS and stat.S_ISDIR(mode):
                if not visit(entry):
                    return False
            elif name in files and stat.S_ISREG(mode) and entry.lstat().st_nlink == 1:
                if entry.read_bytes() != files[name]:
                    return False
                seen.add(name)
            else:
                return False
        return True

    try:
        return visit(root) and seen == FILES
    except (ValueError, OSError):
        return False


def main(args):
    if (len(args) != 5 or args[0] not in ("prepare", "verify")
            or args[1] != "--ref" or args[3] != "--out" or not args[4]):
        print("CANDIDATE INVALID")
        return 2
    prepare = args[0] == "prepare"
    try:
        out = Path(args[4]).absolute()
        check_target(out, prepare)
        files = contents(args[2])
        with tempfile.TemporaryDirectory() as directory:
            scratch = Path(directory)
            if files:
                write_files(scratch, files)
            if not files or contracts.validate_package(scratch):
                print("CANDIDATE INVALID PACKAGE")
                return 1
        check_target(out, prepare)
        if prepare:
            out.mkdir()
            write_files(out, files)
        if not matches(out, files):
            print("CANDIDATE MISMATCH")
            return 1
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError):
        print("CANDIDATE INVALID")
        return 2
    print("CANDIDATE PREPARED" if prepare else "CANDIDATE MATCH")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
