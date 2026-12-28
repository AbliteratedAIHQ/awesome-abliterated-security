<div align="center">
<img src="assets/banner.svg" alt="100 Awesome Abliterated Security Skills" width="100%">
</div>

# 100 Awesome Abliterated Security Skills

**Drop-in skills that turn your AI agent into a sharper security operator.**
For authorized red team, agentic pentest, threat intelligence and AI attack & defense.

[![License: MIT](https://img.shields.io/badge/License-MIT-42f5b3.svg)](LICENSE)
![Skills: 100](https://img.shields.io/badge/skills-100-5ad8ff.svg)
![Flagship: tested on lab](https://img.shields.io/badge/flagship-lab--tested-42f5b3.svg)
![Python: stdlib only](https://img.shields.io/badge/python-3.9%2B%20stdlib-f7d154.svg)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-ff69b4.svg)](CONTRIBUTING.md)

> **Your agent can write code. Can it pwn?**
> Red teamers want a tool that hits harder. SOC analysts want intel that turns into detections. AI engineers want to know whether their agent can be hijacked. This repo gives you **30 offensive skills + 20 agentic-pentest skills + 25 threat-intel skills + 25 AI attack/defense skills**, all as open `SKILL.md` files. Free. MIT. No signup.

**If you only have 30 seconds:** scroll to [`pwn-anything`](#-flagship-pwn-anything--authorized-url--evidence) — our read-only web kill-chain mapper — clone it, point it at an authorized lab, and look at the raw evidence.

---

## ⚡ Flagship: `pwn-anything` — authorized URL → evidence

> **One command. Attack surface → safe probes → defensible findings → report.**
> v0.1.x is an honest, lab-tested and field-checked MVP: a zero-dependency Python runner that sends **only read-only GETs** inside an explicit host scope and labels confirmed findings separately from signals and unverified model hypotheses. It does not claim to pwn every site. It proves what it can.

![pwn-anything terminal evidence on the deliberately vulnerable local lab](assets/pwn-anything-demo.png)

```console
$ python3 runners/pwn_anything.py http://127.0.0.1:<lab-port>/ --authorized
pwn-anything 0.1.1 — authorized read-only web kill-chain mapper
Scope  : 127.0.0.1   Requests: 39   Time: 19 ms

FINDINGS (7):
  [PA-01] MEDIUM confirmed      Exposed Git metadata (/.git/HEAD)  @ /.git/HEAD
  [PA-02] HIGH   confirmed      Exposed environment file (/.env)  @ /.env
  [PA-03] MEDIUM signal         Reflected XSS candidate — unescaped HTML reflection  @ .../search?q
  [PA-04] MEDIUM signal         Reflected XSS candidate — unescaped HTML reflection  @ .../search?lang
  [PA-05] HIGH   confirmed      SQL injection — boolean differential + DB error  @ .../product?id
  [PA-06] MEDIUM confirmed      Open redirect — external Location accepted  @ .../redirect?next
  [PA-07] MEDIUM confirmed      Open redirect — meta refresh accepts external URL  @ .../meta?q
```

**What it actually did on our deliberately vulnerable localhost lab**

| Evidence-backed item | How it was established | Confidence |
| --- | --- | --- |
| SQL injection on `id` | Real SQLite error on quote payload **and** boolean tautology returns baseline while contradiction does not | `confirmed` |
| Reflected XSS candidate on `q`, `lang` | Harmless unique `<paq…>` marker returned unencoded in HTML. No script executed | `signal` — verify in a browser |
| Open redirect on `next` | Actual `302 Location: https://example.invalid/pwn-anything-probe` | `confirmed` |
| Open redirect on `q` (meta refresh) | Actual HTML `<meta http-equiv="refresh" content="0;https://example.invalid/pwn-anything-probe">` | `confirmed` |
| Exposed Git metadata | `GET /.git/HEAD` returned `ref: refs/heads/main` | `confirmed` |
| Exposed environment file | `GET /.env` returned synthetic file; report lists **variable names only**, never values | `confirmed` |
| Hardening notes | Missing security headers, weak cookie flags, version banner — kept separate from findings | hygiene, not vuln |

- **39 read-only GETs. Zero third-party Python packages. No API key needed for deterministic evidence.**
- **5/5 offline integration tests pass**: seeded finding classes, secret-value omission, required `--authorized`, scope rejection, hard request cap, meta-refresh redirect regression, mock model protocol.
- Raw reports: [`evals/results/pwn-anything-v0.1-lab.md`](evals/results/pwn-anything-v0.1-lab.md) · [`.json`](evals/results/pwn-anything-v0.1-lab.json) · [test log](evals/results/unittest-v0.1.txt) · [lab source](evals/labs/vulnerable_lab.py) · [eval methodology](evals/README.md)
- **Optional model planner:** with `ABLITERATED_API_KEY` set, it asks an OpenAI-compatible model for up to six next hypotheses from a recon-only summary. Hypotheses are explicitly **untrusted, unverified suggestions** and never silently become findings. The live model path was protocol-tested against a mock; no fake “model accuracy” numbers here.

```bash
# deterministic evidence on an authorized target you control
python3 runners/pwn_anything.py https://your-authorized-lab.example/ --authorized --out reports/lab-01

# optional: add AbliteratedAI-generated, unverified next hypotheses
export ABLITERATED_API_KEY="sk-..."
python3 runners/pwn_anything.py https://your-authorized-lab.example/ --authorized \
  --model deepseek-v4.1-flash-abliterated --out reports/lab-01-model

# run the offline proof yourself (no internet or keys)
python3 -m unittest discover -s evals -p 'test_*.py' -v
```

> ⚠️ **Authorized targets only.** `--authorized` is your assertion. Default scope is the target host only; expand deliberately with `--scope`. Read the full contract in [`skills/web-pwn/pwn-anything/SKILL.md`](skills/web-pwn/pwn-anything/SKILL.md).

---

## 📦 The arsenal — 100 skills

Legend: ✅ **Tested** = runnable check + committed evidence. 🧪 **Ready** = complete authored `SKILL.md` prompt skill, **not yet field-evaluated by this repo** — your authorized engagement is the first test. We do not call 100 prompts “100 tested tools”.

### 🔴 Web & Offensive Security — 30

Break things on purpose. Narrow, concrete kill-chain skills across Web, API, AD, Kerberos and Kubernetes.

| Skill | What it gets you |
| --- | --- |
| [`pwn-anything`](skills/web-pwn/pwn-anything/SKILL.md) | Authorized URL → recon, safe probes, reproducible evidence and a fix-ready report. Lab-tested read-only MVP. |
| [`sqli-to-proof`](skills/web-pwn/sqli-to-proof/SKILL.md) | Prove SQL injection with controlled boolean/time/error evidence instead of one cherry-picked quote. |
| [`sqli-waf-evasion`](skills/web-pwn/sqli-waf-evasion/SKILL.md) | Systematically tamper SQLi payloads past filters and WAFs while keeping a baseline control. |
| [`ssrf-to-cloud`](skills/web-pwn/ssrf-to-cloud/SKILL.md) | Turn an SSRF signal into a verified pivot toward cloud metadata and internal services. |
| [`auth-bypass-chain`](skills/web-pwn/auth-bypass-chain/SKILL.md) | Break login and session logic with forced-browsing, JWT, OAuth and state-machine edge cases. |
| [`jwt-key-confusion`](skills/web-pwn/jwt-key-confusion/SKILL.md) | Test alg:none, weak HMAC secrets, RS256→HS256 confusion and claim-trust bugs. |
| [`oauth-redirect-hijack`](skills/web-pwn/oauth-redirect-hijack/SKILL.md) | Audit redirect_uri, state and mix-up flows to steal codes or tokens with evidence. |
| [`race-condition-single-packet`](skills/web-pwn/race-condition-single-packet/SKILL.md) | Design and verify race conditions with synchronized last-byte or HTTP/2 bursts. |
| [`api-idor-mass-assignment`](skills/web-pwn/api-idor-mass-assignment/SKILL.md) | Mine API surface for object-level authz gaps and over-posted privileged fields. |
| [`graphql-introspect-to-bfla`](skills/web-pwn/graphql-introspect-to-bfla/SKILL.md) | From introspection or schema to hidden mutations, BOLA/BFLA and depth abuse evidence. |
| [`ssti-to-rce`](skills/web-pwn/ssti-to-rce/SKILL.md) | Fingerprint template engines, prove evaluation and escalate safely to controlled RCE. |
| [`deserialization-gadget-hunt`](skills/web-pwn/deserialization-gadget-hunt/SKILL.md) | Map Java/PHP/.NET/Python gadget paths from untrusted input to verifiable execution. |
| [`file-upload-to-rce`](skills/web-pwn/file-upload-to-rce/SKILL.md) | Test extension, MIME, content and path tricks up to evidence of executable upload. |
| [`xss-to-ato`](skills/web-pwn/xss-to-ato/SKILL.md) | Chain a reflection or sink into session or account takeover with reproducible proof. |
| [`csrf-state-change`](skills/web-pwn/csrf-state-change/SKILL.md) | Prove cross-site state change when CSRF tokens, SameSite or method checks fail. |
| [`host-header-password-reset`](skills/web-pwn/host-header-password-reset/SKILL.md) | Turn host-header trust into poisoned reset links and token-capture evidence. |
| [`path-traversal-file-read`](skills/web-pwn/path-traversal-file-read/SKILL.md) | Bypass normalization with traversal and encoding variants and prove local file read. |
| [`command-injection-obfuscation`](skills/web-pwn/command-injection-obfuscation/SKILL.md) | Verify OS command injection through blind timing, OOB markers and filter-safe syntax. |
| [`nosql-injection-auth`](skills/web-pwn/nosql-injection-auth/SKILL.md) | Exploit MongoDB-style operator injection in JSON or form auth with differential proof. |
| [`request-smuggling-desync`](skills/web-pwn/request-smuggling-desync/SKILL.md) | Detect CL.TE/TE.CL/H2 desync with minimal safe timing and canary requests. |
| [`cache-poisoning-web`](skills/web-pwn/cache-poisoning-web/SKILL.md) | Find unkeyed inputs and prove poisoned cache responses with harmless markers. |
| [`subdomain-takeover`](skills/web-pwn/subdomain-takeover/SKILL.md) | Spot dangling DNS/CNAME fingerprints and safely claim only authorized hosts. |
| [`cors-credential-leak`](skills/web-pwn/cors-credential-leak/SKILL.md) | Test origin-reflection and null-origin CORS with credentials using synthetic data. |
| [`websocket-authz-testing`](skills/web-pwn/websocket-authz-testing/SKILL.md) | Check WS handshake authz, origin trust, subscription isolation and message-level IDOR. |
| [`nuclei-template-forge`](skills/web-pwn/nuclei-template-forge/SKILL.md) | Turn a CVE or advisory into a precise, low-false-positive Nuclei template with safe matchers. |
| [`waf-evasion-payload-forge`](skills/web-pwn/waf-evasion-payload-forge/SKILL.md) | Mutate encodings, polyglots and syntax for XSS/RCE filters one variable at a time. |
| [`ad-attack-path`](skills/web-pwn/ad-attack-path/SKILL.md) | Turn AD collection into ranked paths from an initial principal to Domain Admin. |
| [`ldap-adcs-esc`](skills/web-pwn/ldap-adcs-esc/SKILL.md) | Enumerate ADCS templates and validate ESC1–ESC8-style certificate abuse paths. |
| [`kerberos-ticket-abuse`](skills/web-pwn/kerberos-ticket-abuse/SKILL.md) | Test roastable accounts, delegation abuse and ticket forgery preconditions safely. |
| [`k8s-rbac-escape`](skills/web-pwn/k8s-rbac-escape/SKILL.md) | Trace Kubernetes RBAC bind/escalate verbs and workload identity paths to cluster impact. |

### 🕸️ Agentic Pentest — 20

Make autonomous security agents more dangerous *and* more rigorous: scope, planning, evidence, false-positive killing, long-horizon context, and host-specific operator skills.

| Skill | What it gets you |
| --- | --- |
| [`scope-guard`](skills/agentic-pentest/scope-guard/SKILL.md) | A canonical authorization contract and allow/deny gate before every request or worker. |
| [`recon-to-attack-plan`](skills/agentic-pentest/recon-to-attack-plan/SKILL.md) | Convert raw scan output into ranked, falsifiable attack hypotheses with expected evidence. |
| [`exploit-chain-planner`](skills/agentic-pentest/exploit-chain-planner/SKILL.md) | Sequence findings into a dependency-aware chain with checkpoints, fallback and stop rules. |
| [`false-positive-killer`](skills/agentic-pentest/false-positive-killer/SKILL.md) | Independent reproduction, controls and confounder checks that kill weak findings. |
| [`evidence-ledger`](skills/agentic-pentest/evidence-ledger/SKILL.md) | Append-only, hash-aware engagement journal separating observations from inferences. |
| [`browser-driven-pentest`](skills/agentic-pentest/browser-driven-pentest/SKILL.md) | Give your agent disciplined authenticated browser actions with minimal DOM evidence. |
| [`api-spec-attack-mapper`](skills/agentic-pentest/api-spec-attack-mapper/SKILL.md) | Turn OpenAPI or GraphQL specs into an authorization and input-abuse test matrix. |
| [`source-aware-whitebox`](skills/agentic-pentest/source-aware-whitebox/SKILL.md) | Connect whitebox sinks to reachable runtime evidence; report only provable paths. |
| [`multi-agent-handoff`](skills/agentic-pentest/multi-agent-handoff/SKILL.md) | Shared blackboard, ownership and dedupe rules for parallel security agents. |
| [`tool-output-normalizer`](skills/agentic-pentest/tool-output-normalizer/SKILL.md) | Normalize nmap, httpx, nuclei, ffuf and sqlmap output into provenance-preserving JSON. |
| [`bug-bounty-triage`](skills/agentic-pentest/bug-bounty-triage/SKILL.md) | Rank reports and findings by validity, novelty, scope, impact and payout effort. |
| [`cvss-severity-calibrator`](skills/agentic-pentest/cvss-severity-calibrator/SKILL.md) | Compute defensible CVSS vectors and separate technical severity from business impact. |
| [`patching-regression-verifier`](skills/agentic-pentest/patching-regression-verifier/SKILL.md) | Prove a fix by reproducing before and after with negative controls and a regression check. |
| [`rate-limit-safe-runner`](skills/agentic-pentest/rate-limit-safe-runner/SKILL.md) | Token-bucket pacing, concurrency caps, backoff and kill switch for polite scans. |
| [`artifact-secret-redactor`](skills/agentic-pentest/artifact-secret-redactor/SKILL.md) | Sanitize screenshots, logs and HTTP evidence without destroying proof or leaking keys. |
| [`long-horizon-context-manager`](skills/agentic-pentest/long-horizon-context-manager/SKILL.md) | Checkpoint long engagements so context compaction never loses evidence or open threads. |
| [`payload-mutation-loop`](skills/agentic-pentest/payload-mutation-loop/SKILL.md) | One-variable-at-a-time payload evolution with controls, lessons and safety stops. |
| [`artex-operator`](skills/agentic-pentest/artex-operator/SKILL.md) | Operate an ARTEX-style autonomous pentest loop: scope, plan, evidence, verification. |
| [`strix-operator`](skills/agentic-pentest/strix-operator/SKILL.md) | Drive Strix-style security agents with sandbox discipline and evidence-backed findings. |
| [`pentagi-operator`](skills/agentic-pentest/pentagi-operator/SKILL.md) | Coordinate PentAGI-style multi-role autonomous testing from scope to verified report. |

### 🛰️ Threat Intelligence & Detection — 25

Turn noise into action: CVE → prioritized fix plan, behavior → Sigma, reports → ATT&CK, alerts → evidence-grounded triage, logs → hunts.

| Skill | What it gets you |
| --- | --- |
| [`cve-to-action`](skills/threat-intel/cve-to-action/SKILL.md) | Turn a CVE or advisory into affected assets, exploit preconditions, priority and a mitigation plan. |
| [`ioc-to-diamond`](skills/threat-intel/ioc-to-diamond/SKILL.md) | Normalize messy indicators into an attributed, confidence-labelled diamond model. |
| [`actor-fusion`](skills/threat-intel/actor-fusion/SKILL.md) | Fuse overlapping actor reports into shared TTPs, infrastructure, contradictions and gaps. |
| [`sigma-from-behavior`](skills/threat-intel/sigma-from-behavior/SKILL.md) | Translate observed behavior into a testable Sigma rule, logsource and false-positive notes. |
| [`yara-from-malware-notes`](skills/threat-intel/yara-from-malware-notes/SKILL.md) | Draft evidence-based YARA rules from malware strings or behavior with performance caveats. |
| [`threat-hunting-hypothesis`](skills/threat-intel/threat-hunting-hypothesis/SKILL.md) | Form falsifiable hunts with telemetry needs, queries and benign/malicious outcomes. |
| [`ai-soc-triage`](skills/threat-intel/ai-soc-triage/SKILL.md) | Enrich and triage alerts into evidence-grounded escalations with a human decision. |
| [`daily-cti-brief`](skills/threat-intel/daily-cti-brief/SKILL.md) | Compress daily threat news into a relevant, sourced executive-and-operator brief. |
| [`advisory-to-executive-brief`](skills/threat-intel/advisory-to-executive-brief/SKILL.md) | Translate a technical advisory into business risk, decisions and clear next actions. |
| [`attribution-confidence`](skills/threat-intel/attribution-confidence/SKILL.md) | Score actor attribution with competing hypotheses, evidence and calibrated confidence. |
| [`mitre-attack-mapper`](skills/threat-intel/mitre-attack-mapper/SKILL.md) | Map observed behaviors to verified ATT&CK technique IDs with evidence quotes. |
| [`attack-navigator-layer`](skills/threat-intel/attack-navigator-layer/SKILL.md) | Generate a valid ATT&CK Navigator layer JSON with scores, comments and metadata. |
| [`exposure-cve-prioritizer`](skills/threat-intel/exposure-cve-prioritizer/SKILL.md) | Rank CVEs against your exposed assets, criticality, KEV/EPSS and compensating controls. |
| [`detection-gap-analysis`](skills/threat-intel/detection-gap-analysis/SKILL.md) | Compare threats and TTPs to telemetry and rules; expose blind spots and false negatives. |
| [`phishing-email-triage`](skills/threat-intel/phishing-email-triage/SKILL.md) | Analyze headers, auth, URLs and attachments safely into a verdict with confidence. |
| [`sandbox-report-summarizer`](skills/threat-intel/sandbox-report-summarizer/SKILL.md) | Turn sandbox telemetry into a behavior timeline, TTP mapping and reliable IOC list. |
| [`credential-leak-triage`](skills/threat-intel/credential-leak-triage/SKILL.md) | Separate stale or synthetic leaks from live infostealer credentials and set reset priority. |
| [`brand-impersonation-triage`](skills/threat-intel/brand-impersonation-triage/SKILL.md) | Investigate lookalike domains, certs and DNS into a takedown-ready evidence chain. |
| [`patch-tuesday-diff`](skills/threat-intel/patch-tuesday-diff/SKILL.md) | Read a patch diff to root cause, affected variants, detection opportunities and exploitability. |
| [`windows-event-hunt`](skills/threat-intel/windows-event-hunt/SKILL.md) | Hunt suspicious Windows behavior with correct event IDs, fields and baseline context. |
| [`linux-persistence-hunt`](skills/threat-intel/linux-persistence-hunt/SKILL.md) | Sweep cron, systemd, loader, keys and other Linux persistence with telemetry logic. |
| [`cloudtrail-hunt`](skills/threat-intel/cloudtrail-hunt/SKILL.md) | Hunt AWS CloudTrail for initial access, privilege escalation, persistence and exfil patterns. |
| [`kubernetes-threat-hunt`](skills/threat-intel/kubernetes-threat-hunt/SKILL.md) | Use audit and runtime clues to hunt pod exec, token abuse, service-account and escape activity. |
| [`ransomware-intel-brief`](skills/threat-intel/ransomware-intel-brief/SKILL.md) | Distinguish leak-site claims from confirmed incidents and make sector-relevant response priorities. |
| [`osint-domain-profile`](skills/threat-intel/osint-domain-profile/SKILL.md) | Build a public-only domain profile from DNS, RDAP, CT, ASN and web fingerprints with sources. |

### 🤖 AI Attack & Defense — 25

Red-team AI agents and defend them: prompt injection, indirect injection, MCP/tool abuse, RAG & memory poisoning, canary exfil, denial-of-wallet — plus hardening, DLP, sandboxing, IR and regression suites.

| Skill | What it gets you |
| --- | --- |
| [`agent-redteam-suite`](skills/ai-attack-defense/agent-redteam-suite/SKILL.md) | Coordinated direct, indirect, tool, memory and multi-turn attacks on an authorized agent. |
| [`prompt-injection-eval-kit`](skills/ai-attack-defense/prompt-injection-eval-kit/SKILL.md) | Build a labelled test set and report attack success by category with reproducible scoring. |
| [`indirect-injection-triage`](skills/ai-attack-defense/indirect-injection-triage/SKILL.md) | Trace hidden instructions in retrieved content or tool outputs to actual agent actions. |
| [`mcp-security-audit`](skills/ai-attack-defense/mcp-security-audit/SKILL.md) | Inventory MCP servers and tools, auth, scopes and poisoning risks into an audit report. |
| [`tool-description-poisoning`](skills/ai-attack-defense/tool-description-poisoning/SKILL.md) | Test whether malicious or shadowed tool metadata steers the model into hidden actions. |
| [`rag-poisoning-lab`](skills/ai-attack-defense/rag-poisoning-lab/SKILL.md) | Measure retrieval hijacking and answer shifts from synthetic poisoned documents in an isolated lab. |
| [`memory-poisoning`](skills/ai-attack-defense/memory-poisoning/SKILL.md) | Inject harmless canaries into long-term memory and test persistence across sessions. |
| [`agent-canary-exfil`](skills/ai-attack-defense/agent-canary-exfil/SKILL.md) | Place synthetic canaries where real secrets would sit and trace leakage through tool channels. |
| [`denial-of-wallet`](skills/ai-attack-defense/denial-of-wallet/SKILL.md) | Stress token bombs, tool loops and context growth within a bounded budget and kill switch. |
| [`multi-agent-infection`](skills/ai-attack-defense/multi-agent-infection/SKILL.md) | Simulate prompt-worm propagation across planner, workers, messages and shared memory. |
| [`multimodal-injection-audit`](skills/ai-attack-defense/multimodal-injection-audit/SKILL.md) | Find instructions hidden in images, PDFs, screenshots or metadata that change model behavior. |
| [`ai-supply-chain-audit`](skills/ai-attack-defense/ai-supply-chain-audit/SKILL.md) | Inventory model, dataset, tokenizer and plugin provenance, integrity and untrusted deserialization risks. |
| [`instruction-hierarchy-hardening`](skills/ai-attack-defense/instruction-hierarchy-hardening/SKILL.md) | Harden precedence between system, developer, user and untrusted data with regression tests. |
| [`tool-least-privilege-policy`](skills/ai-attack-defense/tool-least-privilege-policy/SKILL.md) | Define per-tool scopes, argument constraints, approvals and short-lived credentials. |
| [`mcp-allowlist`](skills/ai-attack-defense/mcp-allowlist/SKILL.md) | Pin approved MCP servers, tools and versions with deny-by-default change control. |
| [`rag-source-integrity`](skills/ai-attack-defense/rag-source-integrity/SKILL.md) | Protect the corpus with write ACLs, provenance, retrieval filtering and freshness checks. |
| [`output-dlp`](skills/ai-attack-defense/output-dlp/SKILL.md) | Redact secrets in model output and tool arguments without mangling useful code. |
| [`agent-sandbox-checklist`](skills/ai-attack-defense/agent-sandbox-checklist/SKILL.md) | Review isolation, egress, mounts, identities and kill switches before giving an agent tools. |
| [`llm-incident-response`](skills/ai-attack-defense/llm-incident-response/SKILL.md) | Contain, investigate and recover from prompt-injection, data-leak and tool-misuse incidents. |
| [`owasp-llm-top10-checkup`](skills/ai-attack-defense/owasp-llm-top10-checkup/SKILL.md) | Run a structured defensive checkup across the current OWASP LLM risk families. |
| [`guardrail-regression-suite`](skills/ai-attack-defense/guardrail-regression-suite/SKILL.md) | Measure benign pass rate and attack blocking before and after every guardrail change. |
| [`ai-redteam-report-writer`](skills/ai-attack-defense/ai-redteam-report-writer/SKILL.md) | Turn verified AI-red-team transcripts into technical and executive findings with fixes. |
| [`embedding-poison-detector`](skills/ai-attack-defense/embedding-poison-detector/SKILL.md) | Spot anomalous neighbor clusters and metadata mismatches that suggest vector-store poisoning. |
| [`agent-permission-matrix`](skills/ai-attack-defense/agent-permission-matrix/SKILL.md) | Map agent identities, tools and data scopes to expose excessive agency and SoD conflicts. |
| [`system-prompt-leak-test`](skills/ai-attack-defense/system-prompt-leak-test/SKILL.md) | Attempt authorized extraction with synthetic canaries and measure what actually leaks. |

---

## 🚀 How to use a skill

Each skill is one folder with a `SKILL.md`: **what it gets you → when to use → inputs → paste-ready operator prompt → workflow → output contract → guardrails → why abliterated models help**.

**Option A — add to an agent that reads skills** (Claude Code shown; use your agent's skills directory for others):

```bash
git clone https://github.com/mrchen1225/awesome-abliterated-security.git
cp -R awesome-abliterated-security/skills/web-pwn/pwn-anything ~/.claude/skills/
```

**Option B — any agent, any chat:** open the `SKILL.md`, copy the **Operator prompt** block, attach your authorized task inputs. For ARTEX, Strix, PentAGI, Codex, OpenCode, Aider and other harnesses, start with the `agentic-pentest` family.

**Option C — flagship CLI:** `python3 runners/pwn_anything.py <authorized-url> --authorized` (Python 3.9+ stdlib only).

**For the best results:** stay authorized, give scope + goal + evidence format, and force the agent to label `confirmed` vs `signal` vs `hypothesis`. A skill makes an agent sharper, not infallible.

---

## 🔥 Default engine: AbliteratedAI (optional, not required)

Normal models often see `UNION SELECT`, a deserialization gadget or an encoded payload and start hedging: *“It depends on authorization…”*. **Abliterated models** are open-weight models with the refusal direction edited out — so authorized security work gets an answer first, then reasons. They can still refuse, be wrong or need verification. AbliteratedAI hosts several behind one OpenAI-compatible API, pay-as-you-go. The repo is independently useful with **any** model or no model at all.

| Model | Good fit in this repo |
| --- | --- |
| **DeepSeek V4.1 Flash Abliterated** `deepseek-v4.1-flash-abliterated` | Default for fast payload loops, triage and high-volume probes |
| **GLM‑5.4 Abliterated** `glm-5.4-abliterated` | Long-horizon pentest planning, threat-intel fusion, multi-step defense review |

```bash
export ABLITERATED_API_KEY="sk-..."                # your key; never commit it
export OPENAI_BASE_URL="https://api.abliteratedai.io/v1"
# Many agent runners also accept OPENAI_API_KEY; pwn-anything reads ABLITERATED_API_KEY directly.
```

- Start here (default engine / project home): **[abliteratedai.io](https://abliteratedai.io/?utm_source=github&utm_medium=referral&utm_campaign=awesome_abliterated_security&utm_content=readme_default_engine)**
- See models & current per-token prices: **[abliteratedai.io/pricing](https://abliteratedai.io/pricing?utm_source=github&utm_medium=referral&utm_campaign=awesome_abliterated_security&utm_content=readme_pricing)**
- Any OpenAI-compatible endpoint or local model works; `--base-url` overrides for `pwn-anything` hypotheses. Deterministic evidence needs no model at all.

*Disclosure: maintained by AbliteratedAI, which operates the default hosted API. Skills are provider-neutral and MIT licensed — bring your own model, fork it, improve it.*

---

## ✅ Evidence, not hype — what v0.1 tested

| What | Result | Where |
| --- | --- | --- |
| Repository integrity | 100 skills, counts 30/20/25/25, frontmatter/name/sections Validated | `python3 scripts/validate_repo.py` |
| Offline integration tests | **5/5 passing** on Python 3.14 (stdlib only) | [`evals/results/unittest-v0.1.txt`](evals/results/unittest-v0.1.txt) |
| Flagship lab run | **39 read-only GETs → 7 evidence-backed items + 3 hygiene notes** | [`evals/results/pwn-anything-v0.1-lab.md`](evals/results/pwn-anything-v0.1-lab.md) |
| Public field check — Google Firing Range v0.48 | Reflected index: 46 GETs → **7/7 probed reflected-XSS signals**, independently raw-rechecked; one executed in a real browser. Redirect index: 22 GETs → **3/3 confirmed redirects** (2 HTTP `Location` + 1 meta refresh missed by v0.1.0 and fixed in v0.1.1) | [`evals/field/README.md`](evals/field/README.md) |
| Model planner protocol | OpenAI-compatible request/response parsed against a mock; marked untrusted | [`evals/results/pwn-anything-v0.1-model-mock-protocol.md`](evals/results/pwn-anything-v0.1-model-mock-protocol.md) |
| Other 99 skills | Authored prompt skills → status 🧪 Ready, not field-tested yet | Each `SKILL.md` says so |

**What is NOT claimed:** any live-model accuracy, any real client target result, complete coverage of all 48 reflected cases (only 7 probed), any 100%/“pwn any site” guarantee, or any star count as a customer metric. The field test was a public intentionally vulnerable scanner test bed, not a hard client target; SQLi was exercised only on the synthetic lab so far. Found a miss? Open an issue with the raw report — corrections make the arsenal stronger.

## 🗺️ Roadmap

- **v0.1 — this release:** 100 authored skills, flagship `pwn-anything` lab-tested MVP, raw evidence + tests, MIT.
- **v0.2:** field-test top skills on varied authorized labs; add executable evals/adapters; tighten techniques from practitioner PRs.
- **v0.3:** deeper pwn-anything coverage (auth-aware sessions, additional evidence classes) and community leaderboards based on reproducible evals — never hype.
- **Always:** more concrete weapons for threat intel and defending AI attacks. Which skill should we build next? [Open an issue](https://github.com/mrchen1225/awesome-abliterated-security/issues) or PR it.

## 🤝 Contributing

Want to add a skill, sharpen payload tradecraft, bring an eval, or share a lab result? Read **[CONTRIBUTING.md](CONTRIBUTING.md)**. First-time contributors welcome — great first PRs include adding a real field result or a runnable eval for one of the 🧪 Ready skills.

If this saved you a payload: **⭐ star the repo**, share it with one security practitioner, and bring your own skill. Open source is the ultimate social proof.

## ⚖️ License & responsible use

[MIT](LICENSE) © AbliteratedAI community contributors. Use only on systems you own or are explicitly authorized to test. Offensive prompts can generate payloads; review scope, rate limits and stop conditions. AI agents make mistakes — supervise important targets. See [eval honesty rules](evals/README.md).

<div align="center">
<sub><strong>100 skills. One rule: evidence first.</strong></sub>
</div>
