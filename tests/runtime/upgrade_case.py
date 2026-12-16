"""Public command sequence shared by the release baseline and upgrade rehearsals."""
from __future__ import annotations

import json
from pathlib import Path


# @plan-stub handbook-core-distribution-S01
def begin_project(project: Path, invoke) -> None:
    """Create the old project through real commands, including an active task."""
    preview = invoke("harness-install", ["install", "preview", "--input", "-"],
                     {"extensions": ["toolkit-maintenance"]})["data"]
    invoke("harness-install", ["install", "apply", "--input", "-", "--request-id", "req_upgrade",
                               "--expected-revision", "0"],
           {"preview": preview, "confirmedBy": {"kind": "human", "id": "acceptance"}})
    invoke("project-state", ["register", "module", "Inventory", "--id", "module_inventory"])
    invoke("project-state", ["register", "feature", "Stock", "--id", "feature_stock",
                             "--module", "module_inventory"])
    docs = project / "docs"
    draft = docs / "research/principle-drafts/programming-workflow/define-contracts-before-implementation.md"
    draft.parent.mkdir(parents=True)
    draft.write_text("---\ndescription: Local scope.\njudgementBranches:\n"
                     "- judgement: codebase-change-strategy\n  branchId: preserve-boundary\n"
                     "---\n# Local principle\n", encoding="utf-8")
    invoke("handbook", ["import-principle", str(draft), "--scope", draft.parent.name, "--name", draft.stem])
    manifest = docs / "resources.json"
    declaration = json.loads(manifest.read_text(encoding="utf-8"))
    declaration["resourceRoots"].append("knowledge/workbooks")
    manifest.write_text(json.dumps(declaration), encoding="utf-8")
    local = docs / "knowledge/workbooks/stock/WORKBOOK.md"
    local.parent.mkdir(parents=True)
    local.write_text("---\nname: Stock\ndescription: Inventory changes.\nincludes:\n"
                     "- core:workbook:programming-development\n"
                     "- toolkit-maintenance:workbook:maintenance-extension\n"
                     "- project:principle:programming-workflow/define-contracts-before-implementation\n"
                     "---\n# Local workbook\n", encoding="utf-8")
    plan = docs / "plans/stock"
    task = plan / "tasks/T01"
    task.mkdir(parents=True)
    (plan / "summary.md").write_text("# Goal\nUse core:workbook:programming-development.\n", encoding="utf-8")
    (task / "task.md").write_text("# Task\nDeliver the change and verification.\n", encoding="utf-8")
    invoke("plan-toolkit", ["validate", str(plan), "--sync"])
    invoke("plan-toolkit", ["mark", str(plan), "T01", "doing"])
    (project / "AGENTS.md").write_text("Local edits. Use project:workbook:stock.\n", encoding="utf-8")


# @plan-stub handbook-core-distribution-S01
# @plan-stub handbook-core-distribution-S06
def observations(project: Path, invoke) -> dict:
    """Compare in place. Core location is the one expected source change."""
    validated = invoke("handbook", ["validate"])
    sources = validated.pop("checkedSources")
    assert len(sources) == 3, sources
    preview = invoke("harness-install", ["install", "preview", "--input", "-"], {})["data"]
    del preview["operationId"]
    return {
        "sources": sorted(path for path in sources if Path(path).is_relative_to(project)),
        "catalog": validated,
        "scopes": invoke("handbook", ["scopes"]),
        "menu": invoke("handbook", ["list"]),
        "batch": invoke("handbook", ["load", "stock", "core:workbook:programming-development",
                                     "project-setup", "core:judgement:codebase-change-strategy"]),
        "ambiguous": invoke("handbook", ["load", "programming-workflow/define-contracts-before-implementation"],
                            ok=False),
        "state": invoke("project-state", ["validate"]),
        "preview": preview,
        "task": invoke("plan-toolkit", ["inspect", str(project / "docs/plans/stock")]),
    }


# @plan-stub handbook-core-distribution-S06
def project_files(project: Path) -> dict[str, bytes]:
    """Track just the disposable project, including hidden records and user edits."""
    return {path.relative_to(project).as_posix(): path.read_bytes()
            for path in project.rglob("*") if path.is_file()}
