"""_non_collabs2 substrate CORE OE bind package."""
from __future__ import annotations
import json
from pathlib import Path

SERIES = "ECXIOSX-ECXIBOT-CORE-OE-NON-COLLABS2-REPO-WIRE-20261225"
ATTR = "POWERED BY ECXI · MANAGED BY ENERGY CAPITAL LLC"
SUB_URL = "https://github.com/energycapitalx0/_non_collabs2"
CORE = ["traefik", "authentik-lqhe", "globexdata-appstack", "perplexica-xlet"]


def _paths():
    here = Path(__file__).resolve()
    return [
        here.parents[4] / "registers" / "CORE-OE-STACKS.json",
        Path("/opt/data/ECXIOSX-ECXIBOT-CORE-OE-NON-COLLABS2-REPO-WIRE-20261225/registers/CORE-OE-STACKS.json"),
        Path("/opt/data/github-energycapitalx0/_non_collabs2/oe/core/CORE-OE-STACKS.json"),
        Path("/opt/ecxiosx/substrates/non-collabs2/CORE-OE-STACKS.json"),
    ]


def load_register() -> dict:
    for p in _paths():
        if p.exists():
            return json.loads(p.read_text())
    raise FileNotFoundError("CORE-OE-STACKS.json not found")


def verify() -> dict:
    reg = load_register()
    ids = [s.get("id") for s in reg.get("stacks") or []]
    ok = all(c in ids for c in CORE) and reg.get("substrate_repo") == SUB_URL
    return {
        "ok": ok,
        "substrate": reg.get("substrate_repo"),
        "ids": ids,
        "all_core_up": reg.get("all_core_up"),
        "domains_n": reg.get("upstream_domain_n"),
        "series": reg.get("series"),
    }


def productization_package() -> dict:
    v = verify()
    return {
        "package": "ai.ecxi.non_collabs2_repo_core",
        "series": SERIES,
        "verdict": "NON_COLLABS2_CORE_OE_WIRED" if v["ok"] else "INCOMPLETE",
        "verify": v,
        "attribution": ATTR,
    }
