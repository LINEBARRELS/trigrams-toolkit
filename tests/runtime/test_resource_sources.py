"""Guide discovery retains current package and installed source ownership."""
from __future__ import annotations

import os
from unittest.mock import patch

from support import RuntimeCase, write_json
from trigrams_toolkit.handbook.guides import GuideCatalog
from trigrams_toolkit.installation.installation_sources import read_installation
from trigrams_toolkit.handbook.location import project_provider_root, sources_for_project


class GuideSourceTests(RuntimeCase):
    def test_core_uses_two_global_skills_for_the_selected_agent(self) -> None:
        import shutil
        root, env = self.install_core()
        project_skills = self.project / ".agents/skills"
        shutil.copytree(root, project_skills)
        with patch.dict(os.environ, {**env, "CLAUDE_CONFIG_DIR": str(self.root / "claude")}):
            packages = sources_for_project(self.project, self.schemas)
            self.assertEqual(sources_for_project(self.project, self.schemas, "claude-code"), {})
        catalog = GuideCatalog.discover(list(packages.values()), self.project, self.schemas)
        loaded = catalog.load("research")["resources"]
        self.assertEqual({catalog.resolve(item["resourceId"]).source for item in loaded},
                         {root / "principles", root / "workbook"})

    def test_project_guides_use_the_docs_package_declaration(self) -> None:
        local = self.project / "docs"
        write_json(local / "resources.json", {**self.manifest, "source": "project", "resourceRoots": []})
        self.assertEqual(project_provider_root(self.project), local)
        _, env = self.install_core()
        with patch.dict(os.environ, env):
            packages = sources_for_project(self.project, self.schemas)
        self.assertEqual(set(packages), {"core", "project"})

    def test_installed_judgements_use_only_the_dedicated_root(self) -> None:
        root, env = self.install_core()
        (root / "principles/judgements").rmdir()
        with patch.dict(os.environ, env):
            catalog = GuideCatalog(sources_for_project(self.project, self.schemas), self.schemas)
            self.assertIn("core:workbook:research", catalog.validate()["resourceIds"])
            misplaced = root / "principles/principles/judgements/mode/JUDGEMENT.md"
            misplaced.parent.mkdir(parents=True)
            misplaced.write_bytes(b"---\nquestion: When?\nbranches:\n- branchId: one\n  when: [Here]\n---\n")
            self.assert_code("invalid_schema", lambda: GuideCatalog(sources_for_project(self.project, self.schemas), self.schemas))

    def test_installed_judgement_root_can_link_to_storage_inside_its_skill(self) -> None:
        self.guide("style", "judgement", {"question": "Which?", "branches": [{"branchId": "one", "when": ["A"]}]})
        skills, env = self.install_core()
        declared = skills / "principles/judgements"
        storage = declared.with_name("definitions")
        declared.rename(storage)
        self.directory_link(declared, storage)
        with patch.dict(os.environ, env):
            catalog = GuideCatalog(sources_for_project(self.project, self.schemas), self.schemas)
            [loaded] = catalog.load("style")["resources"]
            self.assertEqual(loaded, {"resourceId": "core:judgement:style",
                                      "content": (storage / "style/JUDGEMENT.md").read_text(encoding="utf-8")})

    def test_installation_record_requires_current_structure(self) -> None:
        write_json(self.project / ".agents/harness.json", {"schemaVersion": 1, "extensions": []})
        error = self.assert_code("invalid_schema", lambda: read_installation(self.project, self.schemas))
        self.assertIn("Archive unsupported records", str(error))
