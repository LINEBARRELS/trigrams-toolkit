"""Installed setup discovery and snapshot synchronization."""
from __future__ import annotations

import shutil
import unittest
from unittest.mock import patch

import test_installation as fixture
from source_fixture import directory_link, write_skill
from trigrams_toolkit.handbook.guides import GuideCatalog
from trigrams_toolkit.handbook.location import sources_for_project
from trigrams_toolkit.shared.serialization import read_json


class ExtensionSourceTests(unittest.TestCase):
    setUp = fixture.InstallationTests.setUp
    candidate = fixture.InstallationTests.candidate
    request = fixture.InstallationTests.request
    apply = fixture.InstallationTests.apply
    assert_code = fixture.InstallationTests.assert_code

    def catalog(self):
        return GuideCatalog(sources_for_project(self.project, self.schemas), self.schemas)

    # @plan-stub handbook-core-distribution-S04
    def test_snapshot_principles_share_core_judgements_with_preview_and_handbook(self):
        core = self.profile / ".agents/skills/principles"
        write_skill(core, "stale-copy")
        judgement = "core:judgement:codebase-change-strategy"
        definition = self.catalog().resolve(judgement)
        self.assertFalse(definition.path.is_relative_to(self.profile))
        manifest = read_json(self.extra / "extension.json")
        fixture.write(self.extra / "extension.json", {**manifest, "resourceRoots": ["principles", "workbooks"]})
        leaf = self.extra / "principles/design/adapter/PRINCIPLE.md"
        raw = (b"---\ndescription: Adapt service calls.\njudgementBranches:\n"
               b"- judgement: codebase-change-strategy\n  branchId: preserve-boundary\n---\n")
        fixture.write(leaf, raw.replace(b"preserve-boundary", b"missing"))
        self.assert_code("invalid_reference", self.candidate)
        self.assertFalse(self.snapshot.exists())

        fixture.write(leaf, raw)
        self.apply(self.candidate())
        catalog = self.catalog()
        menu, = catalog.list("principle", ["design"])["judgements"]
        self.assertEqual(menu["question"], definition.header["question"])
        branch = next(branch for branch in definition.header["branches"] if branch["branchId"] == "preserve-boundary")
        matching = next(item for item in menu["branches"] if item["when"] == branch["when"])
        self.assertIn({"resourceId": "extra:principle:design/adapter", "description": "Adapt service calls."},
                      matching["resources"])
        self.assertEqual(catalog.resolve(judgement).path, definition.path)
        self.assertTrue(catalog.resolve("design/adapter").path.is_relative_to(self.snapshot))

    def test_source_upgrade_is_visible_only_after_sync(self):
        self.apply(self.candidate())
        guide = self.extra / "workbooks/guide/WORKBOOK.md"
        fixture.write(guide, guide.read_bytes().replace(b"Initial", b"Updated"))
        manifest = read_json(self.extra / "extension.json")
        fixture.write(self.extra / "extension.json", {**manifest, "version": "2.0.0"})
        self.assertIn("Initial", self.catalog().load("guide")["resources"][0]["content"])
        self.assertEqual(self.catalog().packages["extra"].manifest["version"], "1.0.0")
        self.apply(self.candidate())
        self.assertIn("Updated", self.catalog().load("guide")["resources"][0]["content"])
        self.assertEqual(self.catalog().packages["extra"].manifest["version"], "2.0.0")
        self.extra.rename(self.root / "unavailable")
        self.assertIn("Updated", self.catalog().load("guide")["resources"][0]["content"])
        self.apply(self.candidate(extensions=[]))
        self.assertFalse(self.snapshot.exists())

    def test_providers_are_added_and_removed_independently(self):
        first = self.apply(self.candidate())
        other = self.project / ".agents/skills/extension-setup-other"
        write_skill(other, other.name)
        fixture.write(other / "assets/extension.json", {"schemaVersion": 1, "extension": "other",
                      "version": "1.0.0", "resourceRoots": [], "install": []})
        added = self.candidate(extensions=["extra", "other"])
        self.assertEqual(added.preview["baseRevision"], first["stateRevision"])
        self.assertFalse(any("/extra/" in change["path"] for change in added.preview["changes"]))
        self.apply(added)
        self.apply(self.candidate(extensions=["other"]))
        self.assertFalse(self.snapshot.exists())
        self.assertTrue(other.exists())
        self.assertEqual(set(self.catalog().packages), {"core", "other"})

    # @plan-stub handbook-core-distribution-S04
    def test_explicit_packages_only_override_core_when_supplied(self):
        guide = self.extra / "workbooks/guide/WORKBOOK.md"
        fixture.write(guide, b"---\nname: guide\ndescription: Fixture\nincludes: [core:workbook:project-setup]\n---\n")
        self.assertFalse(self.candidate(packages=[str(self.extra)]).preview["conflicts"])
        override = self.root / "override"
        fixture.write(override / "resources.json", {"schemaVersion": 1, "source": "core", "version": "1.0.0",
                                                  "resourceRoots": ["workbooks"], "install": []})
        fixture.write(override / "workbooks/custom/WORKBOOK.md", b"---\nname: custom\ndescription: Override\n---\n")
        sources = [str(override), str(self.extra)]
        with patch("trigrams_toolkit.installation.installation_candidate.core_package",
                   side_effect=AssertionError("explicit core must replace default discovery")):
            self.assert_code("invalid_reference", lambda: self.candidate(packages=sources))
            fixture.write(guide, guide.read_bytes().replace(b"project-setup", b"custom"))
            self.apply(self.candidate(packages=sources))
        self.assert_code("invalid_reference", lambda: self.candidate(packages=[str(self.extra)]))
        self.assert_code("missing_capability", lambda: self.candidate(packages=[str(override)]))

    def test_missing_scope_wrong_identity_ambiguous_copy_and_supported_link(self):
        self.assert_code("missing_capability", lambda: self.candidate(agent="claude-code"))
        host = self.project / ".claude/skills/extension-setup-extra"
        host.parent.mkdir(parents=True)
        shutil.copytree(self.extra.parent, host)
        self.assertEqual(self.candidate(agent="claude-code").preview["conflicts"], [])
        fixture.write(host / "assets/workbooks/guide/references/check.md", b"Other source")
        self.assert_code("resource_conflict", lambda: self.candidate(agent="claude-code"))
        shutil.rmtree(host)
        manifest = read_json(self.extra / "extension.json")
        fixture.write(self.extra / "extension.json", {**manifest, "extension": "other"})
        self.assert_code("identity_conflict", self.candidate)
        fixture.write(self.extra / "extension.json", {**manifest, "resourceRoots": ["skills"]})
        self.assert_code("invalid_reference", self.candidate)
        fixture.write(self.extra / "extension.json", manifest)
        with directory_link(host, self.extra.parent):
            self.assertEqual(self.candidate(agent="claude-code").preview["conflicts"], [])
            with directory_link(self.extra / "workbooks/escape", self.root):
                self.assert_code("path_outside_root", self.candidate)


if __name__ == "__main__":
    unittest.main()
