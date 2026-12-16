"""Complete missing Skills for the confirmed installation agent and scope."""
from __future__ import annotations

import os
from pathlib import Path
import shutil
from subprocess import DEVNULL, TimeoutExpired, run
from typing import Literal

from trigrams_toolkit.resources import resource_path
from trigrams_toolkit.shared.errors import ProtocolError, require
from trigrams_toolkit.shared.paths import confined, is_link
from trigrams_toolkit.shared.serialization import read_json
from trigrams_toolkit.shared.skill_installations import SkillAgent, skill_directory


# @plan-stub handbook-core-distribution-S04
def _entry(agent: SkillAgent, name: str, project: Path | None) -> Path:
    entry = skill_directory(agent, project) / name / "SKILL.md"
    return entry if project is None else confined(project, entry.relative_to(project).as_posix())


# @plan-stub handbook-core-distribution-S04
def _failure(scope: str, agent: SkillAgent, name: str, reason: str, *, code: str = "dependency_failed") -> ProtocolError:
    return ProtocolError(code, f"{scope.capitalize()} Skill {name} for {agent.name}: {reason}",
                         details={"skill": name, "agent": agent.name})


# @plan-stub handbook-core-distribution-S04
def ensure_dependency_skills(agent: SkillAgent, project: Path, *, scope: Literal["project", "global"] = "global") -> None:
    """Complete missing dependencies in the confirmed host directory before publication."""
    target = project if scope == "project" else None
    dependencies = read_json(resource_path("installation/global-skills.json"))["dependencies"]
    missing = [item for item in dependencies if not _entry(agent, item["name"], target).is_file()]
    if not missing:
        return
    if target is not None:
        require(not is_link(project / "skills-lock.json"), "path_outside_root",
                "Project Skill installation cannot write through a linked skills-lock.json.")
    npx = shutil.which("npx.cmd" if os.name == "nt" else "npx")
    if npx is None:
        raise _failure(scope, agent, missing[0]["name"], "npx is unavailable. Install Node.js with npm and retry.",
                       code="missing_capability")

    flags = ["--global"] if scope == "global" else []
    for item in missing:
        name = item["name"]
        command = [npx, "-y", item["package"], "add", item["source"], "--skill", name,
                   "--agent", agent.name, *flags, "--copy", "--yes"]
        try:
            result = run(command, cwd=project, stdin=DEVNULL, check=False, capture_output=True,
                         encoding="utf-8", errors="replace", timeout=120,
                         env={**os.environ, "DISABLE_TELEMETRY": "1", "NO_COLOR": "1"})
        except (OSError, TimeoutExpired) as error:
            raise _failure(scope, agent, name, str(error)) from error
        if result.returncode:
            reason = (result.stderr.strip() or result.stdout.strip() or f"Exit code {result.returncode}.")[-800:]
            raise _failure(scope, agent, name, reason)
        entry = _entry(agent, name, target)
        if not entry.is_file():
            raise _failure(scope, agent, name, f"Installation did not create {entry}.")
