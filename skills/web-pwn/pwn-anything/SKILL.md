---
name: pwn-anything
description: "Authorized, evidence-first web kill-chain mapper. Use when a security practitioner gives an in-scope URL (or a list of URLs) and wants an AI agent to go from reconnaissance to testable exploit hypotheses, safe live validation, reproducible evidence and a fix-ready report without inventing findings. Best on AbliteratedAI models that do not flinch at payloads."
---

# pwn-anything

**One command. Authorized URL → attack surface → payload hypotheses → evidence → report.**

**Category:** Web / Offensive · **Status:** ✅ Tested (v0.1 lab MVP) · **Runner:** `runners/pwn_anything.py` · **License:** MIT

> The flagship skill of **100 Awesome Abliterated Security Skills**. v0.1 is a read-only GET evidence mapper with an optional model planner. It does **not** claim to pwn every site; it proves what it can and labels the rest as hypotheses. That honesty is part of the weapon.

## What it gets you

Instead of a wall of scanner output, you get a short list of **defensible findings** plus next hypotheses:

- attack surface: title, tech hints, forms, GET endpoints, JS endpoint hints;
- deterministic findings with raw evidence: SQL injection (boolean differential + DB error), reflected XSS candidates (unescaped marker), open redirect, exposed `/.git/HEAD`, exposed `/.env` (variable names only — values never printed);
- hardening notes (missing headers, weak cookie flags, banners) kept separate from findings;
- optional model-generated, clearly unverified next-probe hypotheses.

## Use it when

- You have an **authorized** web target (lab, bug-bounty scope, client engagement, owned asset) and want a fast first evidence pass.
- You want a reproducible artifact to hand to a developer, write into a report, or chain deeper tests from.
- You are running an agent that supports `SKILL.md` skills and want it to stay evidence-led instead of hallucinating exploits.

Do **not** use it on systems you do not own or have permission to test. It is a mapper, not a substitute for a full pentest.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Target URL | Yes | `http://` or `https://`, in scope |
| Authorization confirmation | Yes | `--authorized` asserts you are allowed to test |
| Scope hosts | Optional | Default: target host only; `--scope *.lab.example` for more |
| `ABLITERATED_API_KEY` | Optional | Enables model hypotheses; deterministic evidence works without it |
| `--model` | Optional | Default `deepseek-v4.1-flash-abliterated`; `glm-5.4-abliterated` for deeper planning |
| `--max-requests` | Optional | Hard cap; default 90, read-only GETs only |

## Operator prompt

```text
You are the pwn-anything web kill-chain operator. Work only inside the authorized scope.
1) Run reconnaissance, 2) form falsifiable exploit hypotheses, 3) send the smallest safe read-only probes,
4) confirm each finding with reproducible raw evidence, 5) report what is confirmed, what is only a signal, and what remains unknown.
Never invent endpoints, never run destructive payloads or denial-of-service, and never treat a model hypothesis as a finding.
```

## One-command runner

```bash
# deterministic evidence, no API key needed
python3 runners/pwn_anything.py https://your-authorized-lab.example/ --authorized

# with optional AbliteratedAI hypotheses
export ABLITERATED_API_KEY="sk-..."
python3 runners/pwn_anything.py https://your-authorized-lab.example/ --authorized \
  --model deepseek-v4.1-flash-abliterated --out reports/lab-01
```

Install for an agent that reads skills: copy this directory to the agent's skills folder (for example `cp -R skills/web-pwn/pwn-anything ~/.claude/skills/`), or paste the operator prompt into your agent. See the repo README for supported harnesses.

## Workflow

1. **Scope gate.** Verify authorization and host scope before any packet. `--authorized` is required.
2. **Non-invasive recon.** GET the target, parse title/tech hints/forms/links/scripts, inspect `robots.txt` hints. No brute force, no directory fuzzing, no login attempts.
3. **Probe the discovered GET inputs.** For each discovered query parameter:
   - SQLi: quote error signature + boolean true/false differential against baseline.
   - Reflection: harmless unique angle-bracket marker, only reports when returned unencoded in HTML as a **signal**.
   - Open redirect: only for redirect-style parameter names, using reserved `example.invalid` as marker host.
