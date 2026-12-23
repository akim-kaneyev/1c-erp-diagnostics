"""Local checkpoints for a validated machine state. The live STATE.json is never modified."""
from __future__ import annotations

import argparse
from contextlib import closing
import hashlib
import json
from pathlib import Path
import sqlite3
import stat
import zlib

from validate_case_state import validate_state

LIMIT = 128 * 1024 * 1024
DB = ".state-history.sqlite3"
SCHEMA = 1


def check(ok, reason="invalid_history"):
    if not ok:
        raise ValueError(reason)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def plain(path):
    info = path.lstat()
    check(stat.S_ISREG(info.st_mode) and info.st_nlink == 1
          and not getattr(info, "st_file_attributes", 0) & 0x441400, "unsafe_file")


def validate(raw):
    check(len(raw) <= LIMIT, "state_too_large")
    state = json.loads(raw.decode("utf-8-sig"))
    check(validate_state(state)["status"] == "PASS", "invalid_state")
    return state["case_id"]


def shared(old, new, cap, suffix=False):
    """Longest common prefix/suffix without a Python loop over individual bytes."""
    lo, hi = 0, cap
    while lo < hi:
        mid = (lo + hi + 1) // 2
        a = old[len(old)-mid:len(old)-lo] if suffix else old[lo:mid]
        b = new[len(new)-mid:len(new)-lo] if suffix else new[lo:mid]
        if a == b:
            lo = mid
        else:
            hi = mid - 1
    return lo


def pack(raw, base=None):
    if base is not None:
        cap = min(len(base), len(raw))
        head = shared(base, raw, cap)
        tail = shared(base, raw, cap - head, True) if head < cap else 0
        if head + tail >= len(raw) // 2:
            return head, tail, zlib.compress(raw[head:len(raw) - tail], 3)
    return 0, 0, zlib.compress(raw, 3)


def read_version(con, key, *, anchor=False):
    row = con.execute("SELECT parent,head,tail,body FROM objects WHERE hash=?", (key,)).fetchone()
    check(row is not None)
    parent, head, tail, payload = row
    check(not anchor or parent is None)
    base = b"" if parent is None else read_version(con, parent, anchor=True)
    check(0 <= head and 0 <= tail and head + tail <= len(base))
    decoder = zlib.decompressobj()
    middle = decoder.decompress(payload, LIMIT - head - tail + 1)
    check(decoder.eof and not decoder.unused_data and not decoder.unconsumed_tail)
    raw = base[:head] + middle + base[len(base) - tail:]
    check(len(raw) <= LIMIT and digest(raw) == key, "checkpoint_hash_mismatch")
    return raw


def checkpoint(folder, command, revision=None):
    root = Path(folder).resolve(strict=True)
    path, db = root / "STATE.json", root / DB
    check(root.is_dir(), "case_directory_required")
    saving = command == "save"
    check(command in ("save", "list", "restore"), "invalid_operation")
    if saving:
        plain(path)
        check(path.stat().st_size <= LIMIT, "state_too_large")
        with path.open("rb") as stream:
            raw = stream.read(LIMIT + 1)
        case = validate(raw)
        key = digest(raw)
    for name in (DB, DB + "-journal", DB + "-wal", DB + "-shm"):
        entry = root / name
        if entry.exists() or entry.is_symlink():
            plain(entry)
    if not db.exists():
        check(saving, "history_missing")
        db.open("xb").close()
    uri = db.as_uri() + ("?mode=rw" if saving else "?mode=ro")
    with closing(sqlite3.connect(uri, uri=True)) as con, con:
        con.execute("PRAGMA trusted_schema=OFF")
        if saving:
            con.execute("BEGIN IMMEDIATE")
        if not con.execute("SELECT 1 FROM sqlite_master LIMIT 1").fetchone():
            check(saving, "history_missing")
            con.execute("CREATE TABLE info (version INTEGER, case_id TEXT)")
            con.execute("INSERT INTO info VALUES (?,?)", (SCHEMA, case))
            con.execute("CREATE TABLE objects (hash TEXT PRIMARY KEY, parent TEXT, head INTEGER, tail INTEGER, body BLOB)")
            con.execute("CREATE TABLE revisions (id INTEGER PRIMARY KEY, utc TEXT DEFAULT CURRENT_TIMESTAMP, hash TEXT)")
        version, owner = con.execute("SELECT version,case_id FROM info").fetchone()
        check(version == SCHEMA, "unsupported_schema")
        if command == "list":
            return [{"revision": i, "utc": utc, "sha256": h}
                    for i, utc, h in con.execute("SELECT id,utc,hash FROM revisions ORDER BY id")]
        if command == "restore":
            row = con.execute("SELECT hash FROM revisions WHERE id=?", (revision,)).fetchone()
            check(row is not None and type(revision) is int, "revision_missing")
            restored = read_version(con, row[0])
            check(validate(restored) == owner, "case_mismatch")
            target = root / f"STATE.restored-{revision}.json"
            with target.open("xb") as stream:
                stream.write(restored)
            return {"file": target.name, "sha256": row[0]}
        check(owner == case, "case_mismatch")
        last = con.execute("SELECT id,hash FROM revisions ORDER BY id DESC LIMIT 1").fetchone()
        if last:
            previous = read_version(con, last[1])
            if last[1] == key:
                check(previous == raw)
                return {"revision": last[0], "sha256": key, "changed": False}
            del previous
        if not con.execute("SELECT 1 FROM objects WHERE hash=?", (key,)).fetchone():
            # Only one full anchor per delta. Restore cost is independent of history length.
            parent = None
            if last:
                parent = con.execute("SELECT coalesce(parent,hash) FROM objects WHERE hash=?", (last[1],)).fetchone()[0]
            base = read_version(con, parent, anchor=True) if parent else None
            head, tail, body = pack(raw, base)
            con.execute("INSERT INTO objects VALUES (?,?,?,?,?)",
                        (key, parent if head or tail else None, head, tail, body))
        check(read_version(con, key) == raw)
        cur = con.execute("INSERT INTO revisions (hash) VALUES (?)", (key,))
        return {"revision": cur.lastrowid, "sha256": key, "changed": True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["save", "list", "restore"])
    parser.add_argument("case_folder", type=Path)
    parser.add_argument("--revision", type=int)
    args = parser.parse_args()
    if (args.command == "restore") != (args.revision is not None):
        parser.error("--revision is required only for restore")
    try:
        print(json.dumps(checkpoint(args.case_folder, args.command, args.revision), ensure_ascii=False))
    except (OSError, sqlite3.Error, ValueError, zlib.error, KeyError, TypeError, RecursionError):
        parser.exit(1, "Checkpoint failed. Verify the case, history integrity and target path.\n")


if __name__ == "__main__":
    main()
