#!/usr/bin/env python3
"""Write-set guard: baseline inventory before work, changed-set check after.

Python 3.9+, standard library only. Two modes:

  record  Inventory the project root and save the approved write set with
          that baseline. Run after plan approval, before the first write.
  check   Inventory again and fail loudly on any added, modified, or
          deleted path outside the approved write set.

Mechanism: before/after inventory with SHA-256 per regular file. No
version-control assumption, so untracked and ignored files are seen the
same as tracked files. Pre-existing dirt is baselined: unchanged dirt
does not count, changed dirt outside the set fails. Limits: the `.git`
directory and the record file itself are excluded; directory mtimes and
file modes are not compared; symlinks are recorded by target and never
followed, and a symlink inside the approved set, or a new or changed
symlink anywhere, whose target resolves outside the root fails as an
outside-set change; a tree past the bounds, an unreadable file, or a
malformed record makes the check incomplete (exit 2), never a pass. The
record is self-attested: the check proves consistency with the record,
and audit must cross-check the record against the accepted plan.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import stat
import sys

METHOD = "write-set-guard-v1"
MAX_ENTRIES = 20000
MAX_FILE_BYTES = 64 * 1024 * 1024
MAX_APPROVED = 1024
LIMITATION = ("Inventory comparison only: .git and the record file are excluded, "
              "directory mtimes and file modes are not compared, symlinks are "
              "recorded by target and never followed, and a symlink inside the "
              "approved set, or a new or changed symlink anywhere, whose target "
              "resolves outside the root fails as an outside-set change. The "
              "record is self-attested, so this check proves consistency with "
              "the record only; audit must cross-check the record against the "
              "accepted plan. Incomplete never reads as pass.")


class GuardError(ValueError):
    pass


def valid_relative(name, allow_dir=False):
    """Return an error string, or None when name is a safe relative path."""
    if not isinstance(name, str) or not name:
        return "expected a nonempty relative path"
    if "\x00" in name or any(0xD800 <= ord(c) <= 0xDFFF for c in name):
        return "control or surrogate characters are invalid"
    if "\\" in name:
        return "use forward slashes in recorded paths"
    body = name[:-1] if allow_dir and name.endswith("/") else name
    if not body or body.startswith("/") or ":" in body.split("/")[0]:
        return "absolute paths are invalid"
    parts = body.split("/")
    if any(part in ("", ".", "..") for part in parts):
        return "empty, dot, and dot-dot components are invalid"
    if parts[0] == ".git":
        return ".git is excluded and cannot be approved"
    return None


def approved_match(path, approved):
    for entry in approved:
        if entry.endswith("/"):
            if path == entry[:-1] or path.startswith(entry):
                return True
        elif path == entry:
            return True
    return False


def symlink_escapes(root, rel, target):
    """True when a symlink target resolves outside the project root."""
    candidate = Path(target)
    if not candidate.is_absolute():
        candidate = root / Path(rel).parent / candidate
    try:
        resolved = candidate.resolve(strict=False)
    except (OSError, RuntimeError):
        return True
    return resolved != root and root not in resolved.parents


def file_digest(path):
    digest = hashlib.sha256()
    size = 0
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(1024 * 1024)
            if not chunk:
                break
            size += len(chunk)
            if size > MAX_FILE_BYTES:
                raise GuardError("file exceeds the hashing bound")
            digest.update(chunk)
    return digest.hexdigest(), size


def inventory(root, exclude_rel):
    """Map every path under root to its kind and content identity."""
    found = {}
    stack = [root]
    while stack:
        current = stack.pop()
        try:
            with os.scandir(current) as listing:
                entries = sorted(listing, key=lambda item: item.name)
        except OSError:
            raise GuardError("a directory could not be listed")
        for entry in entries:
            path = Path(entry.path)
            rel = path.relative_to(root).as_posix()
            if rel == ".git" or rel == exclude_rel:
                continue
            if len(found) >= MAX_ENTRIES:
                raise GuardError("tree exceeds the entry bound")
            try:
                info = entry.stat(follow_symlinks=False)
            except OSError:
                raise GuardError("an entry could not be inspected")
            if stat.S_ISLNK(info.st_mode):
                try:
                    target = os.readlink(path)
                except OSError:
                    raise GuardError("a symlink target could not be read")
                found[rel] = {"kind": "symlink", "target": target}
            elif stat.S_ISDIR(info.st_mode):
                found[rel] = {"kind": "directory"}
                stack.append(path)
            elif stat.S_ISREG(info.st_mode):
                if info.st_size > MAX_FILE_BYTES:
                    raise GuardError("file exceeds the hashing bound")
                try:
                    digest, size = file_digest(path)
                except GuardError:
                    raise
                except OSError:
                    raise GuardError("a file could not be read")
                found[rel] = {"kind": "file", "sha256": digest, "size": size}
            else:
                found[rel] = {"kind": "other"}
    return found


def resolve_root(name):
    if not isinstance(name, str) or not name or "\x00" in name:
        raise GuardError("invalid root path")
    root = Path(name)
    root = root if root.is_absolute() else Path.cwd() / root
    try:
        info = root.lstat()
    except OSError:
        raise GuardError("root does not exist")
    if stat.S_ISLNK(info.st_mode) or not stat.S_ISDIR(info.st_mode):
        raise GuardError("root must be a real directory, not a symlink")
    return root.resolve()


def record_relative(root, record_path):
    """Relative path of the record inside root, or None when outside."""
    path = Path(record_path)
    path = path if path.is_absolute() else Path.cwd() / path
    try:
        return path.resolve().relative_to(root).as_posix()
    except ValueError:
        return None


def validate_record(data):
    if not isinstance(data, dict):
        raise GuardError("record is not a JSON object")
    if set(data) != {"method", "approved_write_set", "baseline", "excluded"}:
        raise GuardError("record fields do not match write-set-guard-v1")
    if data["method"] != METHOD:
        raise GuardError("record method does not match write-set-guard-v1")
    approved = data["approved_write_set"]
    if not isinstance(approved, list) or not approved or len(approved) > MAX_APPROVED:
        raise GuardError("approved write set must list 1 to 1024 paths")
    for entry in approved:
        if valid_relative(entry, allow_dir=True):
            raise GuardError("approved write set holds an invalid path")
    if len(set(approved)) != len(approved):
        raise GuardError("approved write set holds duplicates")
    baseline = data["baseline"]
    if not isinstance(baseline, dict) or len(baseline) > MAX_ENTRIES:
        raise GuardError("baseline is not a bounded inventory object")
    for rel, item in baseline.items():
        if valid_relative(rel):
            raise GuardError("baseline holds an invalid path")
        if not isinstance(item, dict) or item.get("kind") not in (
                "file", "directory", "symlink", "other"):
            raise GuardError("baseline holds an invalid entry")
        if item["kind"] == "file":
            digest = item.get("sha256")
            if (set(item) != {"kind", "sha256", "size"}
                    or not isinstance(digest, str) or len(digest) != 64
                    or any(c not in "0123456789abcdef" for c in digest)
                    or not isinstance(item["size"], int) or item["size"] < 0):
                raise GuardError("baseline file entry is malformed")
        elif item["kind"] == "symlink":
            if set(item) != {"kind", "target"} or not isinstance(item["target"], str):
                raise GuardError("baseline symlink entry is malformed")
        elif set(item) != {"kind"}:
            raise GuardError("baseline entry is malformed")
    excluded = data["excluded"]
    if (not isinstance(excluded, list)
            or any(not isinstance(item, str) for item in excluded)
            or ".git" not in excluded):
        raise GuardError("excluded list is malformed")
    return approved, baseline


def report(mode, complete, errors, inside=None, outside=None, approved=None):
    return {"method": METHOD, "mode": mode, "complete": complete,
            "approved_write_set": approved or [],
            "changed_inside": inside or [], "changed_outside": outside or [],
            "errors": errors, "limitation": LIMITATION}


def do_record(root_name, out_name, approved):
    try:
        if not approved or len(approved) > MAX_APPROVED:
            raise GuardError("approve 1 to 1024 write-set paths")
        for entry in approved:
            reason = valid_relative(entry, allow_dir=True)
            if reason:
                raise GuardError("invalid approved path: " + reason)
        if len(set(approved)) != len(approved):
            raise GuardError("approved write set holds duplicates")
        root = resolve_root(root_name)
        out = Path(out_name)
        out = out if out.is_absolute() else Path.cwd() / out
        if out.exists() or out.is_symlink():
            raise GuardError("record path already exists; refusing to overwrite")
        rel = record_relative(root, out_name)
        if rel is not None and Path(rel).parent.as_posix() != ".":
            # Fresh project: create the record parent chain only when every
            # missing ancestor is itself approved, exact or inside an
            # approved subtree. An unapproved ancestor is never created to
            # make the record run; the plan must approve the parents first.
            parts = Path(rel).parent.parts
            missing = []
            for index in range(1, len(parts) + 1):
                ancestor = Path(*parts[:index])
                if (root / ancestor).is_symlink():
                    raise GuardError("record parent chain holds a symlink; "
                                     "refusing to write through it")
                if not (root / ancestor).is_dir():
                    missing.append(ancestor.as_posix())
            if missing:
                if not all(approved_match(name, approved) for name in missing):
                    raise GuardError("record parent directory does not exist and "
                                     "a missing ancestor is not in the approved set")
                (root / Path(rel).parent).mkdir(parents=True)
        if not out.parent.is_dir():
            raise GuardError("record parent directory does not exist")
        baseline = inventory(root, rel)
        excluded = [".git"] + ([rel] if rel else [])
        data = {"method": METHOD, "approved_write_set": sorted(approved),
                "baseline": baseline, "excluded": excluded}
        text = json.dumps(data, ensure_ascii=True, indent=2, sort_keys=True) + "\n"
        # Exclusive create: a record that appears during inventory is not replaced.
        with open(out, "x", encoding="utf-8") as handle:
            handle.write(text)
        result = report("record", True, [], approved=sorted(approved))
        result["baseline_entries"] = len(baseline)
        result["record_inside_root"] = rel is not None
        return result, 0
    except (GuardError, OSError) as error:
        reason = str(error) if isinstance(error, GuardError) else "record could not be written"
        return report("record", False, [reason]), 2


def do_check(root_name, record_name):
    try:
        root = resolve_root(root_name)
        record_path = Path(record_name)
        record_path = record_path if record_path.is_absolute() else Path.cwd() / record_path
        try:
            raw = record_path.read_bytes()
        except OSError:
            raise GuardError("record could not be read")
        if len(raw) > 32 * 1024 * 1024:
            raise GuardError("record exceeds the size bound")
        try:
            data = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, ValueError):
            raise GuardError("record is not valid UTF-8 JSON")
        approved, baseline = validate_record(data)
        rel = record_relative(root, record_name)
        current = inventory(root, rel)
        inside, outside = [], []
        for path in sorted(set(baseline) | set(current)):
            changed = baseline.get(path) != current.get(path)
            entry = current.get(path)
            # A symlink that resolves outside the root is an escape hatch:
            # writes through the symlink land outside the inventory. Flag
            # every such symlink inside the approved set, changed or not,
            # and every new or changed such symlink anywhere.
            escape = (entry is not None and entry.get("kind") == "symlink"
                      and (changed or approved_match(path, approved))
                      and symlink_escapes(root, path, entry["target"]))
            if not changed and not escape:
                continue
            if path not in baseline:
                change = "added"
            elif path not in current:
                change = "deleted"
            elif changed:
                change = "modified"
            else:
                change = "symlink-escape"
            item = {"path": path, "change": change}
            if escape:
                item["reason"] = "symlink target resolves outside the root"
                outside.append(item)
            else:
                (inside if approved_match(path, approved) else outside).append(item)
        result = report("check", True, [], inside, outside, approved)
        return result, (1 if outside else 0)
    except GuardError as error:
        return report("check", False, [str(error)]), 2


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Record an approved write set, then check the changed set against it.")
    parser.add_argument("--json", action="store_true", help="ASCII-safe structured output")
    sub = parser.add_subparsers(dest="mode", required=True)
    rec = sub.add_parser("record", help="baseline inventory plus approved write set")
    rec.add_argument("--root", required=True, help="project root directory")
    rec.add_argument("--out", required=True, help="record path; must not exist")
    rec.add_argument("--allow", action="append", required=True,
                     help="approved path; trailing slash approves a directory subtree")
    chk = sub.add_parser("check", help="compare the current tree with the record")
    chk.add_argument("--root", required=True, help="project root directory")
    chk.add_argument("--record", required=True, help="record written by record mode")
    args = parser.parse_args(argv)
    if args.mode == "record":
        result, code = do_record(args.root, args.out, args.allow)
    else:
        result, code = do_check(args.root, args.record)
    if args.json:
        print(json.dumps(result, ensure_ascii=True))
    else:
        if not result["complete"]:
            print("INCOMPLETE: write-set guard could not complete; this is not a pass.")
        elif result["mode"] == "record":
            print("RECORDED: {} baseline entries; {} approved paths.".format(
                result.get("baseline_entries", 0), len(result["approved_write_set"])))
        elif result["changed_outside"]:
            print("FAIL: {} changed paths outside the approved write set.".format(
                len(result["changed_outside"])))
        else:
            print("PASS: {} changed paths, all inside the approved write set.".format(
                len(result["changed_inside"])))
        for item in result["changed_outside"]:
            print("outside: {} {}".format(item["change"], json.dumps(item["path"], ensure_ascii=True)))
        for item in result["changed_inside"]:
            print("inside: {} {}".format(item["change"], json.dumps(item["path"], ensure_ascii=True)))
        for error in result["errors"]:
            print("error: " + error)
        print(LIMITATION)
    return code


if __name__ == "__main__":
    sys.exit(main())
