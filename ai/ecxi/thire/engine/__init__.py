"""ai.ecxi.thire.engine — engagement engine package (ECXI rewrite)."""
from __future__ import annotations

from .engine import ALL_PHASES, DEFAULT_PHASES, CLASS_WEIGHT

try:
    from .engine import Engine
except Exception:  # pragma: no cover - partial import environments
    Engine = None  # type: ignore

__all__ = ["Engine", "ALL_PHASES", "DEFAULT_PHASES", "CLASS_WEIGHT"]
