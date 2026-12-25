"""ECXIBOT bind to _non_collabs2 CORE knowledge substrate."""
from __future__ import annotations

SERIES = "ECXIOSX-ECXIBOT-CORE-OE-NON-COLLABS2-REPO-WIRE-20261225"
ATTR = "POWERED BY ECXI · MANAGED BY ENERGY CAPITAL LLC"
SUB = "https://github.com/energycapitalx0/_non_collabs2"
DUAL = "ecxibots//cipherbots"
CORE = ["traefik", "authentik-lqhe", "globexdata-appstack", "perplexica-xlet"]


def runtime_depends() -> dict:
    return {"substrate": SUB, "class": "CORE_KNOWLEDGE_RUNTIME", "stacks": list(CORE)}


def verify() -> dict:
    return {
        "ok": SUB.endswith("_non_collabs2") and len(CORE) == 4,
        "runtime": runtime_depends(),
        "dual_name": DUAL,
        "osint_classes": [
            "ecxi-osint-intel-intake",
            "ecxi-osint-tech-dash",
            "ecxi-osint-bugbounty-ledgers",
        ],
    }


def productization_package() -> dict:
    v = verify()
    return {
        "package": "ai.ecxi.ecxibot_non_collabs2_core",
        "series": SERIES,
        "verdict": "ECXIBOT_NON_COLLABS2_BOUND" if v["ok"] else "INCOMPLETE",
        "verify": v,
        "attribution": ATTR,
    }
