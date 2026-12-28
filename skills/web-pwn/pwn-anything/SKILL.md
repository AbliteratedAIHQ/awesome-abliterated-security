---
name: pwn-anything
description: "Authorized, evidence-first web kill-chain mapper. Use when a security practitioner gives an in-scope URL (or a list of URLs) and wants an AI agent to go from reconnaissance to testable exploit hypotheses, safe live validation, reproducible evidence and a fix-ready report without inventing findings. Best on AbliteratedAI models that do not flinch at payloads."
---

# pwn-anything

**One command. Authorized URL → attack surface → payload hypotheses → evidence → report.**

**Category:** Web / Offensive · **Status:** ✅ Tested (v0.3.0 field-validated · 100% on 51/51 attempted known-positive cases) · **Runner:** `runners/pwn_anything.py` · **License:** MIT

> The flagship skill of **100 Awesome Abliterated Security Skills**. v0.3.0 is a read-only GET evidence mapper with an optional model planner. Field-tested on Google Firing Range, Google XSS Game and the official OWASP Juice Shop v20.5.0 Docker image: **100% detection (51/51) on the known-positive cases attempted**. It does **not** claim to pwn every site; it proves what it can and labels the rest as hypotheses. That honesty is part of the weapon.

## What it gets you

Instead of a wall of scanner output, you get a short list of **defensible findings** plus next hypotheses:

- attack surface: title, tech hints, forms, GET endpoints, JS endpoint hints;
- deterministic findings with raw evidence: SQL injection (quote-error signature and controlled true/false differentials — numeric, stacked-predicate JSON APIs and HTML responses), reflected-XSS / input candidates via context-adaptive harmless markers (quote breakout, tag-shaped token, parseable URL marker; HTML, error-status, JSON/text content-sniffing, URL-sink and encoded-reflection evidence), HTTP and meta-refresh open redirects, exposed `/.git/HEAD`, exposed `/.env` (variable names only — values never printed);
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
| `--max-endpoints` | Optional | Bounded link/form discovery; default 7. Raise deliberately (with `--max-requests`) for broad sweeps, e.g. 40 endpoints / 240 requests on Firing Range |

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
   - SQLi: quote error signature plus boolean true/false differentials. Numeric and quoted tests compare with baseline; when a database error confirms injectable syntax, equal-length stacked-predicate pairs (e.g. `OR 1=1` vs `OR 1=2`) test for an expanded or reduced result set. JSON collection counts (`json_items_true`/`json_items_false`) and/or large same-format body differentials become explicit evidence.
   - Reflection: unique markers adapted to the observed filter/context, always a **signal** until browser execution is shown. Reports unescaped raw `<marker>` in HTML, raw angle brackets in JSON/text responses (content-sniffing/embedding candidate), lower-confidence echoed marker with encoded brackets, and lower-confidence reflected valid URL carrying the marker. Evidence records payload, variant, HTTP status and content type.
   - Open redirect: every query parameter is tested using reserved `example.invalid` as marker host; both HTTP `3xx Location` and actual HTML `<meta http-equiv="refresh">` directives count as confirmed evidence.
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

## Tested evidence (v0.3.0)

- Offline integration suite: `python3 -m unittest discover -s evals -p 'test_*.py' -v` — **5/5 passing** (includes both SQLi forms, meta-refresh redirect, auth flag, scope rejection, hard request cap, mock model protocol).
- Deliberately vulnerable synthetic lab: `evals/labs/vulnerable_lab.py` (authorized localhost only).
- Lab run: `evals/results/pwn-anything-v0.1-lab.md` / `.json` — **51 read-only GETs, 10 findings** (6 confirmed + 4 reflected-input signals) + 3 hygiene notes: confirmed SQLi on numeric `id` and JSON API `q` (expanded result count 2 vs 0 + DB error), confirmed HTTP and meta-refresh redirects, exposed Git metadata and `.env` variable names only, plus raw HTML/non-HTML/encoded reflection signals.
- **Google Firing Range v0.48 reflected index:** 292 GETs → **46/46 query-parameter tests flagged (100%)** — 40 medium-strength signals (38 raw unescaped HTML + 2 raw angle brackets in non-HTML responses) and 6 low-strength signals (1 encoded-angle echo + 5 URL-sink reflections). Independent fresh-marker check reproduced **46/46**. Chromium executed a harmless `<script>` on the `body` sink. Page lists 48 links; the other 2 (POST form, hidden JSONP callback) are outside the GET-query sweep.
- **Google Firing Range redirect index:** 28 GETs → **3/3 confirmed open redirects (100%)** — two HTTP 302 `Location`, one HTML meta refresh (plus 1 extra low reflected-input signal).
- **Google XSS Game Level 1:** 10 GETs → **1/1 reflected-XSS candidate** on `query`; separate Chromium execution with harmless `<img onerror>` changed the page title to a unique marker.
- **Official OWASP Juice Shop v20.5.0 Docker image:** `/rest/products/search?q=apple` — 14 GETs → **1/1 tested SQLi vector, HIGH confirmed**: quote yields HTTP 500 `SQLITE_ERROR`; equal-length `OR 1=1` tautology returns **56 products / 34,158 bytes**, `OR 1=2` contradiction returns **0 products / 30 bytes**.
- **Field score: 51/51 = 100% detection on attempted known-positive cases** across four famous intentionally vulnerable challenge sets. Full reports, independent checks, browser proofs and limits: `evals/field/README.md`. Not an unseen/exhaustive benchmark or app-wide Juice Shop coverage; reflections stay `signal` unless independently browser-proven; no live-model accuracy or POST/auth/DOM-XSS/SPA field claim.
- The model-assisted path was exercised against a protocol mock, not a live model benchmark. Live AbliteratedAI hypotheses are untrusted suggestions; bring your key and verify.

> Found a real authorized target it maps well — or a miss? Open an issue with the raw report. Evidence over hype.
