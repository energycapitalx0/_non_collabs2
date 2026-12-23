"""ai.ecxi.thire.laws — ECXI productization laws for Thire rewrite.

POWERED BY ECXI · MANAGED BY ENERGY CAPITAL LLC
CHRIS=CHAIRMAN · MELODIE=GOVERNESS

Laws of record (fail-closed):
- draft_only: every engagement run defaults to draft; live hunt/agent execute
  requires HITL approval (PERSONA[0] / owner decree).
- scope-enforced-in-code: deny wins; default deny (upstream Scope retained).
- skills path-referenced: skill bodies stay on disk under skills/; never inline
  exploit payloads into the package surface.
- no live intrusive without allow_intrusive AND hitl_ok.
- attribution immutable on every receipt/wave stamp.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

ATTR = "POWERED BY ECXI · MANAGED BY ENERGY CAPITAL LLC"
LEADERSHIP = {"chairman": "CHRIS", "governess": "MELODIE"}
NS = "ai.ecxi.thire"
VERSION = "1.0.0"
DRAFT_ONLY_DEFAULT = True
HITL_REQUIRED_CODE = "hitl-required"
DRAFT_ONLY_CODE = "draft-only"


class ThireLawError(PermissionError):
    """Fail-closed law refusal."""

    def __init__(self, code: str, detail: str = ""):
        self.code = code
        super().__init__(f"{code}: {detail}" if detail else code)


@dataclass
class HitlTicket:
    ticket_id: str
    approved: bool
    persona_zero: str
    expires_at: float
    payload_hash: str = ""

    def valid(self, now: Optional[float] = None) -> bool:
        import time
        t = time.time() if now is None else now
        return bool(self.approved) and t <= float(self.expires_at) and bool(self.persona_zero)


def require_draft_or_hitl(*, execute: bool, hitl: Optional[HitlTicket], draft_only: bool = True) -> None:
    """Gate live execute paths. execute=True without valid HITL -> 403-class refuse."""
    if not execute:
        return
    if draft_only and (hitl is None or not hitl.valid()):
        raise ThireLawError(HITL_REQUIRED_CODE, "execute=True refused without valid HITL ticket")


def stamp() -> dict:
    return {
        "ns": NS,
        "version": VERSION,
        "attribution": ATTR,
        "leadership": dict(LEADERSHIP),
        "draft_only_default": DRAFT_ONLY_DEFAULT,
    }
