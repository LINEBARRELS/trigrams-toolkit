"""Protect the generated, backwards-compatible Skill copies and nearby local files."""
from __future__ import annotations

import ctypes
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts import core_skills
from source_fixture import ROOT, directory_link


# @plan-stub handbook-core-distribution-S05
class CoreSkillTests(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.library = self.root / "docs/knowledge"
        for name in ("principles", "judgements", "workbooks"):
            (self.library / name).mkdir(parents=True)
        (self.library / "resources.json").write_bytes((ROOT / "docs/knowledge/resources.json").read_bytes())
        template = "workbooks/project-setup/assets/templates/.ignore"
        self.source = self.library / template
        self.target = self.root / "skills/workbook" / template
        self.source.parent.mkdir(parents=True)
        self.source.write_bytes(b"original\r\n")
        self.assertFalse(self.target.exists())
        self.assertEqual(len(core_skills.skill_changes(self.root)), 2)
        self.assertFalse(self.target.exists())
        core_skills.sync_core_skills(self.root)
        self.assertEqual(self.target.read_bytes(), b"original\r\n")
        self.assertEqual(core_skills.sync_core_skills(self.root), [])
        self.receipt = self.root / core_skills.RECEIPT
        self.receipt.unlink()
        committed = {path: path.read_bytes() for path in self.root.rglob("*") if path.is_file()}
        self.enterContext(patch.object(core_skills, "_committed", side_effect=lambda root, path: committed.get(path)))

    def test_update_and_create_only_generated_materials(self) -> None:
        entry = self.root / "skills/workbook/SKILL.md"
        entry.write_bytes(b"keep")
        self.source.write_bytes(b"edited\n")
        (self.library / "principles/added.txt").write_bytes(b"new")
        self.assertEqual(len(core_skills.sync_core_skills(self.root)), 2)
        self.assertEqual(self.target.read_bytes(), b"edited\n")
        self.assertEqual((self.root / "skills/principles/principles/added.txt").read_bytes(), b"new")
        self.assertEqual(entry.read_bytes(), b"keep")

    def test_repeated_edits_allow_refresh_but_protect_local_changes(self) -> None:
        for data in (b"first", b"second"):
            self.source.write_bytes(data)
            self.assertEqual(len(core_skills.sync_core_skills(self.root)), 1)
            self.assertEqual(self.target.read_bytes(), data)
        self.target.write_bytes(b"local")
        self.source.write_bytes(b"third")
        with self.assertRaisesRegex(ValueError, "locally modified"):
            core_skills.sync_core_skills(self.root)
        self.assertEqual(self.target.read_bytes(), b"local")

    def test_damaged_or_missing_receipt_cannot_authorize_removal(self) -> None:
        self.source.write_bytes(b"pending")
        core_skills.sync_core_skills(self.root)
        self.source.unlink()
        self.receipt.write_bytes(b"{")
        for exists in (True, False):
            if not exists:
                self.receipt.unlink()
            with self.subTest(receipt=exists), self.assertRaisesRegex(ValueError, "locally modified"):
                core_skills.sync_core_skills(self.root)
            self.assertEqual(self.target.read_bytes(), b"pending")

    def test_retire_only_the_previously_committed_copy(self) -> None:
        self.source.unlink()
        self.assertEqual(len(core_skills.sync_core_skills(self.root)), 1)
        self.assertFalse(self.target.exists())

    def test_conflict_stops_before_writing_other_files(self) -> None:
        addition = self.library / "principles/new.md"
        addition.write_bytes(b"new")
        for path in (self.target.with_name("private.md"), self.target):
            with self.subTest(file=path.name):
                path.write_bytes(b"local")
                with self.assertRaisesRegex(ValueError, "locally modified"):
                    core_skills.sync_core_skills(self.root)
                self.assertEqual(path.read_bytes(), b"local")
                self.assertFalse((self.root / "skills/principles/principles/new.md").exists())
                path.unlink()

    @unittest.skipUnless(os.name == "nt", "Windows 8.3 names")
    def test_short_directory_name_is_not_a_link(self) -> None:
        directory = self.root / "Long release directory"
        directory.mkdir()
        buffer = ctypes.create_unicode_buffer(32768)
        if not ctypes.windll.kernel32.GetShortPathNameW(str(directory), buffer, len(buffer)):
            raise ctypes.WinError()
        short = Path(buffer.value)
        if short == directory:
            self.skipTest("8.3 names are disabled on the temporary volume")
        manifest = directory / "toolkit.json"
        manifest.write_bytes(b"{}")
        self.assertEqual(core_skills.unlinked(short / manifest.name).read_bytes(), b"{}")

    def test_linked_directory_never_writes_outside_skill_tree(self) -> None:
        other = self.root / "other"
        other.mkdir()
        link = self.target.parent / "linked"
        with directory_link(link, other):
            with self.assertRaisesRegex(ValueError, "Linked"):
                core_skills.unlinked(link / "missing" / "resources.json")
            with self.assertRaisesRegex(ValueError, "Linked"):
                core_skills.sync_core_skills(self.root)
        self.assertEqual(list(other.iterdir()), [])
