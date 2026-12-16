"""The package check must detect omissions and byte changes in each wheel."""
from __future__ import annotations

import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile

from scripts import check_package


# @plan-stub handbook-core-distribution-S02
class CoreDistributionTests(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.enterContext(patch.object(check_package, "ROOT", self.root))
        (self.root / "toolkit.json").write_text(
            json.dumps({"core": {"manifest": "docs/knowledge/resources.json"}}), encoding="utf-8")
        self.knowledge = self.root / "docs/knowledge"
        roots = ["judgements", "workbooks", "principles"]
        for name in roots:
            (self.knowledge / name).mkdir(parents=True)
        self.template = "workbooks/project-setup/assets/templates/.gitignore"
        self.contents = {
            "resources.json": json.dumps({"source": "core", "resourceRoots": roots}).encode(),
            self.template: b"generated/\r\n",
            "workbooks/project-setup/references/guide.md": b"Guide\n",
        }
        for name, data in self.contents.items():
            path = self.knowledge / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        (self.knowledge / "draft.md").write_bytes(b"private")

    def wheel(self, name: str, contents: dict[str, bytes]) -> Path:
        path = self.root / name
        with ZipFile(path, "w") as archive:
            for relative, data in contents.items():
                archive.writestr("trigrams_toolkit/resources/handbook/core/" + relative, data)
            for license_name in check_package.LICENSES:
                archive.writestr("example.dist-info/licenses/" + license_name, b"license")
        return path

    def test_checked_files_include_hidden_templates_and_exclude_drafts(self) -> None:
        wheel = self.wheel("release.whl", self.contents)
        check_package.verify_contents(wheel, None, None)
        missing = self.contents.copy()
        del missing[self.template]
        for name, changed in (("missing", missing), ("extra", {**self.contents, "draft.md": b"private"})):
            with self.subTest(case=name), self.assertRaises(AssertionError):
                check_package.verify_contents(self.wheel("release.whl", changed), None, None)

    def test_normalized_line_endings_in_either_wheel_are_rejected(self) -> None:
        good = self.wheel("good.whl", self.contents)
        bad = self.wheel("bad.whl", {**self.contents, self.template: b"generated/\n"})
        for first, second in ((good, bad), (bad, good)):
            with self.subTest(wheel=first.name), self.assertRaisesRegex(AssertionError, ".gitignore"):
                check_package.verify_contents(first, None, second)
