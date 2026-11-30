"""Shared atomic file publication, independent of Plan state and locking."""
from __future__ import annotations

import os
from pathlib import Path
import tempfile
import time
from typing import Literal

from .errors import require


def atomic_write(path: Path, raw: bytes, *, immutable: bool = False) -> None:
    """Replace the file, or accept an identical existing file in immutable mode."""
    _atomic_publish(path, raw, "immutable" if immutable else "replace")


def atomic_create(path: Path, raw: bytes) -> None:
    """Publish a new file. An existing destination raises FileExistsError."""
    _atomic_publish(path, raw, "create")


def _atomic_publish(path: Path, raw: bytes, mode: Literal["replace", "create", "immutable"]) -> None:
    """Flush a same-directory temporary file before publishing it atomically.

    Create requires a new destination. Immutable publication also accepts an
    identical existing file. On POSIX, flush the directory after publication.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    if mode == "immutable" and path.exists():
        require(path.read_bytes() == raw, "basis_changed", f"Immutable record differs: {path}")
        return
    descriptor, name = tempfile.mkstemp(prefix=".harness-", suffix=".tmp", dir=path.parent)
    temporary = Path(name)
    try:
        with os.fdopen(descriptor, "wb") as handle:
            handle.write(raw)
            handle.flush()
            os.fsync(handle.fileno())
        if mode == "replace":
            _replace(temporary, path)
        else:
            _publish_new(temporary, path, raw if mode == "immutable" else None)
        if os.name != "nt":
            directory = os.open(path.parent, os.O_RDONLY)
            try:
                os.fsync(directory)
            finally:
                os.close(directory)
    finally:
        temporary.unlink(missing_ok=True)


def _replace(temporary: Path, path: Path) -> None:
    """A Windows reader may briefly deny replacement; persistent errors survive."""
    for attempt in range(6):
        try:
            os.replace(temporary, path)
            return
        except PermissionError as error:
            if os.name != "nt" or getattr(error, "winerror", None) not in (5, 32) or attempt == 5:
                raise
            time.sleep(0.02 * 2 ** attempt)


def _publish_new(temporary: Path, path: Path, permitted_existing: bytes | None) -> None:
    try:
        if os.name == "nt":
            os.rename(temporary, path)
        else:
            os.link(temporary, path)
    except FileExistsError:
        if permitted_existing is None:
            raise
        require(path.read_bytes() == permitted_existing, "basis_changed", f"Immutable record differs: {path}")