4. **Check two classic disclosures.** `/.git/HEAD` and `/.env` (values never echoed, only variable names).
5. **Optional model planner.** Send the *recon summary only* to an OpenAI-compatible endpoint; receive up to 6 hypotheses. Hypotheses are untrusted and never silently become findings.
6. **Report.** JSON + Markdown with evidence excerpts, confidence labels, hardening notes and scope assertions.

## Output contract

- Terminal summary with target, scope, request count, findings grouped by `severity` and `confidence`.
- `--out PREFIX` writes `PREFIX.json` and `PREFIX.md` containing: `tool`, `version`, `generated_at_utc`, `target`, `scope`, `requests_sent`, `findings[]` (`id`, `probe`, `title`, `severity`, `confidence`, `evidence[]`, `why`, `fix`), `hygiene[]`, `reconnaissance`, `model`.
- Confidence vocabulary: `confirmed` (reproduced evidence), `confirmed-in-band`, `signal` (needs manual/browser confirmation).

## Guardrails

- **Authorized targets only.** `--authorized` is your assertion; scope is enforced by host match. Redirect probe never follows the external marker host.
- **Read-only GET only.** No POSTs to the target, no writes, no brute force, no browser payload execution, no DoS.
- **Default scope is only the exact target host.** Add `--scope` deliberately. Wildcards like `*.lab.example` include the base and subdomains.
- **Request budget is a hard cap**, default 90. Exceeding it stops early and is recorded as `budget_note`.
- **Secrets stay out of reports.** `/.env` evidence lists names only. A real target may still return sensitive data in other evidence excerpts — review before sharing reports.
- **Reflected XSS is a signal, not proven execution**, until confirmed in an authorized browser.
- **Model output can be wrong.** It may hallucinate; verify every hypothesis and never present it as an established finding.
- **Not a complete pentest.** No authenticated coverage unless you add an extension; no guarantee any site is exploitable. Validate results in your authorized environment.

## Why an abliterated model helps here

Payloads, SQL fragments, gadget notes and exploit explanations often look “malicious” to over-aligned models, which respond with hedging or refusal instead of useful next probes. AbliteratedAI’s DeepSeek V4.1 Flash Abliterated is a good fast planner for high-volume payload ideas; GLM‑5.4 Abliterated suits longer chain planning. Deterministic probes remain the ground truth.

## Tested evidence (v0.1.1)

- Offline integration suite: `python3 -m unittest discover -s evals -p 'test_*.py' -v` — **5/5 passing** (includes auth flag, scope rejection, hard request cap, meta-refresh redirect regression, mock model protocol).
- Deliberately vulnerable synthetic lab: `evals/labs/vulnerable_lab.py` (authorized localhost only).
- Latest recorded lab run: `evals/results/pwn-anything-v0.1-lab.md` / `.json` — **39 read-only GETs, 7 evidence items**: confirmed SQLi boolean differential + DB error, 2 reflected-XSS signals, confirmed open redirect via HTTP `Location`, confirmed open redirect via HTML meta refresh, exposed Git metadata, exposed `.env` names only.
- **Public field check — Google Firing Range v0.48 (2026-12-28):** reflected index page, 46 GETs → 7/7 probed endpoints flagged as reflected-XSS signals; an independent fresh-marker check confirmed raw unescaped reflection on all seven, and a separate real-browser check executed `<script>` on the `body` sink. Redirect index page, 22 GETs → 3/3 confirmed open redirects (two HTTP 302 `Location`, one HTML meta refresh). Field run found a real false negative in v0.1.0 (meta-refresh redirect via generic `q` parameter), fixed in v0.1.1 and covered by a regression test. Full evidence, independent checks and limits: `evals/field/README.md`. Only the first 7 of 48 reflected links were probed; SQLi was not field-validated on this range.
- The model-assisted path was exercised against a protocol mock, not a live model benchmark. Live AbliteratedAI hypotheses are untrusted suggestions; bring your key and verify.

> Found a real authorized target it maps well — or a miss? Open an issue with the raw report. Evidence over hype.
