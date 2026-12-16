"""Select the handbook's authoritative core without consulting installed Skills."""
from __future__ import annotations

from pathlib import Path
from typing import Final

from trigrams_toolkit.shared.errors import ProtocolError, require
from trigrams_toolkit.shared.paths import confined
from trigrams_toolkit.shared.schema import SchemaCatalog
from trigrams_toolkit.shared.serialization import read_json
from .package import ProviderPackage
from .project_resources import ProjectResourceDeclaration

# @plan-stub handbook-core-distribution-S03
CORE_MANIFEST: Final = "docs/knowledge/resources.json"
CORE_TOOLS: Final = "src/trigrams_toolkit"


# @plan-stub handbook-core-distribution-S03
def cli_package_root() -> Path:
    """Physical CLI directory shared by core discovery and import destination checks."""
    return Path(__file__).resolve().parents[1]


# @plan-stub handbook-core-distribution-S03
def _core_declaration(root: Path, schemas: SchemaCatalog) -> ProjectResourceDeclaration:
    """Validate the same unmodified manifest in a checkout or an installed wheel."""
    path = root / "resources.json"
    require(path == confined(root, "resources.json"), "path_outside_root", f"Linked resource declaration: {path}")
    require(path.is_file(), "invalid_schema", f"Core resource declaration is missing: {path}")
    manifest = read_json(path)
    require(isinstance(manifest, dict), "invalid_schema", f"Expected a core resource declaration: {path}")
    require(manifest.get("source") == "core", "identity_conflict", f"Expected core ownership: {path}")
    require(not {"artifactTypes", "relationTypes"} & manifest.keys(), "invalid_schema",
            "Core types belong only in resources/state/core-types.json.")
    schemas.validate("urn:harness:guides#/$defs/coreManifest", manifest)
    for relative in manifest["resourceRoots"]:
        directory = confined(root, relative)
        require(directory == root / relative, "path_outside_root", f"Linked core resource root: {directory}")
        require(directory.is_dir(), "invalid_reference", f"Core resource root is unavailable: {directory}")
    return ProjectResourceDeclaration(path=path, changed=False, manifest=manifest, root=root)


# @plan-stub handbook-core-distribution-S03
def toolkit_core_declaration(project: Path, schemas: SchemaCatalog) -> ProjectResourceDeclaration | None:
    """Return the target checkout's existing, unchanged declaration or None for other projects.

    Only a toolkit index with its own CLI source tree can claim the core library.
    A missing, malformed, foreign or escaping declaration then raises ProtocolError.
    Never infer write ownership from the invoking CLI or an installed package.
    """
    project = project.resolve()
    index = project / "toolkit.json"
    cli = f"{CORE_TOOLS}/handbook/cli.py"
    if not index.is_file() or not (project / cli).is_file():
        return None
    require(index == confined(project, "toolkit.json"), "path_outside_root", f"Linked toolkit index: {index}")
    toolkit = read_json(index)
    if not isinstance(toolkit, dict) or toolkit.get("name") != "trigrams-toolkit":
        return None
    core = toolkit.get("core")
    require(toolkit.get("schema_version") == 1 and isinstance(core, dict)
            and core.get("tools") == CORE_TOOLS and core.get("manifest") == CORE_MANIFEST,
            "invalid_schema", f"Invalid toolkit core declaration: {index}")
    require(project / cli == confined(project, cli), "path_outside_root", f"Linked toolkit source: {project / cli}")
    return _core_declaration((project / CORE_MANIFEST).parent, schemas)


# @plan-stub handbook-core-distribution-S03
def core_package(project: Path, schemas: SchemaCatalog) -> ProviderPackage:
    """Resolve one read-only core for handbook discovery and installation preview.

    Prefer the target toolkit checkout, then the CLI's own source or editable tree,
    otherwise use the installed package. A selected invalid source raises ProtocolError.
    Entry paths and their attachments must remain accessible after process exit.
    """
    declaration = toolkit_core_declaration(project, schemas)
    if declaration is None:
        package = cli_package_root()
        checkout = package.parent.parent
        if package == checkout / CORE_TOOLS:
            declaration = toolkit_core_declaration(checkout, schemas)
            if declaration is None:
                raise ProtocolError("invalid_schema", f"Missing CLI source declaration: {checkout / 'toolkit.json'}")
        else:
            declaration = _core_declaration(package / "resources/handbook/core", schemas)
    return declaration.package()
