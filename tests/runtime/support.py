"""Independent package fixtures for read-only guide tests."""
from __future__ import annotations

import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

import yaml

ROOT = Path(__file__).resolve().parents[2]

from trigrams_toolkit.shared.errors import ProtocolError
from trigrams_toolkit.handbook.guides import GuideCatalog
from trigrams_toolkit.resources import schema_paths
from trigrams_toolkit.shared.schema import SchemaCatalog


def write_json(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")


def temporary_directory(prefix: str) -> tempfile.TemporaryDirectory:
    directory = ROOT / ".tmp"
    directory.mkdir(exist_ok=True)
    return tempfile.TemporaryDirectory(prefix=prefix, dir=directory)


class RuntimeCase(unittest.TestCase):
    def setUp(self) -> None:
        temporary = temporary_directory(prefix="handbook-")
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.project = self.root / "project"
        self.project.mkdir()
        self.package = self.root / "core"
        self.package.mkdir()
        self.schemas = SchemaCatalog(schema_paths())
        self.manifest = {"schemaVersion": 1, "source": "core", "version": "1.0.0",
                         "resourceRoots": ["guides", "principles", "judgements", "skills"], "install": []}
        (self.package / "judgements").mkdir()
        self.guide("research", "workbook", {"includes": ["core:principle:scale/limits"]})
        self.guide("programming", "workbook")
        self.guide("scale/limits", "principle")
        (self.package / "skills/example").mkdir(parents=True)
        (self.package / "skills/example/SKILL.md").write_text("No resource metadata.\n", encoding="utf-8")
        self.save_manifest()
        self.refresh()

    def guide(self, name: str, kind: str, fields: dict | None = None) -> Path:
        root = {"workbook": "guides", "principle": "principles", "judgement": "judgements"}[kind]
        path = self.package / root / name / (kind.upper() + ".md")
        path.parent.mkdir(parents=True, exist_ok=True)
        header = {} if kind == "judgement" else {"description": "Use " + name + "."}
        if kind == "workbook":
            header["name"] = name
        header.update(fields or {})
        path.write_text("---\n" + yaml.safe_dump(header, sort_keys=False) + "---\n\n# " + name + "\n", encoding="utf-8")
        return path

    def save_manifest(self) -> None:

        write_json(self.package / "resources.json", self.manifest)

    # @plan-stub handbook-core-distribution-S03
    def core_library(self, root: Path) -> Path:
        roots = ["principles", "judgements", "workbooks"]
        for directory in roots:
            source = "guides" if directory == "workbooks" else directory
            shutil.copytree(self.package / source, root / directory)
        write_json(root / "resources.json", {**self.manifest, "resourceRoots": roots})
        return root

    # @plan-stub handbook-core-distribution-S03
    def toolkit_checkout(self, project: Path) -> Path:
        cli = Path("src/trigrams_toolkit/handbook/cli.py")
        (project / cli.parent).mkdir(parents=True)
        shutil.copy2(ROOT / cli, project / cli)
        write_json(project / "toolkit.json", {"schema_version": 1, "name": "trigrams-toolkit",
                   "core": {"tools": "src/trigrams_toolkit", "manifest": "docs/knowledge/resources.json"}})
        return self.core_library(project / "docs/knowledge")

    # @plan-stub handbook-core-distribution-S03
    def install_core(self) -> tuple[Path, dict[str, str]]:
        """Use the same isolated wheel layout for in-process calls and CLI subprocesses."""
        package = self.root / "installed/trigrams_toolkit"
        shutil.copytree(ROOT / "src/trigrams_toolkit", package, ignore=shutil.ignore_patterns("__pycache__"))
        root = self.core_library(package / "resources/handbook/core")
        self.enterContext(patch("trigrams_toolkit.handbook.core.__file__", str(package / "handbook/core.py")))
        return root, {"PYTHONPATH": str(package.parent),
                      "USERPROFILE" if os.name == "nt" else "HOME": str(self.root / "profile")}

    def refresh(self) -> None:
        self.catalog = GuideCatalog.discover([self.package], self.project, self.schemas)

    def directory_link(self, link: Path, target: Path) -> None:
        if os.name == "nt":
            from _winapi import CreateJunction
            CreateJunction(str(target), str(link))
        else:
            link.symlink_to(target, target_is_directory=True)

    def assert_code(self, code: str, callback) -> ProtocolError:
        with self.assertRaises(ProtocolError) as failure:
            callback()
        self.assertEqual(failure.exception.code, code, str(failure.exception))
        return failure.exception
