"""Discover workbooks, principles and judgements and load their declared dependencies."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Mapping, Sequence

from trigrams_toolkit.shared.errors import require
from trigrams_toolkit.shared.paths import path_key
from trigrams_toolkit.shared.schema import SchemaCatalog
from .guide_headers import guide_header
from .model import ENTRY_KINDS
from .package import ProviderPackage, load_packages, manifest_owner
from .sources import ProviderSource


@dataclass(frozen=True)
class Guide:
    resource_id: str
    kind: str
    path: Path
    source: Path
    header: dict

    @property
    def scope(self) -> str | None:
        if self.kind == "principle":
            return self.path.parent.parent.name
        if self.kind == "workbook":
            return self.path.parent.name.split("-", 1)[0]
        return None

    @property
    def judgement_branches(self) -> list[dict[str, str]]:
        return self.header.get("judgementBranches", [])

    def summary(self) -> dict[str, str]:
        description = self.header["question"] if self.kind == "judgement" else self.header["description"]
        return {"resourceId": self.resource_id, "description": description}

    def description(self) -> dict:
        name = self.header["name"] if self.kind == "workbook" else self.path.parent.name
        result = {**self.summary(), "kind": self.kind, "name": name,
                  "entryPath": str(self.path), "source": str(self.source)}
        if self.header.get("includes"):
            result["includes"] = self.header["includes"]
        return result


def _guide(path: Path, package: ProviderPackage, schemas: SchemaCatalog, source: ProviderSource, header: dict) -> Guide:
    kind = ENTRY_KINDS[path.name]
    provider = manifest_owner(package.manifest)
    if kind == "principle":
        require(path.parent.parent.parent.name == "principles", "invalid_schema",
                "Principles require principles/<scope>/<principle>/PRINCIPLE.md.", str(path))
        for name in (path.parent.parent.name, path.parent.name):
            schemas.validate("urn:harness:common#/$defs/token", name)
        identity = f"{provider}:principle:{path.parent.parent.name}/{path.parent.name}"
    elif kind == "judgement":
        require(provider == "core", "identity_conflict", "Judgement definitions belong to core.", str(path))
        roots = [source.root / "judgements"]
        if source.kind == "package":
            roots.append(source.root / "principles/judgements")
        require(any(path_key(path.parent.parent) == path_key(root) for root in roots),
                "invalid_schema", "Judgements require judgements/<name>/JUDGEMENT.md in the principles Skill.", str(path))
        identity = f"core:judgement:{path.parent.name}"
    else:
        identity = header.get("resourceId", f"{provider}:{kind}:{path.parent.name}")
    schemas.validate("urn:harness:guides#/$defs/guideId", identity)
    require(identity.split(":")[:2] == [provider, kind], "identity_conflict",
            f"Guide ID must match its package and entry kind: {identity}", str(path))
    return Guide(identity, kind, path, source.root, header)


class GuideCatalog:
    def __init__(self, packages: dict[str, ProviderPackage], schemas: SchemaCatalog, *,
                 pending_headers: Mapping[Path, dict] | None = None) -> None:
        self.packages = packages
        self._guides: dict[str, Guide] = {}
        physical: set[str] = set()
        headers = {path_key(path): header for path, header in (pending_headers or {}).items()}
        for package in packages.values():
            self._index_package(package, schemas, physical, headers)
        self._guides = dict(sorted(self._guides.items()))
        self._branches = {(guide.path.parent.name, branch["branchId"])
                          for guide in self._guides.values() if guide.kind == "judgement"
                          for branch in guide.header["branches"]}

    def _index_package(self, package: ProviderPackage, schemas: SchemaCatalog, physical: set[str],
                       pending_headers: Mapping[str, dict]) -> None:
        for source in package.sources:
            for path in source.resource_paths:
                physical_key = path_key(path)
                header = pending_headers[physical_key] if physical_key in pending_headers else guide_header(path, schemas)
                guide = _guide(path, package, schemas, source, header)
                require(guide.resource_id not in self._guides, "resource_conflict",
                        f"Duplicate guide ID: {guide.resource_id}", str(guide.path))
                require(physical_key not in physical, "resource_conflict",
                        f"Guide entry has multiple source paths: {guide.path}")
                physical.add(physical_key)
                self._guides[guide.resource_id] = guide

    @classmethod
    def discover(cls, roots: Sequence[Path | ProviderPackage], project: Path,
                 schemas: SchemaCatalog) -> GuideCatalog:
        return cls(load_packages(list(roots), project, schemas), schemas)

    def resolve(self, identity: str) -> Guide:
        exact = self._guides.get(identity)
        if exact is not None:
            return exact
        candidates = [guide for key, guide in self._guides.items() if key.rsplit(":", 1)[-1] == identity]
        require(bool(candidates), "invalid_reference", f"Guide unavailable: {identity}. Use handbook list.")
        require(len(candidates) == 1, "resource_conflict",
                f"Guide name is ambiguous: {identity}. Use a full ID.",
                *(guide.resource_id for guide in candidates))
        return candidates[0]

    def scopes(self, kind: str | None = None) -> dict:
        scopes: set[str] = set()
        for guide in self._guides.values():
            if kind == "judgement":
                if not guide.judgement_branches:
                    continue
                self.validate_principle_references(guide)
            elif kind is not None and kind != guide.kind:
                continue
            if guide.scope is not None:
                scopes.add(guide.scope)
        return {"ok": True, "scopes": sorted(scopes)}

    def _require_branch(self, principle_id: str, judgement: str, branch_id: str) -> None:
        require((judgement, branch_id) in self._branches,
                "invalid_reference", f"{principle_id} references unknown judgement branch {judgement}/{branch_id}.",
                principle_id, f"core:judgement:{judgement}", branch_id)

    def validate_principle_references(self, guide: Guide) -> None:
        for ref in guide.judgement_branches:
            self._require_branch(guide.resource_id, ref["judgement"], ref["branchId"])

    def _judgement_menu(self, names: set[str]) -> list[dict]:
        members: dict[str, dict[str, list[dict[str, str]]]] = {name: {} for name in names}
        for guide in self._guides.values():
            for ref in guide.judgement_branches:
                name, branch_id = ref["judgement"], ref["branchId"]
                if name in members:
                    self._require_branch(guide.resource_id, name, branch_id)
                    members[name].setdefault(branch_id, []).append(guide.summary())
        menu = []
        for name in sorted(names):
            definition = self._guides[f"core:judgement:{name}"].header
            resources = members[name]
            branches = [{"when": branch["when"], "resources": resources[branch["branchId"]]}
                        for branch in definition["branches"] if branch["branchId"] in resources]
            menu.append({"question": definition["question"], "branches": branches})
        return menu

    def list(self, kind: str | None = None, scopes: Sequence[str] = ()) -> dict:
        requested = set(scopes)
        scope_kind = "principle" if kind == "judgement" else kind
        scoped = [guide for guide in self._guides.values() if guide.scope is not None
                  and (scope_kind is None or guide.kind == scope_kind)
                  and (not requested or guide.scope in requested)]
        names = {ref["judgement"] for guide in scoped for ref in guide.judgement_branches}
        if kind == "judgement":
            definitions = [guide for guide in self._guides.values() if guide.kind == kind]
            if requested:
                for guide in scoped:
                    self.validate_principle_references(guide)
                definitions = [guide for guide in definitions if guide.path.parent.name in names]
            return {"ok": True, "resources": [guide.summary() for guide in definitions]}

        result = {"ok": True, "resources": [guide.summary() for guide in scoped if not guide.judgement_branches]}
        if names:
            result["judgements"] = self._judgement_menu(names)
        return result

    def _closure(self, identity: str, ancestors: tuple[str, ...], selected: dict[str, Guide]) -> None:
        require(identity not in ancestors, "invalid_reference",
                f"Guide includes cycle: {' -> '.join((*ancestors, identity))}")
        if identity in selected:
            return
        guide = self._guides.get(identity)
        require(guide is not None, "invalid_reference", f"Included guide unavailable: {identity}.")
        assert guide is not None
        if guide.kind == "workbook":
            for child in guide.header.get("includes", []):
                self._closure(child, (*ancestors, identity), selected)
        selected[identity] = guide

    def load(self, identities: str | Sequence[str]) -> dict:
        inputs = [identities] if isinstance(identities, str) else identities
        require(bool(inputs), "invalid_arguments", "Provide at least one guide ID.")
        selected_ids = list(dict.fromkeys(self.resolve(identity).resource_id for identity in inputs))
        selected: dict[str, Guide] = {}
        for identity in selected_ids:
            self._closure(identity, (), selected)
        values = [{**item.description(), "content": item.path.read_text(encoding="utf-8-sig")}
                  for item in selected.values()]
        result = {"ok": True, "selectedIds": selected_ids, "resources": values}
        if len(inputs) == 1:
            result["selected"] = selected_ids[0]
        return result

    def validate(self) -> dict:
        for identity in self._guides:
            self._closure(identity, (), {})
            self.validate_principle_references(self._guides[identity])
        return {"ok": True, "checkedSources": sorted({str(package.root) for package in self.packages.values()}),
                "resourceIds": sorted(self._guides)}
