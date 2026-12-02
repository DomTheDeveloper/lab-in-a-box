"""Strict I/O primitives shared by the command line and local server."""
from __future__ import annotations

import hashlib
import json
import math
import os
from pathlib import Path
import tempfile
from typing import Any

ROOT = Path(__file__).resolve().parent.parent


class LabboxError(ValueError):
    """An actionable validation error suitable for presentation to a learner."""


def canonical(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
                      allow_nan=False).encode("utf-8")


def digest(value: Any) -> str:
    return hashlib.sha256(canonical(value)).hexdigest()


def file_digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"),
                          parse_constant=lambda value: (_ for _ in ()).throw(
                              LabboxError(f"Non-finite JSON value: {value}")))
    except (OSError, json.JSONDecodeError) as exc:
        raise LabboxError(f"Cannot read JSON at {path}: {exc}") from exc


def write_text(path: Path, text: str) -> None:
    """Replace atomically; never leave a partly written report."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n",
                                         dir=path.parent, delete=False) as handle:
            temporary = Path(handle.name)
            handle.write(text)
        os.replace(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def write_json(path: Path, value: Any) -> None:
    write_text(path, json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False,
                               allow_nan=False) + "\n")


def finite_number(value: Any, label: str, minimum: float | None = None) -> float:
    if isinstance(value, bool):
        raise LabboxError(f"{label} must be numeric, not a boolean")
    try:
        number = float(value)
    except (TypeError, ValueError) as exc:
        raise LabboxError(f"{label} must be a number") from exc
    if not math.isfinite(number) or (minimum is not None and number < minimum):
        raise LabboxError(f"{label} must be finite" +
                          (f" and at least {minimum}" if minimum is not None else ""))
    return number


def safe_child(root: Path, relative: str) -> Path:
    path = (root / relative).resolve()
    if not path.is_relative_to(root.resolve()):
        raise LabboxError("Artifact path escapes its workspace")
    return path
