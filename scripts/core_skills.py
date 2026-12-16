"""Compare and explicitly refresh the Skill payloads used by older handbook clients."""
from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
import stat
import subprocess
import sys
from typing import Final

# @plan-stub handbook-core-distribution-S05
CORE_MANIFEST: Final = "docs/knowledge/resources.json"
SKILL_MANIFEST: Final = "skills/resources.json"
RECEIPT: Final = ".tmp/core-skill-copies.json"
SKILL_ROOTS: Final = {
    "principles": "principles/principles",
    "judgements": "principles/judgements",
    "workbooks": "workbook/workbooks",
}


# @plan-stub handbook-core-distribution-S05
def skill_manifest(core: dict) -> bytes:
    """Retain the source declaration's version and ownership with Skill-relative roots."""
    roots = core.get("resourceRoots")
    if (core.get("source") != "core" or not isinstance(roots, list)
            or len(roots) != len(SKILL_ROOTS) or not all(name in roots for name in SKILL_ROOTS)):
        raise ValueError(f"Unexpected core declaration: {CORE_MANIFEST}")
    manifest = {**core, "resourceRoots": [SKILL_ROOTS[name] for name in roots]}
    return (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


# @plan-stub handbook-core-distribution-S05
def unlinked(path: Path) -> Path:
    """Reject linked inputs and outputs, including parents and directory junctions."""
    # Windows also expands ordinary 8.3 names during resolve(). Check the entries themselves.
    absolute = path.absolute()
    if ".." in absolute.parts:
        raise ValueError(f"Parent traversal in core or Skill path: {path}")
    for entry in (*reversed(absolute.parents), absolute):
        try:
            info = entry.lstat()
        except FileNotFoundError:
            break  # A new output may have missing parent directories.
        if stat.S_ISLNK(info.st_mode) or (
            sys.platform == "win32" and info.st_reparse_tag == stat.IO_REPARSE_TAG_MOUNT_POINT
        ):
            raise ValueError(f"Linked core or Skill path: {path}")
    return path


# @plan-stub handbook-core-distribution-S05
@dataclass(frozen=True)
class SkillChange:
    source: Path
    target: Path
    before: bytes | None
    after: bytes | None


# @plan-stub handbook-core-distribution-S05
def _files(directory: Path) -> set[Path]:
    files = set()
    for path in unlinked(directory).iterdir():
        if unlinked(path).is_dir():
            files.update(_files(path))
        elif path.is_file():
            files.add(path)
        else:
            raise ValueError(f"Expected regular file: {path}")
    return files


# @plan-stub handbook-core-distribution-S05
def skill_changes(root: Path) -> list[SkillChange]:
    """Compare complete file sets and bytes without Git or writes."""
    root = root.resolve()
    source = unlinked(root / CORE_MANIFEST)
    target = unlinked(root / SKILL_MANIFEST)
    expected = skill_manifest(json.loads(source.read_bytes()))
    current = target.read_bytes() if target.exists() else None
    changes = [] if current == expected else [SkillChange(source, target, current, expected)]
    for name, relative in SKILL_ROOTS.items():
        official = source.parent / name
        generated = unlinked(target.parent / relative)
        originals = {path.relative_to(official) for path in _files(official)}
        copies = {path.relative_to(generated) for path in _files(generated)} if generated.exists() else set()
        for entry in sorted(originals | copies):
            before = (generated / entry).read_bytes() if entry in copies else None
            after = (official / entry).read_bytes() if entry in originals else None
            if before != after:
                changes.append(SkillChange(official / entry, generated / entry, before, after))
    return changes


# @plan-stub handbook-core-distribution-S05
def _committed(root: Path, path: Path) -> bytes | None:
    relative = path.relative_to(root).as_posix()
    result = subprocess.run(["git", "show", f"HEAD:./{relative}"], cwd=root, capture_output=True)
    return result.stdout if result.returncode == 0 else None


# @plan-stub handbook-core-distribution-S05
def _receipts(path: Path) -> dict[str, str]:
    """A lost local receipt leaves only the checked-in copies as evidence."""
    try:
        saved = json.loads(path.read_bytes())
    except (FileNotFoundError, ValueError):
        return {}
    if not isinstance(saved, dict) or not all(isinstance(value, str) for value in saved.values()):
        return {}
    return saved


# @plan-stub handbook-core-distribution-S05
def sync_core_skills(root: Path) -> list[str]:
    """Only replace or retire proven copies, preflighting the complete change before writing."""
    from trigrams_toolkit.shared.files import atomic_create, atomic_write

    root = root.resolve()
    changes = skill_changes(root)
    if not changes:
        return []
    receipt = unlinked(root / RECEIPT)
    generated = _receipts(receipt)
    for change in changes:
        if change.before is None:
            continue
        name = change.target.relative_to(root).as_posix()
        if generated.get(name) == sha256(change.before).hexdigest():
            continue
        previous = _committed(root, change.source)
        if change.source == root / CORE_MANIFEST and previous is not None:
            previous = skill_manifest(json.loads(previous))
        if previous != change.before or _committed(root, change.target) != change.before:
            raise ValueError(f"Unverified or locally modified Skill file: {change.target}")

    for change in changes:
        path = unlinked(change.target)
        name = path.relative_to(root).as_posix()
        if change.before is None:
            assert change.after is not None
            atomic_create(path, change.after)
        elif path.read_bytes() != change.before:
            raise ValueError(f"Skill file changed during synchronization: {path}")
        elif change.after is None:
            path.unlink()
            generated.pop(name, None)
        else:
            atomic_write(path, change.after)
        if change.after is not None:
            generated[name] = sha256(change.after).hexdigest()
    atomic_write(unlinked(receipt), json.dumps(generated, sort_keys=True).encode("utf-8"))
    return [change.target.relative_to(root).as_posix() for change in changes]
