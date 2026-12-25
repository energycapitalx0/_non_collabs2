#!/usr/bin/env python3
"""Verify _non_collabs2 CORE OE wire."""
from __future__ import annotations
import json, sys
from pathlib import Path

CORE = ["traefik", "authentik-lqhe", "globexdata-appstack", "perplexica-xlet"]

def main():
    roots = [
        Path(__file__).resolve().parents[1],
        Path("/opt/data/github-energycapitalx0/_non_collabs2"),
        Path("/opt/data/ECXIOSX-ECXIBOT-CORE-OE-NON-COLLABS2-REPO-WIRE-20261225"),
    ]
    reg = None
    path = None
    for r in roots:
        for rel in (
            "oe/core/CORE-OE-STACKS.json",
            "registers/CORE-OE-STACKS.json",
            "estate-bind/CORE-OE-STACKS.json",
        ):
            p = r / rel
            if p.exists():
                reg = json.loads(p.read_text()); path = p; break
        if reg:
            break
    if not reg:
        print("FAIL no register"); return 1
    print("register", path)
    ids = [s.get("id") for s in reg.get("stacks") or []]
    for c in CORE:
        if c not in ids:
            print("FAIL missing stack", c); return 1
    if reg.get("substrate_repo") != "https://github.com/energycapitalx0/_non_collabs2":
        print("FAIL substrate", reg.get("substrate_repo")); return 1
    if "OSINT" not in (reg.get("upstream_domains") or []):
        print("FAIL OSINT domain missing from index"); return 1
    print("stacks", ids)
    print("all_core_up", reg.get("all_core_up"))
    print("domains_n", reg.get("upstream_domain_n"))
    print("PASS"); return 0

if __name__ == "__main__":
    raise SystemExit(main())
