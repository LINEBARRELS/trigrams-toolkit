"""Read repository provider declarations without generating runtime payloads."""
from __future__ import annotations

from pathlib import Path

from trigrams_toolkit.resources import resource_path, schema_paths
from trigrams_toolkit.shared.errors import ProtocolError, require
from trigrams_toolkit.shared.paths import confined
from trigrams_toolkit.shared.schema import SchemaCatalog
from trigrams_toolkit.shared.serialization import read_json
from .core import toolkit_core_declaration
from .guides import GuideCatalog
from .package import ProviderPackage, manifest_owner, resource_paths
from .sources import ProviderSource


# @plan-stub handbook-core-distribution-S03
def source_packages(toolkit: Path, schemas: SchemaCatalog) -> list[ProviderPackage]:
    """Compose source-only declarations; core types have one contract authority."""
    toolkit = toolkit.resolve()
    core = toolkit_core_declaration(toolkit, schemas)
    if core is None:
        raise ProtocolError("invalid_schema", f"Expected a toolkit checkout: {toolkit}")
    types = read_json(resource_path("state/core-types.json"))
    typed = {**core.manifest, "artifactTypes": types["artifactTypes"], "relationTypes": types["relationTypes"]}
    schemas.validate("urn:harness:guides#/$defs/resourceManifest", typed)
    packages = [ProviderPackage(core.root, typed, core.package().sources)]
    manifest = read_json(toolkit / "toolkit.json")
    for provider, component in manifest.get("extensions", {}).items():
        relative = component.get("manifest") or component["package"]
        path = confined(toolkit, relative)
        require(not (toolkit / relative).is_symlink(), "path_outside_root",
                f"Linked resource declaration: {path}")
        declaration = read_json(path)
        require(isinstance(declaration, dict), "invalid_schema", f"Resource declaration must be an object: {path}")
        require(declaration.get("extension") == provider, "identity_conflict",
                f"Resource declaration differs from toolkit index: {path}")
        schemas.validate("urn:harness:guides#/$defs/extensionManifest", declaration)
        root = path.parent
        source = ProviderSource(root, "package", resource_paths(root, declaration["resourceRoots"]),
                                tuple(declaration.get("install", [])))
        packages.append(ProviderPackage(root, declaration, (source,)))
    for package in packages:
        declaration = package.manifest
        owner = manifest_owner(declaration)
        for kind in declaration.get("artifactTypes", []) + [item["kind"] for item in declaration.get("relationTypes", [])]:
            require(kind.split(":")[0] == owner, "invalid_reference", f"Foreign provider type: {kind}")
    return packages


def validate_source_catalog(toolkit: Path) -> dict:
    """Validate provider identities, guide metadata and cross-resource references."""
    schemas = SchemaCatalog(schema_paths())
    catalog = GuideCatalog.discover(source_packages(toolkit, schemas), toolkit, schemas)
    validated = catalog.validate()
    return {"resources": len(validated["resourceIds"]), "sources": sorted(catalog.packages)}
