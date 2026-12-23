"""ai.ecxi.thire.hitl — HITL gate for Thire engagement execute paths."""
from __future__ import annotations

import hashlib
import time
from typing import Dict, Optional

from .laws import HITL_REQUIRED_CODE, HitlTicket, ThireLawError

EXPIRY_WINDOW_SECONDS = 11 * 60
PERSONA_ZERO_DEFAULT = "PERSONA[0]"


class ThireHitlGate:
    """Draft-only by default; approve() issues a short-lived ticket for execute."""

    def __init__(self, persona_zero: str = PERSONA_ZERO_DEFAULT):
        if not persona_zero:
            raise ValueError("Zero persona required")
        self.persona_zero = persona_zero
        self._tickets: Dict[str, HitlTicket] = {}

    def draft(self, engagement_id: str, payload: str = "") -> HitlTicket:
        tid = f"draft-{engagement_id}-{int(time.time())}"
        ph = hashlib.sha256(payload.encode() if isinstance(payload, str) else payload).hexdigest()
        t = HitlTicket(ticket_id=tid, approved=False, persona_zero=self.persona_zero,
                       expires_at=time.time() + EXPIRY_WINDOW_SECONDS, payload_hash=ph)
        self._tickets[tid] = t
        return t

    def approve(self, ticket_id: str, actor: str) -> HitlTicket:
        if actor != self.persona_zero and actor not in ("CEO", "PRES", "PERSONA[0]", "CHAIRMAN"):
            raise ThireLawError(HITL_REQUIRED_CODE, f"actor {actor!r} cannot approve")
        t = self._tickets.get(ticket_id)
        if t is None:
            raise ThireLawError(HITL_REQUIRED_CODE, "unknown ticket")
        t.approved = True
        t.expires_at = time.time() + EXPIRY_WINDOW_SECONDS
        return t

    def require_execute(self, ticket: Optional[HitlTicket]) -> None:
        if ticket is None or not ticket.valid():
            raise ThireLawError(HITL_REQUIRED_CODE, "execute refused")
