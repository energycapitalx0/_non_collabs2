#!/usr/bin/env python3
from __future__ import annotations
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "oe" / "packages"))
CORE = ["traefik", "authentik-lqhe", "globexdata-appstack", "perplexica-xlet"]
# upstream untouched
MARKERS = ["README.md", "LICENSE", "action.sh", "OSINT", "A2A Security Assessment", "src"]

def test_register():
    reg = json.loads((ROOT / "oe/core/CORE-OE-STACKS.json").read_text())
    assert [s["id"] for s in reg["stacks"]] == CORE
    assert reg["substrate_repo"].endswith("_non_collabs2")

def test_doctrine():
    assert (ROOT / "doctrine/ECXIOSX/CORE-OE/DOCTRINE-CORE-OE-STACKS.md").exists()

def test_scripts():
    assert (ROOT / "scripts/non-collabs2-core-oe-ensure.sh").exists()
    assert (ROOT / "oe/stages/S7i-non-collabs2-repo-core-oe.sh").exists()

def test_pkg():
    from ai.ecxi.non_collabs2_repo_core import productization_package
    assert productization_package()["verdict"] == "NON_COLLABS2_CORE_OE_WIRED"

def test_upstream_untouched():
    # presence markers
    assert (ROOT / "OSINT").is_dir()
    assert (ROOT / "A2A Security Assessment").is_dir()
    assert (ROOT / "README.md").is_file()
    assert (ROOT / "LICENSE").is_file()
    assert (ROOT / "action.sh").is_file()
    # hash check files
    import hashlib
    pre = {"README.md": "a3eab31eaf3501e6fe337c030ac7cfe3", "LICENSE": "1fe652e6cff0e267b21afde286c3243a", "action.sh": "8d913b2ee769e1bee4e386edee4e07a8", "OSINT": "DIR", "A2A Security Assessment": "DIR", "src": "DIR"}
    for m, h in pre.items():
        p = ROOT / m
        if h == "DIR":
            assert p.is_dir(), m
        else:
            assert hashlib.md5(p.read_bytes()).hexdigest() == h, m

def test_knowledge_index():
    d = json.loads((ROOT / "knowledge-index/DOMAINS.json").read_text())
    assert d["n"] >= 10
    assert "OSINT" in d["domains"]

def main():
    failed = 0
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for t in tests:
        try:
            t(); print("PASS", t.__name__)
        except Exception as e:
            failed += 1; print("FAIL", t.__name__, e)
    print(f"RESULT {len(tests)-failed}/{len(tests)} fail={failed}")
    return 0 if failed == 0 else 1
if __name__ == "__main__":
    raise SystemExit(main())
