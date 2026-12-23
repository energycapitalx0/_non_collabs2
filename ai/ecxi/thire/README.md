# ai.ecxi.thire

ECXI productization rewrite of [energycapitalx0/thire](https://github.com/energycapitalx0/thire)
into the `ai.ecxi.thire.*` namespace (Python + Solidity).

**POWERED BY ECXI · MANAGED BY ENERGY CAPITAL LLC**  
CHRIS=CHAIRMAN · MELODIE=GOVERNESS

## Layout

```
ai/ecxi/thire/
  laws.py          draft_only / HITL laws
  hitl.py          ThireHitlGate
  catalog.py       85 skills path-referenced
  facade.py        ThireEngine law-gated entry
  engine/          ported engine modules (scope, recon, rank, map, hunt, …)
  solidity/        ThireEngagementAttestation.sol + ThireHitlGate.sol
  tests/           sequential unit tests
```

## Laws

- `draft_only=True` by default — `execute=True` without valid HITL → `hitl-required`
- Scope deny-wins retained from upstream
- Skill bodies stay on disk (`/opt/data/github-energycapitalx0/thire/skills`); catalog lists names only
- No live intrusive path without HITL + allow_intrusive

## Test

```bash
PYTHONPATH=/opt/data/github-energycapitalx0/_non_collabs2 \
  python3 ai/ecxi/thire/tests/test_ai_ecxi_thire.py
```

## Upstream

Source engine: thire `engine/*.py` v2.1.0 (claude-bughunter lineage), rewritten under PEP420 `ai.ecxi.thire`.
