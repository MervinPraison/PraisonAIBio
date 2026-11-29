"""Export path policy — restrict writes outside approved bundle and temp directories."""

from __future__ import annotations

import tempfile
from pathlib import Path

ALLOWED_ROOTS = [
    Path.home() / ".praisonai" / "biomodels-runs",
    Path("demo_data"),
    Path("bundles"),
]

_BLOCKED_SYSTEM_ROOTS = (
    Path("/etc"),
    Path("/private/etc"),
    Path("/usr"),
    Path("/bin"),
    Path("/sbin"),
    Path("/System"),
    Path("/Library"),
    Path("/proc"),
    Path("/sys"),
    Path("/root"),
)


def _is_under(target: Path, root: Path) -> bool:
    try:
        return target.is_relative_to(root.resolve())
    except OSError:
        return False


def is_allowed_export_path(path: str) -> bool:
    """Return True if *path* is an approved export target and not inside a system directory."""
    try:
        target = Path(path).resolve()
    except OSError:
        return False

    for blocked in _BLOCKED_SYSTEM_ROOTS:
        if _is_under(target, blocked):
            return False

    for root in ALLOWED_ROOTS:
        if _is_under(target, root):
            return True

    temp_roots = [Path(tempfile.gettempdir()), Path("/tmp")]
    if target.suffix.lower() in {".png", ".svg", ".sbml", ".xml"}:
        if any(_is_under(target, tr) for tr in temp_roots) or _is_under(target, Path.cwd()):
            return True

    return False
