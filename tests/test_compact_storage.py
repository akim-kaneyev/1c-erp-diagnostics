from __future__ import annotations

import hashlib
import io
import json
from pathlib import Path
import sqlite3
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
import zipfile

PLUGIN = Path(__file__).resolve().parents[1] / "plugins/one-c-erp-diagnostics"
SCRIPTS = PLUGIN / "skills/one-c-erp-case-state/scripts"
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(PLUGIN / "ui"))
from checkpoint import checkpoint, DB, pack
from workbench_storage import Store
from workbench_common import CASE_STATE, WorkbenchError
from workbench import Workbench


class CheckpointTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.state = self.root / "STATE.json"
        self.original = (SCRIPTS.parent / "assets/STATE.json").read_bytes().replace(b"REPLACE_WITH_CASE_ID", b"TEST")
        self.state.write_bytes(self.original)

    def test_exact_restore_and_no_duplicate_bytes(self):
        first = checkpoint(self.root, "save")
        db = self.root / DB
        before = (db.read_bytes(), db.stat().st_mtime_ns)
        self.assertFalse(checkpoint(self.root, "save")["changed"])
        self.assertEqual((db.read_bytes(), db.stat().st_mtime_ns), before)
        second = self.original.replace(b'"TEST",', b'"TEST" ,')
        self.state.write_bytes(second)
        checkpoint(self.root, "save")
        self.state.write_bytes(self.original)
        checkpoint(self.root, "save")
        with sqlite3.connect(db) as con:
            self.assertEqual(con.execute("select count(*) from objects").fetchone()[0], 2)
            self.assertEqual(con.execute("select count(*) from objects where parent is not null").fetchone()[0], 1)
        con.close()
        self.assertEqual(len(checkpoint(self.root, "list")), 3)
        for i, raw in enumerate((self.original, second, self.original), 1):
            receipt = checkpoint(self.root, "restore", i)
            self.assertEqual((self.root / receipt["file"]).read_bytes(), raw)
        self.assertEqual(first["sha256"], hashlib.sha256(self.original).hexdigest())
        with self.assertRaises(FileExistsError):
            checkpoint(self.root, "restore", 1)
        self.assertEqual(self.state.read_bytes(), self.original)

    def test_reject_invalid_credential_and_cross_case(self):
        checkpoint(self.root, "save")
        for raw in (b"{}", self.original.replace(b'"TEST"', b'"OTHER"'),
                    self.original.replace(b'"TEST"', b'"TEST","pass' + b'word":"synthetic-only"')):
            self.state.write_bytes(raw)
            with self.assertRaises(ValueError):
                checkpoint(self.root, "save")
        self.assertEqual(len(checkpoint(self.root, "list")), 1)

    def test_corruption_stops_restore(self):
        checkpoint(self.root, "save")
        with sqlite3.connect(self.root / DB) as con:
            con.execute("UPDATE objects SET body=?", (pack(b"{}")[2],))
        con.close()
        with self.assertRaisesRegex(ValueError, "hash_mismatch"):
            checkpoint(self.root, "restore", 1)
        self.assertFalse((self.root / "STATE.restored-1.json").exists())
        self.assertEqual(self.state.read_bytes(), self.original)

    def test_missing_latest_checkpoint_blocks_append(self):
        checkpoint(self.root, "save")
        self.state.write_bytes(self.original + b" ")
        checkpoint(self.root, "save")
        with sqlite3.connect(self.root / DB) as con:
            con.execute("DELETE FROM objects WHERE parent IS NOT NULL")
        con.close()
        for data in (self.original, self.original + b"  "):
            self.state.write_bytes(data)
            with self.assertRaisesRegex(ValueError, "invalid_history"):
                checkpoint(self.root, "save")
        self.assertEqual(len(checkpoint(self.root, "list")), 2)

    def test_no_history_for_missing_state(self):
        self.state.unlink()
        with self.assertRaises(OSError):
            checkpoint(self.root, "save")
        self.assertFalse((self.root / DB).exists())


class WorkbenchStorageTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.store = Store(tmp.name)
        self.addCleanup(self.store.close)
        self.store.create_case({"case_id": "TEST", "title": "test", "goal": "test"})

    def test_no_write_for_repeated_notes(self):
        expected = self.store.notes("TEST", "text")
        with patch.object(self.store, "write", wraps=self.store.write) as write:
            self.assertEqual(self.store.notes("TEST", " text "), expected)
            write.assert_not_called()
            self.assertEqual(self.store.notes("TEST", "text,")["notes"], "text,")
            write.assert_called_once()

    def test_export_limit_applies_to_total_uncompressed_bytes(self):
        app = SimpleNamespace(store=self.store)
        raw = Workbench.export(app, "TEST", "zip")[0]
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            size = sum(info.file_size for info in z.infolist())
        with patch("workbench.EXPORT_BYTES", size):
            Workbench.export(app, "TEST", "zip")
        with patch("workbench.EXPORT_BYTES", size - 1):
            with self.assertRaisesRegex(WorkbenchError, "export_size_limit"):
                Workbench.export(app, "TEST", "zip")

    def test_export_checks_case_once_and_verifies_exact_members(self):
        for i in range(5):
            self.store.add_artifact("TEST", "text", {"x": i}, source="test", limitations=[], evidence_id=f"E-{i}")
        app = SimpleNamespace(store=self.store)
        with patch.object(CASE_STATE, "validate_state", wraps=CASE_STATE.validate_state) as check:
            raw = Workbench.export(app, "TEST", "zip")[0]
            self.assertEqual(check.call_count, 1)
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            self.assertEqual(z.read("report.md"), self.store.report("TEST").encode("utf-8"))
            for i in range(5):
                name = f"E-{i}.json"
                self.assertEqual(z.read(name), self.store.path("cases", "TEST", name).read_bytes())
        self.store.path("cases", "TEST", "E-4.json").write_bytes(b"{}")
        for fmt in ("markdown", "zip"):
            with self.assertRaisesRegex(WorkbenchError, "artifact_hash_mismatch"):
                Workbench.export(app, "TEST", fmt)


class RevisionTests(unittest.TestCase):
    def setUp(self):
        import stage_revision
        self.stage = stage_revision
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.published, self.store = self.root / "source", self.root / "history"
        self.published.mkdir()
        (self.published / "earlier.zip").write_bytes(b"immutable archive")
        (self.published / "report.txt").write_bytes(b"one")
        self.control = self.published / "control.json"
        self.files = ["earlier.zip", "report.txt"]

    def snapshot(self):
        data = {"revision": "A", "files": [
            {"path": name, "sha256": self.stage.file_hash(self.published / name)} for name in self.files]}
        self.control.write_text(json.dumps(data), "utf-8")
        return self.stage.save(self.published, self.control.name, self.store)

    def test_revision_archive_reference_restore_and_replay(self):
        a = self.snapshot()
        self.assertEqual(a["archive_references"], 1)
        self.assertEqual(a["new_objects"], 1)
        self.assertEqual(self.snapshot()["new_file_bytes"], 0)
        (self.published / "report.txt").write_bytes(b"one,")
        b = self.snapshot()
        self.assertEqual(b["new_objects"], 1)
        for version, content in ((a, b"one"), (b, b"one,")):
            out = self.root / version["revision_hash"]
            self.stage.verify(self.published, self.store, version["revision_hash"], out)
            self.assertEqual((out / "report.txt").read_bytes(), content)
            self.assertEqual((out / "earlier.zip").read_bytes(), b"immutable archive")
            with self.assertRaises(FileExistsError):
                self.stage.verify(self.published, self.store, version["revision_hash"], out)
        (self.published / "earlier.zip").write_bytes(b"changed")
        with self.assertRaises(ValueError):
            self.stage.verify(self.published, self.store, a["revision_hash"])

    def test_reject_stale_input_duplicate_and_path_escape(self):
        self.snapshot()
        (self.published / "report.txt").write_bytes(b"changed")
        with self.assertRaises(ValueError):
            self.stage.save(self.published, "control.json", self.store)
        self.files.append("report.txt")
        with self.assertRaises(ValueError):
            self.snapshot()
        for name in ("../escape", "/escape", "C:/escape", "file:stream", "a\\..\\b"):
            with self.assertRaises(ValueError):
                self.stage.resolve_file(self.published, name)
