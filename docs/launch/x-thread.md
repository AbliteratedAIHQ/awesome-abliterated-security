# X launch pack — v0.1

**Repo:** https://github.com/AbliteratedAIHQ/awesome-abliterated-security
**Recommended visual:** `assets/banner.png` (1280×420; source `assets/banner.svg`) + `assets/pwn-anything-demo.png` (1280×760 terminal evidence card; source SVG included). A 30–60s screen recording/GIF of `pwn-anything` on the local authorized lab is even better for post 1 or 2 if available.
**Rule:** post the GitHub repo first, verify it is public, then publish this thread from the brand account / founder account. Attach media to posts 1 and 2 for the best reach. No fake metrics, no “guaranteed pwn any site”.

> **Status: published 2026-12-28 from @abliteratedaiHQ.** Six-post thread with `assets/banner.png` on the root and `assets/pwn-anything-demo.png` on reply 1. Verified URLs, timestamps and baseline metrics are in [`publish-log.md`](publish-log.md). The copy below stays as the reusable launch playbook for future releases. **Historical note:** the posted thread described the v0.1.0 lab run (29 GETs → 6 evidence items); the later v0.1.1 field-driven fix and Google Firing Range validation are recorded in [`evals/field/README.md`](../../evals/field/README.md).

## Thread copy (English)

### 1/6 — Hook + repo + banner

```text
We open-sourced 100 Awesome Abliterated Security Skills.

Drop-in SKILL.md files that turn your AI agent into a sharper security operator:

30 red team
20 agentic pentest
25 threat intel
25 AI attack & defense

MIT. Free. No signup.
https://github.com/AbliteratedAIHQ/awesome-abliterated-security
```

**Attach:** `assets/banner.png`.

### 2/6 — flagship demo

```text
Meet pwn-anything — the flagship.

Give it one authorized URL. It maps the attack surface, sends safe read-only probes, and returns evidence-backed findings.

Lab run: 29 GETs → 6 evidence items, incl. confirmed boolean SQLi + DB error and an open redirect.

Repo below ↓
```

**Attach:** `assets/pwn-anything-demo.png` (static terminal card) or a real terminal GIF. Show real output only.

### 3/6 — the arsenal

```text
What's inside:

pwn-anything — authorized URL → evidence
agent-redteam-suite — hijack AI agents
mcp-security-audit — tool & MCP abuse
cve-to-action — CVE → prioritized fix plan
sigma-from-behavior — behavior → Sigma sketch
ldap-adcs-esc — ADCS paths
kerberos-ticket-abuse — tickets, abused

…and 93 more.
```

### 4/6 — why abliterated

```text
Ordinary models see UNION SELECT or a payload and start hedging:

“It depends on authorization…”

Authorized security work needs a model that answers first.

Default engine: DeepSeek V4.1 Flash Abliterated / GLM‑5.4 Abliterated via AbliteratedAI.
Any OpenAI-compatible endpoint works too.
```

### 5/6 — honesty (trust builder)

```text
We refuse to fake evals.

pwn-anything is tested on our deliberately vulnerable localhost lab:
• 5/5 offline tests
• 29 read-only GETs
• raw JSON + Markdown reports committed

The other 99 are complete prompt skills marked 🧪 Ready — not field-tested yet.
Break them. Help us improve them.
```

### 6/6 — invitation + CTA

```text
Bring your own agent: Claude Code, Codex, ARTEX, Strix, PentAGI, Aider, OpenCode… if it reads SKILL.md, it can carry the arsenal.

Star it. Break it. PR your own skill.

https://github.com/AbliteratedAIHQ/awesome-abliterated-security

Built by @abliteratedaiHQ · authorized targets only
```

## Quote-post option (after thread gets initial traction)

```text
Security practitioners don't want another AI “activity”.

They want sharper weapons.

100 skills. Open source. Evidence first.
https://github.com/AbliteratedAIHQ/awesome-abliterated-security
```

## Media checklist

- [x] `assets/banner.png` (1280×420) and `assets/pwn-anything-demo.png` (1280×760) present and OCR-verified.
- [ ] Terminal capture/GIF: `python3 runners/pwn_anything.py http://127.0.0.1:<port>/ --authorized` against the lab. Blur/pause long output; show title, FINDINGS, request count.
- [ ] Optional 2nd image: four-family taxonomy from README.
- [ ] Public repo loads in logged-out/incognito browser; README images render; license visible.
- [ ] Pin the thread to brand profile for launch week.
- [ ] Track link with X's own analytics. Repo links to AbliteratedAI carry `utm_source=github&utm_medium=referral&utm_campaign=awesome_abliterated_security&utm_content=readme`*.

\* GitHub may preserve or strip query parameters depending on link handling; also read GitHub referrers in AbliteratedAI analytics. Never infer attribution from views alone.

## Reply playbook

- **“Does it really pwn any site?”** → “The ambition is in the name; the evidence is in the report. v0.1 is a read-only GET mapper, lab-tested on our synthetic target. It labels signals separately from confirmed findings. Real authorized field results welcome.”
- **“Is this just 100 prompts?”** → “Each is a SKILL.md with inputs, operator prompt, workflow, output contract and guardrails. The flagship also ships a runnable stdlib-Python runner with tests and raw evidence.”
- **“Which model is required?”** → “Any OpenAI-compatible endpoint works. Deterministic evidence needs no model key. Default hypotheses use AbliteratedAI’s DeepSeek V4.1 Flash Abliterated because authorized payloads often trigger hedging/refusals in vanilla models. Models still can be wrong.”
- **“Can I contribute a skill?”** → link CONTRIBUTING.md; PRs for evals especially welcome.

## Honesty guardrails

- Do not say “100 tested skills” or “100% pwn any site”. Say **100 authored skills; flagship lab-tested**.
- Do not publish real client data, keys, or a real target’s secrets in screenshots.
- Do not invent model benchmark numbers. The mock protocol test is not a live model benchmark.
- Mention authorized targets only; this is offensive tooling.
