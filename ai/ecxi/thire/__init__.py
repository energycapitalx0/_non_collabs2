"""ai.ecxi.thire — ECXI Thire productization rewrite of energycapitalx0/thire.

Python + Solidity plane of record. Engine modules ported under
ai.ecxi.thire.engine.*; skill bodies path-referenced via catalog.
Laws: draft_only default, HITL for execute, scope deny-wins retained.

POWERED BY ECXI · MANAGED BY ENERGY CAPITAL LLC
"""
from __future__ import annotations

from .laws import ATTR, NS, VERSION, stamp
from .catalog import SKILL_NAMES, list_skills
from .hitl import ThireHitlGate
from .facade import ThireEngine

__version__ = VERSION
__all__ = [
    "ATTR", "NS", "VERSION", "stamp",
    "SKILL_NAMES", "list_skills",
    "ThireHitlGate", "ThireEngine",
]
