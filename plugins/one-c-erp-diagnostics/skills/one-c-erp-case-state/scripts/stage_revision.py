"""Version a reviewed deliverable manifest without nesting past ZIPs or copying the whole tree."""
from __future__ import annotations

import argparse
from contextlib import contextmanager
import gzip
import hashlib
import json
import os
from pathlib import Path, PureWindowsPath
import re
import stat
import zlib
import tempfile

BLOCK = 1024 * 1024


def check(ok, reason="revision_integrity_failure"):
    if not ok:
        raise ValueError(reason)


def regular(file):
    s = file.lstat()
    check(stat.S_ISREG(s.st_mode) and not getattr(s, "st_file_attributes", 0) & 0x441400, "unsafe_file")


def resolve_file(root, name):
    parts = name.replace("\\", "/").split("/")
    check(parts and all(part not in ("", ".", "..") and not part.endswith((".", " "))
                        and ":" not in part and not PureWindowsPath(part).is_reserved()
                        and "\x00" not in part for part in parts), "invalid_relative_path")
    file = root.joinpath(*parts)
    check(file.resolve() == file and file.is_relative_to(root), "link_or_escape")
    return file


def transfer(src, dest=None):
    sha = hashlib.sha256()
    for chunk in iter(lambda: src.read(BLOCK), b""):
        sha.update(chunk)
        if dest is not None:
            dest.write(chunk)
    return sha.hexdigest()


def file_hash(path):
    regular(path)
    with path.open("rb") as stream:
        return transfer(stream)


def members(data):
    entries = json.loads(data.decode("utf-8-sig"))
    check(isinstance(entries, dict) and entries.get("revision") and isinstance(entries.get("files"), list)
          and entries["files"], "reviewed_manifest_required")
    seen = set()
    for entry in entries["files"]:
        name = entry["path"].replace("\\", "/")
        key = entry["sha256"].lower()
        check(name.casefold() not in seen and re.fullmatch("[0-9a-f]{64}", key), "duplicate_path_or_bad_hash")
        seen.add(name.casefold())
        yield name, key


@contextmanager
def source(folder, store, name, key):
    # Existing ZIPs are immutable reference inputs. Fail closed if moved or changed.
    if name.lower().endswith(".zip"):
        file = resolve_file(folder, name)
        regular(file)
        with file.open("rb") as stream:
            yield stream
    else:
        obj = resolve_file(store, "objects/" + key + ".gz")
        regular(obj)
        with gzip.open(obj, "rb") as stream:
            yield stream


def publish(pending, final):
    # Windows rename and POSIX link both reject an existing destination.
    if os.name == "nt":
        pending.rename(final)
    else:
        final.hardlink_to(pending)


def save(folder, manifest, store):
    folder, store = Path(folder).resolve(strict=True), Path(store).resolve()
    check(not store.is_relative_to(folder) and not folder.is_relative_to(store), "separate_history_required")
    control = resolve_file(folder, manifest)
    regular(control)
    raw = control.read_bytes()
    version = hashlib.sha256(raw).hexdigest()
    rows = list(members(raw))
    for name, key in rows:
        check(file_hash(resolve_file(folder, name)) == key, "input_changed")
    store.mkdir(mode=0o700, parents=True, exist_ok=True)
    objects = resolve_file(store, "objects")
    objects.mkdir(mode=0o700, exist_ok=True)
    new_bytes = added = 0
    for name, key in rows:
        if name.lower().endswith(".zip"):
            continue
        obj = resolve_file(objects, key + ".gz")
        if not obj.exists():
            file = resolve_file(folder, name)
            with tempfile.TemporaryDirectory(dir=objects) as temp:
                tmp = Path(temp) / "pending.gz"
                with file.open("rb") as src, gzip.open(tmp, "xb", compresslevel=3) as dest:
                    check(transfer(src, dest) == key, "input_changed")
                with gzip.open(tmp, "rb") as stream:
                    check(transfer(stream) == key)
                # Atomic create without overwriting an existing object.
                publish(tmp, obj)
            new_bytes += obj.stat().st_size
            added += 1
        else:
            regular(obj)
            with gzip.open(obj, "rb") as stream:
                check(transfer(stream) == key, "damaged_history")
    check(control.read_bytes() == raw, "manifest_changed")
    for name, key in rows:
        if name.lower().endswith(".zip"):
            check(file_hash(resolve_file(folder, name)) == key, "archive_changed")
    snapshot = resolve_file(store, version + ".json")
    if snapshot.exists():
        check(file_hash(snapshot) == version)
    else:
        with tempfile.TemporaryDirectory(dir=store) as temp:
            tmp = Path(temp) / "pending.json"
            tmp.write_bytes(raw)
            check(file_hash(tmp) == version)
            publish(tmp, snapshot)
        new_bytes += len(raw)
    return {"revision_hash": version, "files": len(rows), "new_objects": added,
            "archive_references": sum(n.lower().endswith(".zip") for n, _ in rows),
            "new_file_bytes": new_bytes}


def verify(folder, store, version, out=None):
    folder, store = Path(folder).resolve(strict=True), Path(store).resolve(strict=True)
    check(re.fullmatch("[0-9a-f]{64}", version), "invalid_version")
    saved = resolve_file(store, version + ".json")
    regular(saved)
    raw = saved.read_bytes()
    check(hashlib.sha256(raw).hexdigest() == version)
    rows = list(members(raw))
    for name, key in rows:
        resolve_file(folder, name)
        with source(folder, store, name, key) as stream:
            check(transfer(stream) == key, "changed_archive_or_corrupt_object")
    if out is not None:
        dest = Path(out).resolve()
        check(not dest.is_relative_to(folder) and not dest.is_relative_to(store), "new_target_required")
        dest.mkdir(mode=0o700, exist_ok=False)
        for name, key in rows:
            target = resolve_file(dest, name)
            target.parent.mkdir(parents=True, exist_ok=True)
            with source(folder, store, name, key) as stream, target.open("xb") as writable:
                check(transfer(stream, writable) == key, "source_changed")
    return {"verified": len(rows), "restored": len(rows) if out is not None else 0}


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("folder", type=Path)
    cli.add_argument("store", type=Path)
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--save", metavar="RELATIVE_MANIFEST")
    mode.add_argument("--verify", metavar="REVISION_SHA256")
    cli.add_argument("--restore-to", type=Path)
    args = cli.parse_args()
    if args.restore_to is not None and not args.verify:
        cli.error("--restore-to requires --verify")
    try:
        result = (save(args.folder, args.save, args.store) if args.save
                  else verify(args.folder, args.store, args.verify, args.restore_to))
        print(json.dumps(result))
    except (ValueError, KeyError, TypeError, OSError, AttributeError, EOFError, zlib.error):
        cli.exit(1, "Revision failed. Verify manifest, file paths and integrity before retrying.\n")
