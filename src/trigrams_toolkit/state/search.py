"""Registry filters shared by bounded search and full enumeration."""
from typing import Any, cast

from .arguments import DEFAULT_FIND_LIMIT, Invocation
from .model import Artifact, Entity, RegistryState, all_entities, entity_kind, identity_sort_key
from .views import entity_view, search_hit


def _matches_kind(entity: Entity, kind: str | None) -> bool:
    if kind is None or kind == entity_kind(entity):
        return True
    if "kind" in entity:
        return kind == "artifact"
    return kind == entity_kind(entity).removeprefix("core:")


def _matches_text(entity: Entity, text: str) -> bool:
    label = cast(Artifact, entity)["title"] if "kind" in entity else entity["name"]
    return text in entity["id"] or text.casefold() in label.casefold()


def search(state: RegistryState, invocation: Invocation, *, document_id: str | None = None) -> dict[str, Any]:
    kind = invocation.option("--kind")
    identities = set(invocation.options.get("--id", ()))
    module = invocation.option("--module")
    feature = invocation.option("--feature")
    text = invocation.args[0].strip() if invocation.args else ""
    matches = [
        entity for entity in all_entities(state)
        if _matches_kind(entity, kind)
        and (not identities or entity["id"] in identities)
        and ("--path" not in invocation.options or entity["id"] == document_id)
        and (module is None or entity.get("moduleId") == module)
        and (feature is None or ("kind" in entity and feature in cast(Artifact, entity)["featureIds"]))
        and (not text or _matches_text(entity, text))
    ]
    matches.sort(key=lambda entity: identity_sort_key(entity["id"]))
    if invocation.command == "list":
        return {"items": [entity_view(entity) for entity in matches]}
    start = int(invocation.option("--offset") or "0")
    end = start + int(invocation.option("--limit") or DEFAULT_FIND_LIMIT)
    result: dict[str, Any] = {"total": len(matches), "items": [search_hit(e) for e in matches[start:end]]}
    if end < len(matches):
        result["nextOffset"] = end
    return result
