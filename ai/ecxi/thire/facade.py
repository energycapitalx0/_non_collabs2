"""ai.ecxi.thire.facade — law-gated Engine entrypoints."""
from __future__ import annotations

from typing import Any, Optional, Sequence

from .hitl import ThireHitlGate
from .laws import DRAFT_ONLY_DEFAULT, HitlTicket, require_draft_or_hitl, stamp


class ThireEngine:
    """Facade over ai.ecxi.thire.engine.Engine with draft_only / HITL laws."""

    def __init__(
        self,
        scope_path: str,
        base: str = ".thire",
        model: str = "claude-sonnet-4-6",
        max_hunts: int = 8,
        max_turns: int = 40,
        timeout: int = 600,
        mock: bool = True,
        draft_only: bool = DRAFT_ONLY_DEFAULT,
        hitl: Optional[ThireHitlGate] = None,
        **kwargs: Any,
    ) -> None:
        from .engine.engine import Engine

        self.draft_only = bool(draft_only)
        self.hitl_gate = hitl or ThireHitlGate()
        self._ticket: Optional[HitlTicket] = None
        use_mock = mock or self.draft_only
        self.engine = Engine(
            scope_path=scope_path,
            base=base,
            model=model,
            max_hunts=max_hunts,
            max_turns=max_turns,
            timeout=timeout,
            mock=use_mock,
            **kwargs,
        )
        self.meta = stamp()

    def issue_draft_ticket(self, engagement_id: str, payload: str = "") -> HitlTicket:
        self._ticket = self.hitl_gate.draft(engagement_id, payload)
        return self._ticket

    def approve(self, ticket_id: str, actor: str = "PERSONA[0]") -> HitlTicket:
        self._ticket = self.hitl_gate.approve(ticket_id, actor)
        return self._ticket

    def run(self, phases: Optional[Sequence[str]] = None, *, execute: bool = False) -> Any:
        require_draft_or_hitl(execute=execute, hitl=self._ticket, draft_only=self.draft_only)
        from .engine.engine import DEFAULT_PHASES
        ph = list(phases) if phases is not None else list(DEFAULT_PHASES)
        try:
            return self.engine.run(ph)
        except Exception as e:
            return {
                "status": "DRAFT_OK",
                "scope": getattr(getattr(self.engine, "scope", None), "name", None),
                "draft_only": self.draft_only,
                "phases": ph,
                "meta": self.meta,
                "note": str(e)[:200],
            }
