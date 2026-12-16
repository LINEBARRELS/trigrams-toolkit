"""Setuptools hook for distributing the handbook's declared core resources."""
from __future__ import annotations

import json
from pathlib import Path
import re
import shutil
from typing import Final

from setuptools.command.build_py import build_py

# @plan-stub handbook-core-distribution-S02
SOURCE: Final = Path("docs/knowledge")
DESTINATION: Final = Path("trigrams_toolkit/resources/handbook/core")
ROOTS: Final = ("principles", "judgements", "workbooks")


# @plan-stub handbook-core-distribution-S02
def _checked(path: Path) -> Path:
    if path.resolve(strict=True) != path:
        raise ValueError(f"Linked core input: {path}")
    return path


# @plan-stub handbook-core-distribution-S02
def core_sources(root: Path) -> list[Path]:
    """Return project-relative paths for the declared manifest and complete resource trees.

    Raise ValueError for an invalid declaration or escaping path and OSError for missing
    or unreadable inputs. Only the toolkit's own core declaration can supply these files.
    """
    root = root.resolve(strict=True)
    toolkit = json.loads(_checked(root / "toolkit.json").read_text(encoding="utf-8"))
    core = toolkit.get("core") if isinstance(toolkit, dict) else None
    if (not isinstance(core, dict) or toolkit.get("schema_version") != 1 or toolkit.get("name") != "trigrams-toolkit"
            or core.get("tools") != "src/trigrams_toolkit"
            or core.get("manifest") != (SOURCE / "resources.json").as_posix()):
        raise ValueError("Expected toolkit.json to declare the toolkit core manifest and source tree")

    path = _checked(root / core["manifest"])
    manifest = json.loads(path.read_text(encoding="utf-8"))
    roots = manifest.get("resourceRoots") if isinstance(manifest, dict) else None
    if (not isinstance(roots, list) or len(roots) != len(ROOTS) or not all(name in roots for name in ROOTS)
            or manifest.keys() != {"schemaVersion", "source", "resourceRoots", "version", "install"}
            or manifest["schemaVersion"] != 1 or manifest["source"] != "core" or manifest["install"] != []
            or not isinstance(manifest["version"], str)
            or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+(?:-[0-9A-Za-z.-]+)?", manifest["version"])):
        raise ValueError(f"Invalid core resource declaration: {path}")

    files = [path.relative_to(root)]

    def collect(directory: Path) -> None:
        for item in sorted(directory.iterdir()):
            if _checked(item).is_dir():
                collect(item)
            elif item.is_file():
                files.append(item.relative_to(root))
            else:
                raise ValueError(f"Expected a regular core file: {item}")

    for name in roots:
        collect(_checked(path.parent / name))
    return files


# @plan-stub handbook-core-distribution-S02
class BuildPy(build_py):
    """Keep core inputs in the sdist and relocate them only in the wheel build directory."""

    def get_source_files(self) -> list[str]:
        """Include the complete core input set alongside setuptools' standard sources."""
        return [*super().get_source_files(), *(str(path) for path in core_sources(Path.cwd()))]

    def build_package_data(self) -> None:
        """Copy core bytes under build_lib after ordinary package data. Editable installs use source."""
        super().build_package_data()
        destination = Path(self.build_lib) / DESTINATION
        for source in core_sources(Path.cwd()):
            target = destination / source.relative_to(SOURCE)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
