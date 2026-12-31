"""Command argument contracts, independent of project state."""
from __future__ import annotations

from dataclasses import dataclass, field
import re
from typing import Literal, Sequence
from trigrams_toolkit.shared.errors import ProtocolError, require

FIND_FILTERS = ("--id", "--path", "--kind", "--module", "--feature")
DEFAULT_FIND_LIMIT = 20
MAX_FIND_LIMIT = 50
SPECIFIC = {
    "register module": ("--id",),
    "register feature": ("--id", "--module"), "register artifact": ("--kind", "--module", "--feature"),
    "summary": (), "find": (*FIND_FILTERS, "--limit", "--offset"),
    "locate": (), "list": ("--kind",), "related": ("--direction",), "relate": ("--remove",), "validate": (),
}
ARITY = {"register module": 1, "register feature": 1, "register artifact": 1,
         "summary": 0, "locate": 1, "list": 0, "related": 1, "relate": 3, "validate": 0}
COMMAND_NAMES = tuple(SPECIFIC)


@dataclass(frozen=True)
class Invocation:
    command: str = ""
    args: tuple[str, ...] = ()
    options: dict[str, list[str]] = field(default_factory=dict)
    kind: Literal["command", "help", "version"] = "command"

    def option(self, flag: str) -> str | None:
        values = self.options.get(flag)
        return values[0] if values else None


def _validate_find(args: tuple[str, ...], options: dict[str, list[str]]) -> None:
    require(len(args) <= 1 and (not args or bool(args[0].strip())), "invalid_arguments",
            "Expected at most one nonblank search term.")
    require(bool(args) or any(flag in options for flag in FIND_FILTERS), "invalid_arguments",
            "Provide search text or a filter. Use summary for counts.")
    for flag in ("--module", "--feature"):
        if flag in options:
            values = options[flag]
            require(len(values) == 1 and re.fullmatch(flag[2:] + r"_[A-Za-z0-9_-]+", values[0]) is not None,
                    "invalid_arguments", f"Expected one {flag[2:]} ID for {flag}.")
    for flag in ("--limit", "--offset"):
        if flag in options:
            value = options[flag][0]
            require(value.isascii() and value.isdecimal(), "invalid_arguments", f"Expected an integer for {flag}.")
            try:
                number = int(value)
            except ValueError as error:
                raise ProtocolError("invalid_arguments", f"Integer too large for {flag}.") from error
            require(flag != "--limit" or 1 <= number <= MAX_FIND_LIMIT, "invalid_arguments",
                    f"--limit must be 1 to {MAX_FIND_LIMIT}.")


def parse_arguments(argv: Sequence[str]) -> Invocation:
    words: list[str] = []
    options: dict[str, list[str]] = {}
    index = 0
    while index < len(argv):
        token = argv[index]
        index += 1
        require(bool(token) and "\0" not in token, "invalid_arguments", "Empty or invalid argument.")
        if not token.startswith("-"):
            words.append(token)
            continue
        flag, equal, value = token.partition("=")
        require(flag in ("--feature", "--id") or flag not in options, "invalid_arguments", f"Duplicate option: {flag}")
        toggle = flag in ("--help", "-h", "--version", "-v", "--remove")
        if toggle:
            value = "true"
        elif not equal:
            value = argv[index] if index < len(argv) else ""
            index += 1
        require(bool(value) and not value.startswith("--") and not (toggle and equal), "invalid_arguments", f"Expected a value for {flag}.")
        options.setdefault(flag, []).append(value)
    if "--version" in options or "-v" in options:
        require(not words and len(options) == 1, "invalid_arguments", "--version is a root option.")
        return Invocation(kind="version")
    grouped = bool(words) and words[0] == "register"
    count = 2 if grouped else 1
    name = " ".join(words[:count])
    allowed = {"-h", "--help", *SPECIFIC.get(name, ())}
    for flag in options:
        require(flag in allowed, "invalid_arguments", f"Unknown option: {flag}")
    if "--help" in options or "-h" in options or not argv or (grouped and len(words) == 1):
        require(name in SPECIFIC or name in ("", "register"), "invalid_arguments", f"Unknown command: {name}")
        return Invocation(command=name, kind="help")
    require(name in SPECIFIC, "invalid_arguments", f"Unknown command: {name}. Use project-state --help.")
    args = tuple(words[count:])
    if name == "find":
        _validate_find(args, options)
        return Invocation(name, args, options)
    require(len(options.get("--id", ())) <= 1, "invalid_arguments", "Duplicate option: --id")
    require(len(args) == ARITY[name], "invalid_arguments", f"Expected {ARITY[name]} argument(s) for {name}. Use --help.")
    require("--direction" not in options or options["--direction"][0] in ("both", "incoming", "outgoing"),
            "invalid_arguments", "direction must be both, incoming or outgoing.")
    require("--feature" not in options or "--module" in options, "invalid_arguments", "--feature requires --module MODULE_ID in the same command.")
    return Invocation(name, args, options)
