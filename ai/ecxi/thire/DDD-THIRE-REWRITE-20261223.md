# DDD-THIRE-REWRITE-20261223

## Product
ECXI Thire — engagement engine productization under `ai.ecxi.thire.*`

## Classes
- `ai.ecxi.thire.laws` — draft_only / HITL fail-closed
- `ai.ecxi.thire.hitl.ThireHitlGate`
- `ai.ecxi.thire.catalog` — skill path references (85 skills)
- `ai.ecxi.thire.engine.*` — ported modules: agent, attack_metrics, closure, diff, engine, memory, osint, recon, scope, skill_map, state, verifier
- `ai.ecxi.thire.facade.ThireEngine`
- `ai.ecxi.thire.solidity.ThireEngagementAttestation`
- `ai.ecxi.thire.solidity.ThireHitlGate`

## Laws
1. draft_only default
2. HITL required for execute
3. scope deny-wins in code
4. skills path-referenced (no inline exploit bodies)
5. attribution immutable

## Honest stamps
- APK/device N/A
- Live Burp/Claude agent paths mock by default on this plane
- Upstream tests under thire/engine/test_*.py remain upstream; rewrite suite covers laws+import+sol presence

## Attribution
POWERED BY ECXI · MANAGED BY ENERGY CAPITAL LLC
