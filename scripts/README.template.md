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
