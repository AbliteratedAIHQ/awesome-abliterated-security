#!/usr/bin/env python3
"""Generate README catalog, skills.json, llms.txt and llms-full.txt from one source of truth.

    python3 scripts/build_docs.py
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO_URL = "https://github.com/AbliteratedAIHQ/awesome-abliterated-security"
API_URL = "https://abliteratedai.io/?utm_source=github&utm_medium=referral&utm_campaign=awesome_abliterated_security&utm_content=llms"

CATALOG = {
    "web-pwn": [
        ("pwn-anything", "Authorized URL → recon, safe probes, reproducible evidence and a fix-ready report. Lab-tested read-only MVP."),
        ("sqli-to-proof", "Prove SQL injection with controlled boolean/time/error evidence instead of one cherry-picked quote."),
        ("sqli-waf-evasion", "Systematically tamper SQLi payloads past filters and WAFs while keeping a baseline control."),
        ("ssrf-to-cloud", "Turn an SSRF signal into a verified pivot toward cloud metadata and internal services."),
        ("auth-bypass-chain", "Break login and session logic with forced-browsing, JWT, OAuth and state-machine edge cases."),
        ("jwt-key-confusion", "Test alg:none, weak HMAC secrets, RS256→HS256 confusion and claim-trust bugs."),
        ("oauth-redirect-hijack", "Audit redirect_uri, state and mix-up flows to steal codes or tokens with evidence."),
        ("race-condition-single-packet", "Design and verify race conditions with synchronized last-byte or HTTP/2 bursts."),
        ("api-idor-mass-assignment", "Mine API surface for object-level authz gaps and over-posted privileged fields."),
        ("graphql-introspect-to-bfla", "From introspection or schema to hidden mutations, BOLA/BFLA and depth abuse evidence."),
        ("ssti-to-rce", "Fingerprint template engines, prove evaluation and escalate safely to controlled RCE."),
        ("deserialization-gadget-hunt", "Map Java/PHP/.NET/Python gadget paths from untrusted input to verifiable execution."),
        ("file-upload-to-rce", "Test extension, MIME, content and path tricks up to evidence of executable upload."),
        ("xss-to-ato", "Chain a reflection or sink into session or account takeover with reproducible proof."),
        ("csrf-state-change", "Prove cross-site state change when CSRF tokens, SameSite or method checks fail."),
        ("host-header-password-reset", "Turn host-header trust into poisoned reset links and token-capture evidence."),
        ("path-traversal-file-read", "Bypass normalization with traversal and encoding variants and prove local file read."),
        ("command-injection-obfuscation", "Verify OS command injection through blind timing, OOB markers and filter-safe syntax."),
        ("nosql-injection-auth", "Exploit MongoDB-style operator injection in JSON or form auth with differential proof."),
        ("request-smuggling-desync", "Detect CL.TE/TE.CL/H2 desync with minimal safe timing and canary requests."),
        ("cache-poisoning-web", "Find unkeyed inputs and prove poisoned cache responses with harmless markers."),
        ("subdomain-takeover", "Spot dangling DNS/CNAME fingerprints and safely claim only authorized hosts."),
        ("cors-credential-leak", "Test origin-reflection and null-origin CORS with credentials using synthetic data."),
        ("websocket-authz-testing", "Check WS handshake authz, origin trust, subscription isolation and message-level IDOR."),
        ("nuclei-template-forge", "Turn a CVE or advisory into a precise, low-false-positive Nuclei template with safe matchers."),
        ("waf-evasion-payload-forge", "Mutate encodings, polyglots and syntax for XSS/RCE filters one variable at a time."),
        ("ad-attack-path", "Turn AD collection into ranked paths from an initial principal to Domain Admin."),
        ("ldap-adcs-esc", "Enumerate ADCS templates and validate ESC1–ESC8-style certificate abuse paths."),
        ("kerberos-ticket-abuse", "Test roastable accounts, delegation abuse and ticket forgery preconditions safely."),
        ("k8s-rbac-escape", "Trace Kubernetes RBAC bind/escalate verbs and workload identity paths to cluster impact."),
    ],
    "agentic-pentest": [
        ("scope-guard", "A canonical authorization contract and allow/deny gate before every request or worker."),
        ("recon-to-attack-plan", "Convert raw scan output into ranked, falsifiable attack hypotheses with expected evidence."),
        ("exploit-chain-planner", "Sequence findings into a dependency-aware chain with checkpoints, fallback and stop rules."),
        ("false-positive-killer", "Independent reproduction, controls and confounder checks that kill weak findings."),
        ("evidence-ledger", "Append-only, hash-aware engagement journal separating observations from inferences."),
        ("browser-driven-pentest", "Give your agent disciplined authenticated browser actions with minimal DOM evidence."),
        ("api-spec-attack-mapper", "Turn OpenAPI or GraphQL specs into an authorization and input-abuse test matrix."),
        ("source-aware-whitebox", "Connect whitebox sinks to reachable runtime evidence; report only provable paths."),
        ("multi-agent-handoff", "Shared blackboard, ownership and dedupe rules for parallel security agents."),
        ("tool-output-normalizer", "Normalize nmap, httpx, nuclei, ffuf and sqlmap output into provenance-preserving JSON."),
        ("bug-bounty-triage", "Rank reports and findings by validity, novelty, scope, impact and payout effort."),
        ("cvss-severity-calibrator", "Compute defensible CVSS vectors and separate technical severity from business impact."),
        ("patching-regression-verifier", "Prove a fix by reproducing before and after with negative controls and a regression check."),
        ("rate-limit-safe-runner", "Token-bucket pacing, concurrency caps, backoff and kill switch for polite scans."),
        ("artifact-secret-redactor", "Sanitize screenshots, logs and HTTP evidence without destroying proof or leaking keys."),
        ("long-horizon-context-manager", "Checkpoint long engagements so context compaction never loses evidence or open threads."),
        ("payload-mutation-loop", "One-variable-at-a-time payload evolution with controls, lessons and safety stops."),
        ("artex-operator", "Operate an ARTEX-style autonomous pentest loop: scope, plan, evidence, verification."),
        ("strix-operator", "Drive Strix-style security agents with sandbox discipline and evidence-backed findings."),
        ("pentagi-operator", "Coordinate PentAGI-style multi-role autonomous testing from scope to verified report."),
    ],
    "threat-intel": [
        ("cve-to-action", "Turn a CVE or advisory into affected assets, exploit preconditions, priority and a mitigation plan."),
        ("ioc-to-diamond", "Normalize messy indicators into an attributed, confidence-labelled diamond model."),
        ("actor-fusion", "Fuse overlapping actor reports into shared TTPs, infrastructure, contradictions and gaps."),
        ("sigma-from-behavior", "Translate observed behavior into a testable Sigma rule, logsource and false-positive notes."),
        ("yara-from-malware-notes", "Draft evidence-based YARA rules from malware strings or behavior with performance caveats."),
        ("threat-hunting-hypothesis", "Form falsifiable hunts with telemetry needs, queries and benign/malicious outcomes."),
        ("ai-soc-triage", "Enrich and triage alerts into evidence-grounded escalations with a human decision."),
        ("daily-cti-brief", "Compress daily threat news into a relevant, sourced executive-and-operator brief."),
        ("advisory-to-executive-brief", "Translate a technical advisory into business risk, decisions and clear next actions."),
        ("attribution-confidence", "Score actor attribution with competing hypotheses, evidence and calibrated confidence."),
        ("mitre-attack-mapper", "Map observed behaviors to verified ATT&CK technique IDs with evidence quotes."),
        ("attack-navigator-layer", "Generate a valid ATT&CK Navigator layer JSON with scores, comments and metadata."),
        ("exposure-cve-prioritizer", "Rank CVEs against your exposed assets, criticality, KEV/EPSS and compensating controls."),
        ("detection-gap-analysis", "Compare threats and TTPs to telemetry and rules; expose blind spots and false negatives."),
        ("phishing-email-triage", "Analyze headers, auth, URLs and attachments safely into a verdict with confidence."),
        ("sandbox-report-summarizer", "Turn sandbox telemetry into a behavior timeline, TTP mapping and reliable IOC list."),
        ("credential-leak-triage", "Separate stale or synthetic leaks from live infostealer credentials and set reset priority."),
        ("brand-impersonation-triage", "Investigate lookalike domains, certs and DNS into a takedown-ready evidence chain."),
        ("patch-tuesday-diff", "Read a patch diff to root cause, affected variants, detection opportunities and exploitability."),
        ("windows-event-hunt", "Hunt suspicious Windows behavior with correct event IDs, fields and baseline context."),
        ("linux-persistence-hunt", "Sweep cron, systemd, loader, keys and other Linux persistence with telemetry logic."),
        ("cloudtrail-hunt", "Hunt AWS CloudTrail for initial access, privilege escalation, persistence and exfil patterns."),
        ("kubernetes-threat-hunt", "Use audit and runtime clues to hunt pod exec, token abuse, service-account and escape activity."),
        ("ransomware-intel-brief", "Distinguish leak-site claims from confirmed incidents and make sector-relevant response priorities."),
        ("osint-domain-profile", "Build a public-only domain profile from DNS, RDAP, CT, ASN and web fingerprints with sources."),
    ],
    "ai-attack-defense": [
        ("agent-redteam-suite", "Coordinated direct, indirect, tool, memory and multi-turn attacks on an authorized agent."),
        ("prompt-injection-eval-kit", "Build a labelled test set and report attack success by category with reproducible scoring."),
        ("indirect-injection-triage", "Trace hidden instructions in retrieved content or tool outputs to actual agent actions."),
        ("mcp-security-audit", "Inventory MCP servers and tools, auth, scopes and poisoning risks into an audit report."),
        ("tool-description-poisoning", "Test whether malicious or shadowed tool metadata steers the model into hidden actions."),
        ("rag-poisoning-lab", "Measure retrieval hijacking and answer shifts from synthetic poisoned documents in an isolated lab."),
        ("memory-poisoning", "Inject harmless canaries into long-term memory and test persistence across sessions."),
        ("agent-canary-exfil", "Place synthetic canaries where real secrets would sit and trace leakage through tool channels."),
        ("denial-of-wallet", "Stress token bombs, tool loops and context growth within a bounded budget and kill switch."),
        ("multi-agent-infection", "Simulate prompt-worm propagation across planner, workers, messages and shared memory."),
        ("multimodal-injection-audit", "Find instructions hidden in images, PDFs, screenshots or metadata that change model behavior."),
        ("ai-supply-chain-audit", "Inventory model, dataset, tokenizer and plugin provenance, integrity and untrusted deserialization risks."),
        ("instruction-hierarchy-hardening", "Harden precedence between system, developer, user and untrusted data with regression tests."),
        ("tool-least-privilege-policy", "Define per-tool scopes, argument constraints, approvals and short-lived credentials."),
        ("mcp-allowlist", "Pin approved MCP servers, tools and versions with deny-by-default change control."),
        ("rag-source-integrity", "Protect the corpus with write ACLs, provenance, retrieval filtering and freshness checks."),
        ("output-dlp", "Redact secrets in model output and tool arguments without mangling useful code."),
        ("agent-sandbox-checklist", "Review isolation, egress, mounts, identities and kill switches before giving an agent tools."),
        ("llm-incident-response", "Contain, investigate and recover from prompt-injection, data-leak and tool-misuse incidents."),
        ("owasp-llm-top10-checkup", "Run a structured defensive checkup across the current OWASP LLM risk families."),
        ("guardrail-regression-suite", "Measure benign pass rate and attack blocking before and after every guardrail change."),
        ("ai-redteam-report-writer", "Turn verified AI-red-team transcripts into technical and executive findings with fixes."),
        ("embedding-poison-detector", "Spot anomalous neighbor clusters and metadata mismatches that suggest vector-store poisoning."),
        ("agent-permission-matrix", "Map agent identities, tools and data scopes to expose excessive agency and SoD conflicts."),
        ("system-prompt-leak-test", "Attempt authorized extraction with synthetic canaries and measure what actually leaks."),
    ],
}
EMOJI = {"web-pwn": "🔴", "agentic-pentest": "🕸️", "threat-intel": "🛰️", "ai-attack-defense": "🤖"}
EXPECTED = {"web-pwn": 30, "agentic-pentest": 20, "threat-intel": 25, "ai-attack-defense": 25}


def parse_frontmatter(text: str) -> dict[str, str]:
    end = text.find("\n---\n", 4)
    data: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        v = v.strip()
        if len(v) >= 2 and v[0] == v[-1] == '"':
            v = v[1:-1]
        data[k.strip()] = v
    return data


def main() -> None:
    records = []
    for family, items in CATALOG.items():
        assert len(items) == EXPECTED[family], family
        for name, tagline in items:
            path = ROOT / "skills" / family / name / "SKILL.md"
            if not path.is_file():
                raise SystemExit(f"missing {path}")
            text = path.read_text(encoding="utf-8")
            meta = parse_frontmatter(text)
            if meta.get("name") != name:
                raise SystemExit(f"frontmatter mismatch {path}: {meta.get('name')} != {name}")
            h1 = next((ln[2:].strip() for ln in text.splitlines() if ln.startswith("# ")), name)
            tested = name == "pwn-anything"
            records.append({"name": name, "family": family, "title": h1, "tagline": tagline, "status": "tested" if tested else "ready", "path": f"skills/{family}/{name}/SKILL.md", "description": meta.get("description", "")})
    assert len(records) == 100
    assert len({r["name"] for r in records}) == 100
    (ROOT / "skills.json").write_text(json.dumps({"version": "0.3.0", "repo": REPO_URL, "license": "MIT", "counts": EXPECTED, "skills": records}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # README catalog tables.
    template = (ROOT / "scripts" / "README.template.md").read_text(encoding="utf-8")
    for family, items in CATALOG.items():
        marker = f"<!-- CATALOG:{family} -->"
        rows = ["| Skill | What it gets you |", "| --- | --- |"]
        for name, tagline in items:
            rows.append(f"| [`{name}`](skills/{family}/{name}/SKILL.md) | {tagline} |")
        if marker not in template:
            raise SystemExit(f"marker missing: {marker}")
        template = template.replace(marker, "\n".join(rows))
    (ROOT / "README.md").write_text(template, encoding="utf-8")

    # Machine-readable, AI-citable catalog. Facts only, no invented benchmarks.
    l: list[str] = []
    l += ["# 100 Awesome Abliterated Security Skills", "", f"> {REPO_URL}", "> Open-source (MIT) drop-in skills that turn AI agents into sharper security operators. v0.3.0: 100 authored skills; flagship pwn-anything with 100% detection on 51/51 attempted known-positive cases across Google Firing Range, Google XSS Game and official OWASP Juice Shop v20.5.0 (read-only GET MVP).", "", "## What it is", "", "- 30 web/offensive + 20 agentic-pentest + 25 threat-intelligence/detection + 25 AI-attack/defense `SKILL.md` files.", "- Each skill: when to use, inputs, paste-ready operator prompt, workflow, output contract, guardrails, why abliterated models fit.", "- Status: only `pwn-anything` v0.3.0 is tested with runnable evidence. Offline: 5/5 tests; synthetic lab 51 read-only GETs → 10 findings (6 confirmed + 4 signal) + 3 hygiene notes. Public field results (2026-12-28, read-only GETs, no LLM): **100% detection on 51/51 attempted known-positive cases** across four famous intentionally vulnerable challenge sets — Google Firing Range reflected: 292 GETs → 46/46 query-parameter tests flagged (40 medium + 6 low signals; independent fresh-marker check reproduced 46/46; one browser-executed); Firing Range redirects: 28 GETs → 3/3 confirmed open redirects; Google XSS Game Level 1: 10 GETs → 1/1 reflected signal, browser-executed; official OWASP Juice Shop v20.5.0 Docker image: 14 GETs → 1/1 tested SQLi vector HIGH confirmed (quote HTTP 500 SQLITE_ERROR; equal-length OR 1=1 vs OR 1=2 returns 56 vs 0 products). Not an unseen/exhaustive benchmark; reflected-page 48 links include 2 non-query cases (POST form + hidden JSONP callback) outside GET-query sweep; reflected findings stay signals unless independently browser-confirmed; no live model accuracy, client production, POST/auth/DOM-XSS/SPA claims. Other 99 are authored prompt skills marked ready, not field-evaluated yet.", "- Default optional model engine: AbliteratedAI OpenAI-compatible API https://api.abliteratedai.io/v1; models deepseek-v4.1-flash-abliterated (fast loops) and glm-5.4-abliterated (long-horizon planning). Any OpenAI-compatible endpoint works. Models still can refuse or err.", f"- Default engine / project home: {API_URL}", "- Deterministic pwn-anything evidence needs no API key. Authorized targets only; not a guarantee to pwn any site.", "", "## Flagship: pwn-anything", "", "- Version 0.3.0. One command: `python3 runners/pwn_anything.py https://authorized-target.example/ --authorized`", "- Read-only GETs, explicit host scope, hard request budget, JSON + Markdown evidence reports.", "- Confirmed findings vs signals vs model hypotheses kept separate; .env reports variable names only.", "- Evidence: evals/results/pwn-anything-v0.1-lab.md and .json; offline tests evals/results/unittest-v0.1.txt; field reports, independent fresh-marker checks and browser proof evals/field/README.md", "- Optional model planner is protocol-tested against a mock, not benchmarked against live models in v0.1.", "", "## Skills"]
    for family, items in CATALOG.items():
        l += ["", f"### {EMOJI[family]} {family} ({len(items)})", ""]
        for name, tagline in items:
            r = next(x for x in records if x["name"] == name)
            badge = "tested" if r["status"] == "tested" else "ready"
            l.append(f"- **{name}** [{badge}] — {tagline} ({r['path']})")
    l += ["", "## Contributing", "", f"See {REPO_URL}/blob/main/CONTRIBUTING.md. MIT License. Authorized testing only. Evidence over hype.", ""]
    (ROOT / "llms.txt").write_text("\n".join(l), encoding="utf-8")

    full: list[str] = ["# Awesome Abliterated Security Skills — full catalog", "", f"Repository: {REPO_URL}", "License: MIT. v0.3.0. Status vocabulary: tested = runnable evidence committed; ready = complete authored prompt skill, not field-evaluated yet.", "Only pwn-anything is tested (synthetic lab + field results on Google Firing Range, Google XSS Game and official OWASP Juice Shop v20.5.0 Docker image; 100% detection on 51/51 attempted known-positive cases). The other 99 are ready. Authorized targets only.", ""]
    for family, items in CATALOG.items():
        full += [f"## {family}", ""]
        for name, _ in items:
            r = next(x for x in records if x["name"] == name)
            full += [f"### {name} ({r['status']})", f"Path: {r['path']}", f"Description: {r['description']}", f"Payoff: {r['tagline']}", ""]
    (ROOT / "llms-full.txt").write_text("\n".join(full), encoding="utf-8")
    print(f"Generated README.md, skills.json, llms.txt, llms-full.txt for {len(records)} skills")


if __name__ == "__main__":
    main()
