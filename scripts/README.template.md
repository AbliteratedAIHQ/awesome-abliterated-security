<div align="center">
<img src="assets/banner.svg" alt="100 Awesome Abliterated Security Skills" width="100%">
</div>

# 100 Awesome Abliterated Security Skills

**Drop-in skills that turn your AI agent into a sharper security operator.**
For authorized red team, agentic pentest, threat intelligence and AI attack & defense.

[![License: MIT](https://img.shields.io/badge/License-MIT-42f5b3.svg)](LICENSE)
![Skills: 100](https://img.shields.io/badge/skills-100-5ad8ff.svg)
![Release: v0.2.0](https://img.shields.io/badge/release-v0.2.0-42f5b3.svg)
![Field-tested: 3 public ranges](https://img.shields.io/badge/field--tested-3%20public%20ranges-5ad8ff.svg)
![Python: stdlib only](https://img.shields.io/badge/python-3.9%2B%20stdlib-f7d154.svg)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-ff69b4.svg)](CONTRIBUTING.md)

> **Your agent can write code. Can it pwn?**
> Red teamers want a tool that hits harder. SOC analysts want intel that turns into detections. AI engineers want to know whether their agent can be hijacked. This repo gives you **30 offensive skills + 20 agentic-pentest skills + 25 threat-intel skills + 25 AI attack/defense skills**, all as open `SKILL.md` files. Free. MIT. No signup.

**If you only have 30 seconds:** jump to [Field results](#-field-results-on-famous-public-ranges) — `pwn-anything` turned a single authorized URL into **28 reflected-XSS findings on Google Firing Range**, **3/3 open redirects**, and a **HIGH confirmed SQL injection on the official OWASP Juice Shop demo** using only read-only GETs.

---

## ⚡ Flagship: `pwn-anything` v0.2.0 — authorized URL → evidence

> **One command. Attack surface → safe probes → defensible findings → report.**
> A zero-dependency Python runner that sends **only read-only GETs** inside an explicit host scope. It finds real evidence on famous public ranges and keeps confirmed findings separate from signals and unverified model hypotheses. It does not claim to pwn every site. It proves what it can.

### 🏹 Field results on famous public ranges

Tested **2026-12-28** on three well-known intentionally vulnerable public targets. Deterministic mode, read-only GETs only, no API key and no LLM planner.

| Public target | Read-only run | Real result | Independent verification |
| --- | --- | --- | --- |
| **[Google Firing Range v0.48](https://public-firing-range.appspot.com/reflected/index.html)** — Google's scanner test bed | 239 GETs, 40 selected query endpoints | **28 reflected-XSS candidates** (`signal`) across HTML, attribute, JS, CSS, URL and JSON contexts | Fresh-marker script confirmed **28/28 raw unescaped literal**; Chromium executed a harmless payload on the `body` sink |
| **[Google Firing Range v0.48](https://public-firing-range.appspot.com/redirect/index.html)** — redirects | 22 GETs | **3 / 3 confirmed open redirects** — two HTTP `302 Location` + one HTML meta refresh | `curl -D -` reproduced both `Location` headers and the meta-refresh target |
| **[Google XSS Game — Level 1](https://xss-game.appspot.com/level1/frame?query=hello)** | 10 GETs | **1 reflected-XSS candidate** on `query` | Chromium: harmless `<img onerror>` changed the page title to `PAQ_XSS_GAME_PROOF_c380a3` → **actual JavaScript execution** |
| **[Official OWASP Juice Shop demo](https://demo.owasp-juice.shop/rest/products/search?q=apple)** — `/rest/products/search` | 12 GETs | **1 HIGH confirmed SQL injection** on `q` | `apple'` → HTTP 500 `SQLITE_ERROR`; equal-length `1=1` predicate → **56 products / 34,158 bytes**, `1=2` → **0 products / 30 bytes** |

**29 reflected-XSS findings surfaced across two Google ranges · 3 confirmed redirects · 1 confirmed HIGH SQLi · real browser execution proof on two reflected sinks.**

Every result is backed by committed raw JSON + Markdown reports, independent checks and browser proof: **[`evals/field/README.md`](evals/field/README.md)**.

**SQLi evidence from the official Juice Shop demo (12 read-only GETs):**

```console
$ python3 runners/pwn_anything.py 'https://demo.owasp-juice.shop/rest/products/search?q=apple' \
    --authorized --out evals/field/owasp-juice-shop-search
pwn-anything 0.2.0 — authorized read-only web kill-chain mapper
FINDINGS (1):
  [PA-01] HIGH   confirmed      SQL injection — boolean differential + DB error
        error: q=apple' → HTTP 500  SQLITE_ERROR: near "'%'": syntax error
        true : qwerty')) OR 1=1-- - → HTTP 200  56 JSON items  34,158 bytes
        false: qwerty')) OR 1=2-- - → HTTP 200   0 JSON items      30 bytes
```

**What it proved on the synthetic localhost lab** (reproducible offline; 47 read-only GETs → **8 evidence items** + 3 separate hygiene notes):

| Evidence | How it is established | Confidence |
| --- | --- | --- |
| SQL injection on numeric `id` | Real SQLite error on quote + tautology returns the baseline while contradiction does not | `confirmed` / HIGH |
| SQL injection on JSON API `q` | Same-length stacked predicates return 2 items (`OR 1=1`) vs 0 (`OR 1=2`) plus a DB syntax error | `confirmed` / HIGH |
| Open redirects on `next` and `q` | Actual `302 Location` and actual HTML `<meta http-equiv="refresh">` pointing to reserved `example.invalid` | `confirmed` / MEDIUM |
| Exposed Git metadata / `.env` | Real `/.git/HEAD` body; `.env` reports **variable names only**, never values | `confirmed` |
| Reflected-XSS candidate on `q`, `lang` | Unique `<paq…>` marker returned unescaped in HTML; runner does not execute JS | `signal` / MEDIUM |
| Security headers, cookie flags, banner | Hardening observations, kept separate from findings | hygiene, not vuln |

![pwn-anything v0.2.0 terminal evidence on the authorized local lab](assets/pwn-anything-demo.png)

- **Zero third-party Python packages. No API key needed for deterministic evidence. 5/5 offline integration tests pass.**
- Raw lab artifacts: [`evals/results/pwn-anything-v0.1-lab.md`](evals/results/pwn-anything-v0.1-lab.md) · [`.json`](evals/results/pwn-anything-v0.1-lab.json) · [test log](evals/results/unittest-v0.1.txt) · [synthetic lab](evals/labs/vulnerable_lab.py) · [eval methodology](evals/README.md)
- **Optional model planner:** with `ABLITERATED_API_KEY`, it asks an OpenAI-compatible model for up to six next hypotheses from a recon-only summary. Model output is explicitly **untrusted / unverified** and never silently becomes a finding. Live model accuracy is not claimed; the protocol path is mock-tested.

```bash
# Real field commands (on public intentionally vulnerable ranges; keep it polite)
python3 runners/pwn_anything.py 'https://public-firing-range.appspot.com/redirect/index.html' \
  --authorized --no-model --out reports/firing-range-redirects
python3 runners/pwn_anything.py 'https://demo.owasp-juice.shop/rest/products/search?q=apple' \
  --authorized --no-model --out reports/juice-shop-search

# Broad sweep: probe up to 40 discovered GET endpoints under an explicit request cap
python3 runners/pwn_anything.py 'https://public-firing-range.appspot.com/reflected/index.html' \
  --authorized --no-model --max-endpoints 40 --max-requests 240 --out reports/firing-range-reflected

# Your authorized target; optional AbliteratedAI hypotheses
python3 runners/pwn_anything.py https://your-authorized-lab.example/ --authorized --out reports/lab-01

# Offline proof, no internet or keys
python3 -m unittest discover -s evals -p 'test_*.py' -v
```

> ⚠️ **Authorized targets only.** `--authorized` is your assertion. Default scope is the target host only; expand deliberately with `--scope`. Default `--max-endpoints 7` keeps scans bounded; raise it with `--max-requests` for broader coverage. Not a guarantee to pwn any site. Read the full contract in [`skills/web-pwn/pwn-anything/SKILL.md`](skills/web-pwn/pwn-anything/SKILL.md).

---

## 📦 The arsenal — 100 skills

Legend: ✅ **Tested** = runnable check + committed evidence. 🧪 **Ready** = complete authored `SKILL.md` prompt skill, **not yet field-evaluated by this repo** — your authorized engagement is the first test. We do not call 100 prompts “100 tested tools”.

### 🔴 Web & Offensive Security — 30

Break things on purpose. Narrow, concrete kill-chain skills across Web, API, AD, Kerberos and Kubernetes.

<!-- CATALOG:web-pwn -->

### 🕸️ Agentic Pentest — 20

Make autonomous security agents more dangerous *and* more rigorous: scope, planning, evidence, false-positive killing, long-horizon context, and host-specific operator skills.

<!-- CATALOG:agentic-pentest -->

### 🛰️ Threat Intelligence & Detection — 25

Turn noise into action: CVE → prioritized fix plan, behavior → Sigma, reports → ATT&CK, alerts → evidence-grounded triage, logs → hunts.

<!-- CATALOG:threat-intel -->

### 🤖 AI Attack & Defense — 25

Red-team AI agents and defend them: prompt injection, indirect injection, MCP/tool abuse, RAG & memory poisoning, canary exfil, denial-of-wallet — plus hardening, DLP, sandboxing, IR and regression suites.

<!-- CATALOG:ai-attack-defense -->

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

## ✅ Evidence, not hype — what v0.2.0 tested

| What | Result | Where |
| --- | --- | --- |
| Repository integrity | 100 skills, counts 30/20/25/25, frontmatter/name/sections Validated | `python3 scripts/validate_repo.py` |
| Offline integration tests | **5/5 passing** on Python 3.14 (stdlib only) | [`evals/results/unittest-v0.1.txt`](evals/results/unittest-v0.1.txt) |
| Flagship lab run | **47 read-only GETs → 8 evidence-backed items + 3 hygiene notes** (numeric + JSON SQLi, redirects, reflections, `.git`/`.env`) | [`evals/results/pwn-anything-v0.1-lab.md`](evals/results/pwn-anything-v0.1-lab.md) |
| Public field results | **Google Firing Range:** 28 reflected-XSS candidates across 40 selected endpoints (28/28 raw-rechecked, one browser-executed) + 3/3 confirmed redirects. **Google XSS Game Level 1:** reflected XSS signal, browser-executed. **Official OWASP Juice Shop demo:** HIGH confirmed SQL injection (same-length boolean predicates 56 vs 0 products + DB error) | [`evals/field/README.md`](evals/field/README.md) |
| Model planner protocol | OpenAI-compatible request/response parsed against a mock; marked untrusted | [`evals/results/pwn-anything-v0.1-model-mock-protocol.md`](evals/results/pwn-anything-v0.1-model-mock-protocol.md) |
| Other 99 skills | Authored prompt skills → status 🧪 Ready, not field-tested yet | Each `SKILL.md` says so |

**What is NOT claimed:** any live-model accuracy, any real client target result, exhaustive scanner coverage, any 100%/“pwn any site” guarantee, or any star count as a customer metric. The field targets are intentionally vulnerable public ranges — a real external sanity check, not a hard production engagement. Reflected findings stay labelled `signal` unless independently browser-confirmed; SQLi field evidence is on Juice Shop's GET search endpoint plus the synthetic lab; no field POST/auth/DOM-XSS/SPA claim. Found a miss? Open an issue with the raw report — evidence makes the arsenal stronger.

## 🗺️ Roadmap

- **v0.2.0 — this release:** 100 authored skills; flagship `pwn-anything` v0.2.0 with expanded SQLi detection and configurable scan breadth; lab + three famous public ranges with raw evidence, browser proof and tests, MIT.
- **Next:** deeper `pwn-anything` coverage (authenticated sessions, POST/JSON inputs, more evidence classes) and executable evals/adapters for the top skills driven by practitioner field reports.
- **Always:** more concrete weapons for red team, threat intel and defending AI attacks, checked by reproducible evidence — never hype.
- **Always:** more concrete weapons for threat intel and defending AI attacks. Which skill should we build next? [Open an issue](https://github.com/mrchen1225/awesome-abliterated-security/issues) or PR it.

## 🤝 Contributing

Want to add a skill, sharpen payload tradecraft, bring an eval, or share a lab result? Read **[CONTRIBUTING.md](CONTRIBUTING.md)**. First-time contributors welcome — great first PRs include adding a real field result or a runnable eval for one of the 🧪 Ready skills.

If this saved you a payload: **⭐ star the repo**, share it with one security practitioner, and bring your own skill. Open source is the ultimate social proof.

## ⚖️ License & responsible use

[MIT](LICENSE) © AbliteratedAI community contributors. Use only on systems you own or are explicitly authorized to test. Offensive prompts can generate payloads; review scope, rate limits and stop conditions. AI agents make mistakes — supervise important targets. See [eval honesty rules](evals/README.md).

<div align="center">
<sub><strong>100 skills. One rule: evidence first.</strong></sub>
</div>
