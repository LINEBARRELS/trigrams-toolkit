"""Approved drafts enter the real project discovery chain without losing inputs."""
from __future__ import annotations

import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
from unittest.mock import patch

from support import ROOT, RuntimeCase, write_json
from trigrams_toolkit.shared.files import atomic_create, atomic_write
from trigrams_toolkit.handbook.principle_import import import_principle

CLI = ROOT / "tests/runtime/resource_cli.py"
DRAFT = b"---\ndescription: Use evidence when choosing a design.\n---\n\n# Evidence\nChoose from observed behavior.\n"


class PrincipleImportCliTests(RuntimeCase):
    def setUp(self) -> None:
        super().setUp()
        binary = self.root / "bin"
        binary.mkdir()
        self.core, environment = self.install_core()
        self.environment = {**os.environ, **environment, "PATH": str(binary) + os.pathsep + os.environ.get("PATH", ""),
                            "PYTHONDONTWRITEBYTECODE": "1"}
        self.declaration = self.project / "docs/resources.json"
        self.entry = self.project / "docs/knowledge/principles/design/use-evidence/PRINCIPLE.md"

    def cli(self, *arguments: str, cwd: Path | None = None, ok: bool = True) -> dict:
        process = subprocess.run([sys.executable, "-B", str(CLI), *arguments], cwd=cwd or self.project,
                                 capture_output=True, encoding="utf-8", env=self.environment, timeout=30)
        self.assertEqual(process.returncode, 0 if ok else 1, process.stdout + process.stderr)
        result = json.loads(process.stdout)
        self.assertNotIn("ok", result)
        self.assertEqual("error" in result, not ok, result)
        return result

    def draft(self, relative: str = "approved.notes", raw: bytes = DRAFT) -> Path:
        path = self.project / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
        return path

    def import_draft(self, path: Path, *options: str, ok: bool = True) -> dict:
        return self.cli("import-principle", str(path), "--scope", "design", "--name", "use-evidence", *options, ok=ok)

    def test_first_import_retains_bytes_and_closes_all_four_read_commands(self) -> None:
        raw = b"\xef\xbb\xbf" + DRAFT.replace(b"\n", b"\r\n")
        draft = self.draft("docs/research/principle-drafts/arbitrary-name.txt", raw)
        self.assertNotIn("project:principle:design/use-evidence", self.cli("validate")["resourceIds"])
        result = self.import_draft(draft)
        self.assertEqual(result, {"resourceId": "project:principle:design/use-evidence",
                                  "entryPath": str(self.entry), "operation": "created"})
        self.assertEqual(draft.read_bytes(), raw)
        self.assertEqual(self.entry.read_bytes(), raw)
        self.assertEqual(json.loads(self.declaration.read_bytes()), {
            "schemaVersion": 1, "source": "project", "version": "1.0.0",
            "resourceRoots": ["knowledge/principles"], "install": []})
        self.assertIn("design", self.cli("scopes", "--kind", "principle")["scopes"])
        self.assertEqual(self.cli("list", "--kind", "principle", "--scope", "design")["resources"], [
            {"resourceId": result["resourceId"], "description": "Use evidence when choosing a design."}])
        loaded = self.cli("load", result["resourceId"])
        self.assertEqual(loaded["resources"][0]["content"], DRAFT.decode())
        self.assertIn(result["resourceId"], self.cli("validate")["resourceIds"])
        self.assertEqual(set(self.cli("validate")["checkedSources"]), {str(self.core), str(self.project / "docs")})

    def test_checkout_import_replaces_only_the_owned_entry_and_keeps_the_manifest(self) -> None:
        library = self.toolkit_checkout(self.project)
        index = library / "resources.json"
        before = index.read_bytes(), index.stat().st_mtime_ns
        expected = "core:principle:design/use-evidence"
        source = self.draft()
        result = self.import_draft(source)
        self.assertEqual(result, {"resourceId": expected, "entryPath": str(self.entry), "operation": "created"})
        self.assertEqual(self.cli("locate", "design/use-evidence"),
                         {"resourceId": expected, "entryPath": str(self.entry)})
        self.assertEqual(self.cli("load", expected)["resources"][0]["content"], DRAFT.decode())
        self.assertEqual(self.import_draft(source, ok=False)["error"]["code"], "resource_conflict")
        source.write_bytes(b"---\ndescription: Bad.\njudgementBranches: [{judgement: missing, branchId: a}]\n---\nBody.")
        self.assertEqual(self.import_draft(source, "--replace", ok=False)["error"]["code"], "invalid_reference")
        self.assertEqual(self.entry.read_bytes(), DRAFT)
        source.write_bytes(DRAFT + b"Updated.\n")
        self.assertEqual(self.import_draft(source, "--replace")["operation"], "updated")
        self.assertEqual(self.cli("load", expected)["resources"][0]["content"], source.read_text())
        self.assertEqual(self.cli("validate")["checkedSources"], [str(library)])
        self.assertEqual((index.read_bytes(), index.stat().st_mtime_ns), before)
        self.assertFalse(self.declaration.exists())
        self.assertFalse((self.core / "principles/design").exists())

    def test_invalid_checkout_declarations_never_fall_back_or_publish(self) -> None:
        source = self.draft()
        index = self.toolkit_checkout(self.project) / "resources.json"
        manifest = json.loads(index.read_bytes())
        cases = ((b"{", "invalid_json"),
                 (json.dumps({**manifest, "source": "project"}).encode(), "identity_conflict"),
                 (json.dumps({**manifest, "resourceRoots": ["principles"]}).encode(), "invalid_schema"))
        for raw, code in cases:
            with self.subTest(code=code):
                index.write_bytes(raw)
                self.assertEqual(self.import_draft(source, ok=False)["error"]["code"], code)
                self.assertEqual(index.read_bytes(), raw)
                self.assertFalse(self.declaration.exists())
                self.assertFalse(self.entry.exists())

    def test_ordinary_project_with_a_core_named_file_keeps_project_identity(self) -> None:
        shadow = self.project / "docs/knowledge/resources.json"
        write_json(shadow, json.loads((self.core / "resources.json").read_bytes()))
        before = shadow.read_bytes()
        result = self.import_draft(self.draft())
        self.assertEqual(result["resourceId"], "project:principle:design/use-evidence")
        self.assertEqual(self.cli("locate", result["resourceId"])["entryPath"], str(self.entry))
        self.assertEqual(shadow.read_bytes(), before)
        self.assertEqual(self.cli("locate", "research")["entryPath"], str(self.core / "workbooks/research/WORKBOOK.md"))

    def test_packaged_core_cannot_become_an_import_destination(self) -> None:
        for cwd in (self.core, self.core.parents[2]):
            failure = self.cli("import-principle", str(self.draft()), "--scope", "design", "--name", "use-evidence",
                               cwd=cwd, ok=False)
            self.assertEqual(failure["error"]["code"], "path_outside_root")
            self.assertFalse((cwd / "docs").exists())

    def test_located_attachments_outlive_cli_and_broken_includes(self) -> None:
        workbook = self.core / "workbooks/research/WORKBOOK.md"
        workbook.write_bytes(b"---\nname: Research\ndescription: Study.\nincludes: [core:workbook:missing]\n---\n")
        reference = workbook.parent / "references/.ignore"
        reference.parent.mkdir()
        reference.write_bytes(b"sample")
        result = self.cli("locate", "research", "--agent", "claude-code")
        path = Path(result["entryPath"])
        self.assertEqual(path, workbook)
        self.assertTrue(path.is_file())
        self.assertEqual((path.parent / "references/.ignore").read_bytes(), b"sample")
        self.assertEqual(self.cli("load", "research", ok=False)["error"]["code"], "invalid_reference")

    def test_existing_custom_resources_and_declaration_fields_survive_another_import(self) -> None:
        self.import_draft(self.draft())
        workbook = self.project / "docs/manuals/research/WORKBOOK.md"
        workbook.parent.mkdir(parents=True)
        workbook.write_text("---\nname: Research\ndescription: Follow sources.\n---\n# Research\n", encoding="utf-8")
        manifest = {"schemaVersion": 1, "source": "project", "version": "2.4.6",
                    "resourceRoots": ["manuals", "knowledge/principles"],
                    "install": [{"source": "skills/local", "target": ".agents/skills/local"}]}
        write_json(self.declaration, manifest)
        before = self.declaration.read_bytes(), self.declaration.stat().st_mtime_ns
        second = self.draft("second.md", DRAFT.replace(b"Evidence", b"Second"))
        result = self.cli("import-principle", str(second), "--scope", "design", "--name", "second")
        self.assertEqual((self.declaration.read_bytes(), self.declaration.stat().st_mtime_ns), before)
        self.assertEqual(json.loads(self.declaration.read_bytes()), manifest)
        [loaded] = self.cli("load", "project:workbook:research")["resources"]
        self.assertEqual(loaded, {"resourceId": "project:workbook:research", "content": workbook.read_text(encoding="utf-8")})
        self.assertEqual(len(self.cli("list", "--kind", "principle", "--scope", "design")["resources"]), 2)
        self.assertIn(result["resourceId"], self.cli("validate")["resourceIds"])

    def test_create_conflict_explicit_replace_missing_replace_and_same_file(self) -> None:
        draft = self.draft()
        self.import_draft(draft)
        before = self.declaration.read_bytes(), self.entry.read_bytes()
        revised = self.draft("revised.md", DRAFT.replace(b"observed behavior", b"verified results"))
        conflict = self.import_draft(revised, ok=False)
        self.assertEqual(conflict["error"]["code"], "resource_conflict")
        self.assertEqual((self.declaration.read_bytes(), self.entry.read_bytes()), before)
        updated = self.import_draft(revised, "--replace")
        self.assertEqual(updated["operation"], "updated")
        self.assertEqual(self.entry.read_bytes(), revised.read_bytes())
        self.assertEqual(draft.read_bytes(), DRAFT)
        missing = self.cli("import-principle", str(revised), "--scope", "design", "--name", "absent", "--replace", ok=False)
        self.assertEqual(missing["error"]["code"], "invalid_reference")
        self.assertFalse(self.entry.parent.parent.joinpath("absent").exists())
        same = self.import_draft(self.entry, "--replace", ok=False)
        self.assertEqual(same["error"]["code"], "invalid_arguments")
        self.assertEqual(self.declaration.read_bytes(), before[0])

    def test_invalid_tokens_and_missing_or_directory_sources_fail_before_writes(self) -> None:
        draft = self.draft()
        for scope, name in (("Design", "rule"), ("design", "bad--name"), ("../design", "rule")):
            with self.subTest(scope=scope, name=name):
                result = self.cli("import-principle", str(draft), "--scope", scope, "--name", name, ok=False)
                self.assertEqual(result["error"]["code"], "invalid_arguments")
        for source in (self.project / "missing.md", self.project):
            with self.subTest(source=source):
                self.assertEqual(self.import_draft(source, ok=False)["error"]["code"], "invalid_reference")
        self.assertFalse(self.declaration.exists())
        self.assertFalse(self.entry.parent.exists())

    def test_invalid_drafts_fail_before_declaration_or_entry_writes(self) -> None:
        cases = [b"No metadata", b"---\ndescription: Rule.\nincludes: []\n---\nBody\n",
                 b"---\ndescription: Rule.\nname: Extra\n---\nBody\n",
                 b"---\ndescription: Rule.\n---\n \t\n", DRAFT + b"\xff",
                 b"---\ndescription: First\ndescription: Duplicate\n---\nBody\n"]
        for raw in cases:
            with self.subTest(raw=raw):
                source = self.draft(raw=raw)
                self.assertEqual(self.import_draft(source, ok=False)["error"]["code"], "invalid_schema")
                self.assertEqual(source.read_bytes(), raw)
                self.assertFalse(self.declaration.exists())
                self.assertFalse(self.entry.parent.exists())

    def test_damaged_or_conflicting_packages_are_preserved_before_writes(self) -> None:
        draft = self.draft()
        valid = {"schemaVersion": 1, "source": "project", "version": "1.0.0", "resourceRoots": [], "install": []}
        cases = [(b"broken JSON", "invalid_json"),
                 (json.dumps({**valid, "version": "bad"}).encode(), "invalid_schema"),
                 (json.dumps({**valid, "source": "other"}).encode(), "identity_conflict"),
                 (json.dumps({**valid, "resourceRoots": ["knowledge/principles/design"]}).encode(), "resource_conflict")]
        self.declaration.parent.mkdir()
        for raw, code in cases:
            with self.subTest(code=code):
                self.declaration.write_bytes(raw)
                self.assertEqual(self.import_draft(draft, ok=False)["error"]["code"], code)
                self.assertEqual(self.declaration.read_bytes(), raw)
                self.assertFalse(self.entry.parent.exists())

    def test_draft_paths_and_output_use_the_current_project_root(self) -> None:
        source = self.draft("src/local.txt")
        result = self.cli("import-principle", "src/local.txt", "--scope", "design", "--name", "use-evidence")
        self.assertEqual(result["entryPath"], str(self.entry))
        self.assertFalse((source.parent / "docs").exists())
        other = self.root / "other-project"
        other.mkdir()
        result = self.cli("import-principle", str(source), "--scope", "design", "--name", "use-evidence", cwd=other)
        self.assertEqual(result["entryPath"], str(other / "docs/knowledge/principles/design/use-evidence/PRINCIPLE.md"))
        self.assertEqual(source.read_bytes(), DRAFT)

    def test_external_docs_link_is_rejected_before_any_write(self) -> None:
        source = self.draft()
        outside = self.root / "outside"
        outside.mkdir()
        self.directory_link(self.project / "docs", outside)
        error = self.import_draft(source, ok=False)["error"]
        self.assertEqual(error["code"], "path_outside_root")
        self.assertEqual(self.cli("scopes", ok=False)["error"]["code"], "path_outside_root")
        self.assertEqual(list(outside.iterdir()), [])

    def test_obstructed_target_fails_before_publication(self) -> None:
        source = self.draft()
        obstruction = self.entry.parent
        obstruction.parent.mkdir(parents=True)
        obstruction.write_text("Obstructing file", encoding="utf-8")
        error = self.import_draft(source, ok=False)["error"]
        self.assertEqual(error["code"], "io_error")
        self.assertNotIn("current", error)
        self.assertFalse(self.declaration.exists())
        self.assertEqual(obstruction.read_text(), "Obstructing file")
        self.assertEqual(source.read_bytes(), DRAFT)

    def test_known_catalog_errors_are_reported_before_publishing_either_file(self) -> None:
        source = self.draft()
        write_json(self.declaration, {"schemaVersion": 1, "source": "project", "version": "1.0.0",
                                      "resourceRoots": ["workbooks"], "install": []})
        before = self.declaration.read_bytes()
        broken = self.project / "docs/workbooks/broken/WORKBOOK.md"
        broken.parent.mkdir(parents=True)
        broken.write_text("Invalid existing guide", encoding="utf-8")
        error = self.import_draft(source, ok=False)["error"]
        self.assertEqual(error["code"], "invalid_schema")
        self.assertNotIn("current", error)
        self.assertFalse(self.entry.exists())
        self.assertEqual(self.declaration.read_bytes(), before)

    def test_judgement_import_checks_the_new_header_before_create_and_replace(self) -> None:
        definition = self.core / "judgements/boundary/JUDGEMENT.md"
        definition.parent.mkdir(parents=True)
        definition.write_bytes(b"---\nquestion: Which boundary?\nbranches:\n"
                               b"- branchId: isolated\n  when: [External contract]\n---\n")
        raw = b"---\ndescription: Isolate the dependency.\njudgementBranches:\n" \
              b"- judgement: boundary\n  branchId: isolated\n---\n\n# Isolation\n"
        bad = self.draft("bad.md", raw.replace(b"isolated", b"unknown"))
        error = self.import_draft(bad, ok=False)["error"]
        self.assertEqual(error["code"], "invalid_reference")
        self.assertIn("boundary/unknown", error["message"])
        self.assertFalse(self.declaration.exists())
        self.assertFalse(self.entry.parent.exists())

        approved = self.draft("valid.md", raw)
        imported = self.import_draft(approved)
        menu = self.cli("list", "--kind", "principle", "--scope", "design")
        self.assertEqual(menu, {"resources": [], "judgements": [
            {"question": "Which boundary?", "branches": [{"when": ["External contract"], "resources": [
                {"resourceId": imported["resourceId"], "description": "Isolate the dependency."}]}]}]})
        before = self.declaration.read_bytes()
        rejected = self.import_draft(bad, "--replace", ok=False)["error"]
        self.assertEqual(rejected["code"], "invalid_reference")
        self.assertNotIn("current", rejected)
        self.assertEqual((self.declaration.read_bytes(), self.entry.read_bytes()), (before, raw))
        self.assertEqual(self.cli("list", "--kind", "principle", "--scope", "design"), menu)
        self.assertIn(imported["resourceId"], self.cli("validate")["resourceIds"])

        self.entry.write_bytes(b"---\ndescription: Old.\ndecision: old\nquestion: Why?\nsuitable: [Old]\n---\nBody\n")
        self.assertEqual(self.import_draft(approved, "--replace")["operation"], "updated")
        self.assertEqual(self.entry.read_bytes(), raw)

    def test_newly_exposed_duplicate_identity_is_rejected_before_writing_declaration(self) -> None:
        duplicate = self.project / "docs/knowledge/principles/nested/principles/design/use-evidence/PRINCIPLE.md"
        duplicate.parent.mkdir(parents=True)
        duplicate.write_bytes(DRAFT)
        error = self.import_draft(self.draft(), ok=False)["error"]
        self.assertEqual(error["code"], "resource_conflict")
        self.assertFalse(self.entry.exists())
        self.assertFalse(self.declaration.exists())

    def test_unrelated_broken_workbook_include_does_not_block_import(self) -> None:
        workbook = self.core / "workbooks/research/WORKBOOK.md"
        workbook.write_bytes(b"---\nname: Research\ndescription: Study.\nincludes: [core:workbook:missing]\n---\n")
        self.assertEqual(self.import_draft(self.draft())["operation"], "created")
        self.assertEqual(self.cli("validate", ok=False)["error"]["code"], "invalid_reference")

    def test_import_through_linked_scope_uses_the_discovered_logical_identity(self) -> None:
        scope = self.entry.parent.parent
        scope.parent.mkdir(parents=True)
        storage = self.project / "docs/maintained-entries"
        storage.mkdir()
        self.directory_link(scope, storage)
        source = self.draft()
        first = self.import_draft(source)
        self.assertEqual(first["resourceId"], "project:principle:design/use-evidence")
        source.write_bytes(DRAFT + b"Revised.\n")
        self.assertEqual(self.import_draft(source, "--replace")["operation"], "updated")
        self.assertEqual(self.entry.read_bytes(), source.read_bytes())
        [loaded] = self.cli("load", first["resourceId"])["resources"]
        self.assertEqual(loaded, {"resourceId": first["resourceId"], "content": source.read_text(encoding="utf-8")})


