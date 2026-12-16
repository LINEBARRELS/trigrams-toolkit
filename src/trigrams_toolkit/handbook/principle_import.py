"""Import an approved principle draft into the authoritative project library."""
from __future__ import annotations

from dataclasses import dataclass
from io import BytesIO
from pathlib import Path
from typing import Literal

from trigrams_toolkit.shared.errors import ProtocolError, require
from trigrams_toolkit.shared.files import atomic_create, atomic_write
from trigrams_toolkit.shared.paths import confined, path_key
from trigrams_toolkit.shared.schema import SchemaCatalog
from .core import cli_package_root, toolkit_core_declaration
from .guide_headers import read_guide_header
from .guides import GuideCatalog
from .location import sources_for_project
from .project_resources import ProjectResourceDeclaration, prepare_project_resources


@dataclass(frozen=True)
class PrincipleImportResult:
    resource_id: str
    entry_path: Path
    operation: Literal["created", "updated"]

    def as_dict(self) -> dict:
        return {"resourceId": self.resource_id, "entryPath": str(self.entry_path), "operation": self.operation}


# @plan-stub handbook-core-distribution-S03
def _principle_declaration(project: Path, schemas: SchemaCatalog) -> ProjectResourceDeclaration:
    """Prepare the target's declaration without writes. Invalid toolkit ownership fails preflight."""
    declaration = toolkit_core_declaration(project, schemas)
    if declaration is not None:
        return declaration
    return prepare_project_resources(project, ["knowledge/principles"], schemas)


# @plan-stub handbook-core-distribution-S03
def import_principle(project: Path, source: Path, scope: str, name: str,
                     schemas: SchemaCatalog, *, replace: bool = False, agent: str | None = None) -> PrincipleImportResult:
    """Preflight, publish declaration/body, then confirm the real discovery chain.

    Source bytes survive unchanged. Write/discovery failures retain partial files
    and report their confirmed state through ProtocolError.current.
    """
    for label, token in (("scope", scope), ("name", name)):
        try:
            schemas.validate("urn:harness:common#/$defs/token", token)
        except ProtocolError as error:
            raise ProtocolError("invalid_arguments", f"Invalid principle {label}: {token}") from error
    try:
        project, source = project.resolve(), source.resolve()
        entry = confined(project, f"docs/knowledge/principles/{scope}/{name}/PRINCIPLE.md")
        require(source.is_file(), "invalid_reference", f"Draft file is unavailable: {source}", str(source))
        exists = entry.exists()
        require(not exists or not source.samefile(entry), "invalid_arguments",
                "The draft and formal entry must be different files.", str(source))
        raw, header = _read_draft(source, schemas)
        if replace:
            require(entry.is_file(), "invalid_reference", f"Replacement target is unavailable: {entry}", str(entry))
        else:
            require(not exists, "resource_conflict", f"Principle already exists; use --replace: {entry}", str(entry))
        declaration = _principle_declaration(project, schemas)
        cli = cli_package_root()
        require(not entry.is_relative_to(cli) and not declaration.path.is_relative_to(cli),
                "path_outside_root", f"Cannot import into the CLI package: {cli}")
        owner = declaration.manifest["source"]
        if owner == "core":
            require(entry == declaration.root / "principles" / scope / name / "PRINCIPLE.md",
                    "path_outside_root", f"Linked core principle entry: {entry}")
        identity = f"{owner}:principle:{scope}/{name}"
        packages = sources_for_project(project, schemas, agent, pending_package=declaration.package(entry))
        if owner == "project":
            core = packages["core"].root
            require(not entry.is_relative_to(core) and not declaration.path.is_relative_to(core),
                    "path_outside_root", f"Project import cannot write to core: {core}")
        candidate_catalog = GuideCatalog(packages, schemas, pending_headers={entry: header})
        _check_entry(candidate_catalog, identity, entry)
    except OSError as error:
        raise ProtocolError("io_error", f"Cannot prepare principle import: {error}") from error

    current = {"packagePath": str(declaration.path), "packageWritten": False,
               "entryPath": str(entry), "entryWritten": False}
    try:
        current["packageWritten"] = declaration.write()
        try:
            publish = atomic_write if replace else atomic_create
            publish(entry, raw)
        except FileExistsError as error:
            if not replace and entry.is_file():
                raise ProtocolError("resource_conflict", f"Principle already exists; use --replace: {entry}",
                                    conflicts=(str(entry),)) from error
            current["entryWritten"] = _written(entry, raw)
            raise
        except OSError:
            current["entryWritten"] = _written(entry, raw)
            raise
        current["entryWritten"] = True
        packages = sources_for_project(project, schemas, agent)
        catalog = GuideCatalog.discover(list(packages.values()), project, schemas)
        _check_entry(catalog, identity, entry)
    except ProtocolError as error:
        raise ProtocolError(error.code, str(error), conflicts=error.conflicts,
                            current={**current, **(error.current or {})}) from error
    except OSError as error:
        raise ProtocolError("io_error", f"Cannot complete principle import: {error}", current=current) from error
    return PrincipleImportResult(identity, entry, "updated" if replace else "created")


def _check_entry(catalog: GuideCatalog, identity: str, entry: Path) -> None:
    guide = catalog.resolve(identity)
    require(path_key(guide.path) == path_key(entry), "identity_conflict",
            f"Imported identity resolves to another entry: {identity}")
    catalog.validate_principle_references(guide)


def _read_draft(source: Path, schemas: SchemaCatalog) -> tuple[bytes, dict]:
    """Validate principle metadata and a nonblank UTF-8 body without rewriting."""
    raw = source.read_bytes()
    stream = BytesIO(raw)
    header = read_guide_header(stream, source, schemas, "principle")
    try:
        body = stream.read().decode("utf-8")
    except UnicodeError as error:
        raise ProtocolError("invalid_schema", f"Draft must be UTF-8: {source}", conflicts=(str(source),)) from error
    require(bool(body.strip()), "invalid_schema",
            f"Principle draft body is empty: {source}", str(source))
    return raw, header


def _written(path: Path, raw: bytes) -> bool | None:
    """Confirm a failed publication's actual target; unreadable results stay unknown."""
    try:
        return path.read_bytes() == raw
    except (FileNotFoundError, NotADirectoryError):
        return False
    except OSError:
        return None
