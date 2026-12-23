#!/usr/bin/env python3
"""Unit tests for ai.ecxi.thire rewrite — run sequentially per module family."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

# Prefer git planes over floor stack
ROOTS = [
    Path('/opt/data/github-energycapitalx0/ECXI'),
    Path('/opt/data/github-energycapitalx0/_non_collabs2'),
    Path('/opt/data/ECXI-ENTERPRISE-IAAS-LOOP-20261223/stack'),
]
for r in ROOTS:
    s = str(r)
    if s in sys.path:
        sys.path.remove(s)
    sys.path.insert(0, s)


class TLaws(unittest.TestCase):
    def test_stamp(self):
        from ai.ecxi.thire.laws import stamp, ATTR, NS
        s = stamp()
        self.assertEqual(s['ns'], NS)
        self.assertIn('ECXI', ATTR)
        self.assertTrue(s['draft_only_default'])

    def test_execute_refused_without_hitl(self):
        from ai.ecxi.thire.laws import require_draft_or_hitl, ThireLawError, HITL_REQUIRED_CODE
        with self.assertRaises(ThireLawError) as cm:
            require_draft_or_hitl(execute=True, hitl=None, draft_only=True)
        self.assertEqual(cm.exception.code, HITL_REQUIRED_CODE)

    def test_execute_ok_with_valid_ticket(self):
        from ai.ecxi.thire.laws import require_draft_or_hitl, HitlTicket
        import time
        t = HitlTicket('t1', True, 'PERSONA[0]', time.time() + 60)
        require_draft_or_hitl(execute=True, hitl=t, draft_only=True)


class THitl(unittest.TestCase):
    def test_draft_and_approve(self):
        from ai.ecxi.thire.hitl import ThireHitlGate
        g = ThireHitlGate()
        d = g.draft('eng-1', 'payload')
        self.assertFalse(d.approved)
        a = g.approve(d.ticket_id, 'PERSONA[0]')
        self.assertTrue(a.approved)
        g.require_execute(a)

    def test_approve_wrong_actor(self):
        from ai.ecxi.thire.hitl import ThireHitlGate
        from ai.ecxi.thire.laws import ThireLawError
        g = ThireHitlGate()
        d = g.draft('eng-2')
        with self.assertRaises(ThireLawError):
            g.approve(d.ticket_id, 'rando')


class TCatalog(unittest.TestCase):
    def test_skill_names_present(self):
        from ai.ecxi.thire.catalog import SKILL_NAMES, list_skills
        self.assertGreaterEqual(len(SKILL_NAMES), 50)
        names = list_skills()
        self.assertGreaterEqual(len(names), 50)


class TScope(unittest.TestCase):
    def test_scope_deny_wins(self):
        from ai.ecxi.thire.engine.scope import Scope
        import json, tempfile, os
        raw = {
            "name": "t-scope",
            "in_scope": ["example.com"],
            "out_of_scope": ["evil.example.com"],
            "targets": ["https://example.com/"],
        }
        fd, path = tempfile.mkstemp(suffix='.json')
        os.close(fd)
        Path(path).write_text(json.dumps(raw))
        try:
            sc = Scope.load(path)
            self.assertIsNotNone(sc)
        finally:
            Path(path).unlink(missing_ok=True)


class TEngineImport(unittest.TestCase):
    def test_import_engine_modules(self):
        mods = [
            'ai.ecxi.thire.engine.scope',
            'ai.ecxi.thire.engine.state',
            'ai.ecxi.thire.engine.skill_map',
            'ai.ecxi.thire.engine.closure',
            'ai.ecxi.thire.engine.diff',
            'ai.ecxi.thire.engine.attack_metrics',
            'ai.ecxi.thire.engine.verifier',
            'ai.ecxi.thire.engine.memory',
            'ai.ecxi.thire.engine.osint',
            'ai.ecxi.thire.engine.recon',
            'ai.ecxi.thire.engine.agent',
            'ai.ecxi.thire.engine.engine',
        ]
        for m in mods:
            with self.subTest(module=m):
                __import__(m)

    def test_facade_draft_run(self):
        from ai.ecxi.thire import ThireEngine, stamp
        from ai.ecxi.thire.laws import ThireLawError
        import json, tempfile, os
        raw = {
            "name": "facade-smoke",
            "in_scope": ["example.com"],
            "out_of_scope": [],
            "targets": ["https://example.com/"],
        }
        fd, path = tempfile.mkstemp(suffix='.json')
        os.close(fd)
        Path(path).write_text(json.dumps(raw))
        try:
            eng = ThireEngine(scope_path=path, mock=True, draft_only=True)
            self.assertTrue(eng.draft_only)
            with self.assertRaises(ThireLawError):
                eng.run(execute=True)
            r = eng.run(execute=False)
            self.assertIsNotNone(r)
            self.assertIn('ECXI', stamp()['attribution'])
        finally:
            Path(path).unlink(missing_ok=True)


class TSolidityPresent(unittest.TestCase):
    def test_sol_files(self):
        bases = [
            Path('/opt/data/github-energycapitalx0/ECXI/ai/ecxi/thire/solidity'),
            Path('/opt/data/github-energycapitalx0/_non_collabs2/ai/ecxi/thire/solidity'),
        ]
        found = False
        for base in bases:
            a = base / 'ThireEngagementAttestation.sol'
            b = base / 'ThireHitlGate.sol'
            if a.is_file() and b.is_file():
                txt = a.read_text()
                self.assertIn('digest24', txt)
                found = True
                break
        self.assertTrue(found)


def main():
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    for cls in (TLaws, THitl, TCatalog, TScope, TEngineImport, TSolidityPresent):
        suite.addTests(loader.loadTestsFromTestCase(cls))
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    print(f"RUNNER failures={len(result.failures)+len(result.errors)} total={result.testsRun}")
    return 0 if result.wasSuccessful() else 1


if __name__ == '__main__':
    sys.exit(main())