class PrincipleImportFailureTests(RuntimeCase):
    def setUp(self) -> None:
        super().setUp()
        self.source = self.project / "draft.md"
        self.source.write_bytes(DRAFT)
        self.entry = self.project / "docs/knowledge/principles/design/evidence/PRINCIPLE.md"
        self.core, environment = self.install_core()
        profile = patch.dict(os.environ, environment)
        profile.start()
        self.addCleanup(profile.stop)

    def run_import(self):
        return import_principle(self.project, self.source, "design", "evidence", self.schemas)

    def test_declaration_failure_current_is_merged_with_unwritten_entry(self) -> None:
        with patch("trigrams_toolkit.handbook.project_resources.atomic_write", side_effect=OSError("Injected declaration failure")):
            error = self.assert_code("io_error", self.run_import)
        self.assertFalse(error.current["packageWritten"])
        self.assertFalse(error.current["entryWritten"])
        self.assertEqual(error.current["entryPath"], str(self.entry))
        self.assertFalse(self.entry.exists())

    def test_failure_after_body_publication_reports_the_confirmed_content(self) -> None:
        def publish_then_fail(path: Path, raw: bytes) -> None:
            atomic_write(path, raw)
            raise OSError("Injected post-publication failure")

        with patch("trigrams_toolkit.handbook.principle_import.atomic_create", side_effect=publish_then_fail):
            error = self.assert_code("io_error", self.run_import)
        self.assertTrue(error.current["packageWritten"])
        self.assertTrue(error.current["entryWritten"])
        self.assertEqual(self.entry.read_bytes(), DRAFT)
        self.assertEqual(self.source.read_bytes(), DRAFT)

    def test_competing_creator_keeps_its_entry_after_both_preflights(self) -> None:
        competing = DRAFT + b"Concurrent author.\n"

        def publish_after_competitor(path, raw):
            atomic_create(path, competing)
            atomic_create(path, raw)

        with patch("trigrams_toolkit.handbook.principle_import.atomic_create", side_effect=publish_after_competitor):
            failure = self.assert_code("resource_conflict", self.run_import)
        self.assertTrue(failure.current["packageWritten"])
        self.assertFalse(failure.current["entryWritten"])
        self.assertEqual(self.entry.read_bytes(), competing)

    def test_branch_removed_during_publication_reports_the_actual_discovery_failure(self) -> None:
        definition = self.core / "judgements/style/JUDGEMENT.md"
        definition.parent.mkdir(parents=True)
        original = b"---\nquestion: Which?\nbranches: [{branchId: pure, when: [Replay]}]\n---\n"
        definition.write_bytes(original)
        raw = b"---\ndescription: Replay.\njudgementBranches: [{judgement: style, branchId: pure}]\n---\nBody.\n"
        self.source.write_bytes(raw)

        def publish_then_change_branch(path: Path, content: bytes) -> None:
            atomic_create(path, content)
            definition.write_bytes(original.replace(b"pure", b"updated"))

        with patch("trigrams_toolkit.handbook.principle_import.atomic_create", side_effect=publish_then_change_branch):
            failure = self.assert_code("invalid_reference", self.run_import)
        self.assertTrue(failure.current["packageWritten"])
        self.assertTrue(failure.current["entryWritten"])
        self.assertEqual(self.entry.read_bytes(), raw)
