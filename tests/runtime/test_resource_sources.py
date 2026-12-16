"""Guide discovery retains current package and installed source ownership."""
from __future__ import annotations

import os
from unittest.mock import patch

from support import RuntimeCase, write_json
from trigrams_toolkit.handbook.core import core_package
from trigrams_toolkit.handbook.guides import GuideCatalog
from trigrams_toolkit.installation.installation_sources import read_installation
from trigrams_toolkit.handbook.location import project_provider_root, sources_for_project


# @plan-stub handbook-core-distribution-S03
class GuideSourceTests(RuntimeCase):
    def test_packaged_core_ignores_global_and_project_skills_and_unowned_manifests(self) -> None:
        root, env = self.install_core()
        for home in (self.root / "profile", self.project):
            for agent in (".agents", ".claude"):
                for skill in ("principles", "workbook"):
                    path = home / agent / "skills" / skill / "SKILL.md"
                    path.parent.mkdir(parents=True)
                    path.write_text("Broken residual Skill.", encoding="utf-8")
        self.core_library(self.project / "docs/knowledge")
        write_json(self.project / "toolkit.json", {"name": "trigrams-toolkit", "schema_version": 1,
                   "core": {"tools": "src/trigrams_toolkit", "manifest": "docs/knowledge/resources.json"}})
        with patch.dict(os.environ, {**env, "CLAUDE_CONFIG_DIR": str(self.root / "profile/.claude")}):
            for agent in (None, "codex", "claude-code", "pi"):
                packages = sources_for_project(self.project, self.schemas, agent)
                self.assertEqual(set(packages), {"core"})
                catalog = GuideCatalog(packages, self.schemas)
                self.assertEqual(catalog.validate()["checkedSources"], [str(root)])
                self.assertEqual(catalog.resolve("research").source, root)
            self.assert_code("invalid_arguments", lambda: sources_for_project(self.project, self.schemas, "other"))

    def test_cli_source_is_live_and_the_target_checkout_has_priority(self) -> None:
        checkout = self.root / "checkout"
        root = self.toolkit_checkout(checkout)
        module = checkout / "src/trigrams_toolkit/handbook/core.py"
        with patch("trigrams_toolkit.handbook.core.__file__", str(module)):
            self.assertEqual(core_package(self.project, self.schemas).root, root)
            workbook = root / "workbooks/research/WORKBOOK.md"
            workbook.write_text(workbook.read_text() + "Live edit.\n", encoding="utf-8")
            catalog = GuideCatalog(sources_for_project(self.project, self.schemas), self.schemas)
            self.assertIn("Live edit.", catalog.load("research")["resources"][-1]["content"])
            local = self.toolkit_checkout(self.project)
            self.assertEqual(core_package(self.project, self.schemas).root, local)
            (local / "resources.json").unlink()
            self.assert_code("invalid_schema", lambda: core_package(self.project, self.schemas))

    def test_project_guides_use_the_docs_package_declaration(self) -> None:
        local = self.project / "docs"
        write_json(local / "resources.json", {**self.manifest, "source": "project", "resourceRoots": []})
        self.assertEqual(project_provider_root(self.project), local)
        _, env = self.install_core()
        with patch.dict(os.environ, env):
            packages = sources_for_project(self.project, self.schemas)
        self.assertEqual(set(packages), {"core", "project"})

    def test_installed_judgements_use_only_the_dedicated_root(self) -> None:
        root, _ = self.install_core()
        misplaced = root / "principles/judgements/mode/JUDGEMENT.md"
        misplaced.parent.mkdir(parents=True)
        misplaced.write_bytes(b"---\nquestion: When?\nbranches:\n- branchId: one\n  when: [Here]\n---\n")
        self.assert_code("invalid_schema", lambda: GuideCatalog(sources_for_project(self.project, self.schemas), self.schemas))

    def test_core_resource_roots_cannot_link_to_another_tree(self) -> None:
        root, _ = self.install_core()
        declared = root / "judgements"
        declared.rmdir()
        self.directory_link(declared, self.package / "judgements")
        self.assert_code("path_outside_root", lambda: sources_for_project(self.project, self.schemas))

    def test_installation_record_requires_current_structure(self) -> None:
        write_json(self.project / ".agents/harness.json", {"schemaVersion": 1, "extensions": []})
        error = self.assert_code("invalid_schema", lambda: read_installation(self.project, self.schemas))
        self.assertIn("Archive unsupported records", str(error))
