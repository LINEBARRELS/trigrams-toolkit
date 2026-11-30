"""Read guide front matter without opening accompanying documents."""
from __future__ import annotations

from pathlib import Path
from typing import BinaryIO, Literal

import yaml
from yaml.tokens import AliasToken, AnchorToken, TagToken

from trigrams_toolkit.shared.errors import ProtocolError, require
from trigrams_toolkit.shared.schema import SchemaCatalog
from .model import ENTRY_KINDS
from .package import yaml_mapping

HEADER_SCHEMAS = {"workbook": "header", "principle": "principleHeader", "judgement": "judgementHeader"}


def _normalize_header_value(item: object) -> object:
    if isinstance(item, str):
        return item.strip()
    if isinstance(item, list):
        return [_normalize_header_value(entry) for entry in item]
    if isinstance(item, dict):
        return {key: _normalize_header_value(value) for key, value in item.items()}
    return item


def _read_header(stream: BinaryIO) -> dict:
    first = stream.readline().removeprefix(b"\xef\xbb\xbf").rstrip(b"\r\n")
    require(first == b"---", "invalid_schema", "Add a YAML header starting with ---.")
    lines = []
    for line in stream:
        if line.rstrip(b"\r\n") == b"---":
            break
        lines.append(line)
    else:
        raise ProtocolError("invalid_schema", "Close the YAML header with ---.")
    text = b"".join(lines).decode("utf-8")
    require(not any(isinstance(token, (AliasToken, AnchorToken, TagToken)) for token in yaml.scan(text)),
            "invalid_schema", "Guide headers cannot use YAML anchors, aliases or custom tags.")
    value = yaml_mapping(text)
    return {key: _normalize_header_value(item) for key, item in value.items()}


def read_guide_header(stream: BinaryIO, path: Path, schemas: SchemaCatalog, kind: str) -> dict:
    """Validate the header and leave the stream at the start of the body."""
    try:
        value = _read_header(stream)
        schemas.validate(f"urn:harness:guides#/$defs/{HEADER_SCHEMAS[kind]}", value)
        if kind == "judgement":
            seen: set[str] = set()
            for branch in value["branches"]:
                branch_id = branch["branchId"]
                require(branch_id not in seen, "invalid_schema", f"Duplicate branchId: {branch_id}.")
                seen.add(branch_id)
        return value
    except (ProtocolError, yaml.YAMLError, UnicodeError) as error:
        raise ProtocolError("invalid_schema", f"{path}: {error}", conflicts=(str(path),)) from error


def guide_header(path: Path, schemas: SchemaCatalog, *,
                 kind: Literal["workbook", "principle", "judgement"] | None = None) -> dict:
    with path.open("rb") as stream:
        return read_guide_header(stream, path, schemas, kind or ENTRY_KINDS[path.name])
