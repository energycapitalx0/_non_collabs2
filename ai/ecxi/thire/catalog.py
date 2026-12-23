"""ai.ecxi.thire.catalog — skill arsenal path references (bodies stay on disk)."""
from __future__ import annotations

import os
from pathlib import Path
from typing import List, Optional

# Upstream thire skills of record (path-referenced; not inlined).
SKILL_NAMES = ['apk-redteam-pipeline', 'bb-local-toolkit', 'bb-methodology', 'bug-bounty', 'bugcrowd-reporting', 'cloud-iam-deep', 'enterprise-vpn-attack', 'evidence-hygiene', 'exploit-completion', 'hunt-api-misconfig', 'hunt-aspnet', 'hunt-ato', 'hunt-auth-bypass', 'hunt-brute-force', 'hunt-business-logic', 'hunt-cache-poison', 'hunt-captcha-bypass', 'hunt-cicd', 'hunt-clickjacking', 'hunt-cloud-misconfig', 'hunt-cors', 'hunt-csrf', 'hunt-deserialization', 'hunt-dispatch', 'hunt-dom', 'hunt-exceptional-conditions', 'hunt-file-upload', 'hunt-fintech-graphql', 'hunt-forgot-password', 'hunt-graphql', 'hunt-grpc', 'hunt-host-header', 'hunt-html-injection', 'hunt-http-smuggling', 'hunt-idor', 'hunt-jwt-crypto', 'hunt-k8s', 'hunt-laravel', 'hunt-ldap', 'hunt-lfi', 'hunt-llm-ai', 'hunt-mfa-bypass', 'hunt-misc', 'hunt-nextjs', 'hunt-nodejs', 'hunt-nosqli', 'hunt-ntlm-info', 'hunt-oauth', 'hunt-open-redirect', 'hunt-race-condition', 'hunt-rag-vector', 'hunt-rce', 'hunt-saml', 'hunt-session', 'hunt-shadow-api', 'hunt-sharepoint', 'hunt-source-leak', 'hunt-spa-api', 'hunt-springboot', 'hunt-sqli', 'hunt-ssrf', 'hunt-ssti', 'hunt-subdomain', 'hunt-tls-network', 'hunt-websocket', 'hunt-xss', 'hunt-xxe', 'ios-redteam-pipeline', 'm365-entra-attack', 'meme-coin-audit', 'mid-engagement-ir-detection', 'offensive-osint', 'okta-attack', 'osint-methodology', 'recon-scope-triage', 'redteam-mindset', 'redteam-report-template', 'regression-hunting', 'report-writing', 'security-arsenal', 'supply-chain-attack-recon', 'triage-validation', 'vmware-vcenter-attack', 'web2-recon', 'web3-audit']

DEFAULT_SKILLS_CANDIDATES = (
    os.environ.get("ECXI_THIRE_SKILLS_DIR"),
    str(Path(__file__).resolve().parents[4] / "skills") if False else None,
    "/opt/data/github-energycapitalx0/thire/skills",
    str(Path.home() / ".claude" / "skills"),
)


def resolve_skills_dir(override: Optional[str] = None) -> Optional[Path]:
    if override:
        p = Path(override).expanduser()
        return p if p.is_dir() else None
    for c in DEFAULT_SKILLS_CANDIDATES:
        if not c:
            continue
        p = Path(c).expanduser()
        if p.is_dir():
            return p
    return None


def list_skills(skills_dir: Optional[str] = None) -> List[str]:
    d = resolve_skills_dir(skills_dir)
    if d is None:
        return list(SKILL_NAMES)
    return sorted([p.name for p in d.iterdir() if p.is_dir()])


def skill_path(name: str, skills_dir: Optional[str] = None) -> Optional[Path]:
    d = resolve_skills_dir(skills_dir)
    if d is None:
        return None
    p = d / name
    return p if p.exists() else None
