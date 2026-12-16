"""Run the migration baseline from local release tags without changing checkout or user state."""
from __future__ import annotations

from io import BytesIO
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from zipfile import ZipFile

from runtime.upgrade_case import begin_project, observations
from source_fixture import ROOT, offline_global_skills


def _export(root: Path, tag: str, *paths: str) -> None:
    archive = subprocess.check_output(["git", "archive", "--format=zip", tag, "--", *paths], cwd=ROOT)
    with ZipFile(BytesIO(archive)) as files:
        files.extractall(root)


# @plan-stub handbook-core-distribution-S01
def core_files(skills: Path) -> dict[str, bytes]:
    """Key the released files by their paths inside the three knowledge roots."""
    return {path.relative_to(owner).as_posix(): path.read_bytes()
            for owner, folder in ((skills / "principles", "principles"), (skills / "principles", "judgements"),
                                  (skills / "workbook", "workbooks"))
            for path in (owner / folder).rglob("*") if path.is_file()}


# @plan-stub handbook-core-distribution-S01
class UpgradeBaseline:
    def __init__(self, root: Path) -> None:
        release = root / "release"
        self.project = root / "project"
        self.skills = root / "profile/.agents/skills"
        self.env = {**os.environ, **offline_global_skills(root), "PYTHONPATH": str(release / "src")}
        setup = "extensions/toolkit-maintenance/skills"
        _export(release, "vcli-0.7.0", "src/trigrams_toolkit")
        _export(release, "v0.9.0", "skills/principles", "skills/workbook", setup)
        shutil.copytree(release / setup, self.project / ".agents/skills")
        shutil.copytree(release / "skills", self.skills, dirs_exist_ok=True)
        self.assets = core_files(self.skills)
        _export(root / "baseline", "f9d5f65570ea", "skills/principles", "skills/workbook")
        assert self.assets == core_files(root / "baseline/skills")
        assert len(self.assets) == 66
        begin_project(self.project, self.invoke)
        self.expected = observations(self.project, self.invoke)
        assert self.expected["task"]["data"]["tasks"]["T01"]["status"] == "doing"
        assert self.expected["ambiguous"]["error"]["code"] == "resource_conflict"
        assert sum(i.startswith("core:") for i in self.expected["catalog"]["resourceIds"]) == 55

    def invoke(self, tool: str, arguments: list[str], data: dict | None = None, *, ok: bool = True) -> dict:
        modules = {"project-state": "state.cli", "plan-toolkit": "plan.cli",
                   "handbook": "handbook.cli", "harness-install": "installation.harness_install"}
        command = [sys.executable, "-B", "-m", "trigrams_toolkit." + modules[tool], *arguments]
        result = subprocess.run(command, cwd=self.project, env=self.env, text=True, encoding="utf-8",
                                input=None if data is None else json.dumps(data), capture_output=True, timeout=30)
        if result.returncode != (0 if ok else 1):
            raise AssertionError((command, result.stdout, result.stderr))
        return json.loads(result.stdout)


if __name__ == "__main__":
    (ROOT / ".tmp").mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=ROOT / ".tmp") as work:
        baseline = UpgradeBaseline(Path(work))
        print(json.dumps({"files": sorted(baseline.assets), "ids": baseline.expected["catalog"]["resourceIds"],
                          "task": baseline.expected["task"]["data"]["tasks"]}, indent=2))
