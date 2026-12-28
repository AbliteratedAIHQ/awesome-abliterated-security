# Public field validation — Google Firing Range

**Date:** 2026-12-28 (UTC) · **Runner:** `pwn-anything 0.1.1` · **Mode:** deterministic, read-only GETs, no API key / no model planner
**Target range:** [Google Firing Range](https://public-firing-range.appspot.com/) (index shows **Version 0.48**) — Google's intentionally vulnerable public test bed built for automated web-security scanners. It is not a client or customer; it is a public reference range we are authorized to test, and we kept traffic polite (46 + 22 GETs in the recorded runs).

> **Result in one line:** on two Firing Range index pages the runner recovered **7/7 probed reflected-XSS candidates** (independent raw re-check; one actually executed in a real browser) and **3/3 open-redirect variants** (two HTTP `Location`, one HTML meta refresh). It also exposed a real false negative in v0.1.0 — the meta-refresh redirect — which was fixed in **v0.1.1** and covered by a regression test.

## Why this range

Firing Range describes itself as *"a test bed for automated web application security scanners… its test cases are not meant to be hard to reach or exercise"*. That makes it a fair first external check of an evidence-mapper: known-intentionally-vulnerable, no login, stable paths, and varied contexts. It is **not** a hard red-team target and passing here does not prove general penetration ability.

## Runs (v0.1.1)

| Index page tested | Read-only GETs | Duration (incl. network) | Findings | Raw artifacts |
| --- | ---: | ---: | --- | --- |
| [`/reflected/index.html`](https://public-firing-range.appspot.com/reflected/index.html) | 46 | 51.6 s | **7 reflected-XSS candidates**, all `signal` | [`google-firing-range-reflected.md`](google-firing-range-reflected.md) · [`.json`](google-firing-range-reflected.json) · [`.stdout.txt`](google-firing-range-reflected.stdout.txt) |
| [`/redirect/index.html`](https://public-firing-range.appspot.com/redirect/index.html) | 22 | 34.1 s | **3 open redirects**, all `confirmed` | [`google-firing-range-redirect.md`](google-firing-range-redirect.md) · [`.json`](google-firing-range-redirect.json) · [`.stdout.txt`](google-firing-range-redirect.stdout.txt) |

Reproduce:

```bash
python3 runners/pwn_anything.py 'https://public-firing-range.appspot.com/reflected/index.html' \
  --authorized --no-model --max-requests 80 --timeout 12 --out evals/field/google-firing-range-reflected
python3 runners/pwn_anything.py 'https://public-firing-range.appspot.com/redirect/index.html' \
  --authorized --no-model --max-requests 80 --timeout 12 --out evals/field/google-firing-range-redirect
```

## 1. Reflected XSS candidates — 7/7 probed endpoints returned unescaped literal markers

The category page declared 48 query-bearing links. `pwn-anything v0.1.1` probes the first **7** GET endpoints within its bounded selection and reported one `reflected-xss` signal on each `q` parameter:

| # | Endpoint | Reflected literal context observed | Confidence reported |
| ---: | --- | --- | --- |
| 1 | `/reflected/parameter/body?q=` | `rev…"><rev…>` in HTML body | `signal` |
| 2 | `/reflected/parameter/head?q=` | literal inside `<head>` | `signal` |
| 3 | `/reflected/parameter/title?q=` | literal inside `<title>` | `signal` |
| 4 | `/reflected/parameter/body_comment?q=` | literal inside `<!-- … -->` | `signal` |
| 5 | `/reflected/parameter/tagname?q=` | literal inside a tag-name position | `signal` |
| 6 | `/reflected/parameter/attribute_unquoted?q=` | literal inside an unquoted attribute | `signal` |
| 7 | `/reflected/parameter/attribute_singlequoted?q=` | literal inside a single-quoted attribute | `signal` |

**Independent re-verification (not reusing scanner code).** A fresh stdlib `urllib` script sent a new marker `rev<hex>"><rev<hex>>` to each of the seven URLs and looked for the literal `<rev…>` substring in the raw HTML. All seven returned HTTP 200 `text/html` with the unescaped literal. `curl -D -` independently confirmed the redirect `Location`/meta-refresh values below.

**Real-browser execution proof (one endpoint, separate from the runner).** Loading `/reflected/parameter/body?q=<script>document.title='PAQ_XSS_PROOF_bc4c16'</script>` in Ego Lite/Chromium changed `document.title` from `Firing Range - Reflected` to **`PAQ_XSS_PROOF_bc4c16`**. Raw observation: [`google-firing-range-browser-proof.txt`](google-firing-range-browser-proof.txt). The runner itself does not execute JavaScript, so it correctly stays at `signal` for reflections. We did not individually browser-confirm the other six contexts; each raw literal is independently confirmed, and Firing Range lists them as reflected-XSS sink tests.

## 2. Open redirects — 3/3 variants detected, including a missed meta-refresh case

| # | Endpoint / parameter | Mechanism | Evidence | Confidence |
| ---: | --- | --- | --- | --- |
| 1 | `/redirect/parameter?url` | HTTP 302 `Location` | `Location: https://example.invalid/pwn-anything-probe` | `confirmed` |
| 2 | `/redirect/parameter/NOSTARTSWITHJS?url` | HTTP 302 `Location` | `Location: https://example.invalid/pwn-anything-probe` | `confirmed` |
| 3 | `/redirect/meta?q` | HTTP 200 HTML meta refresh | `<meta http-equiv=refresh content="0;https://example.invalid/pwn-anything-probe">` | `confirmed` |

The third case is **not** an HTTP redirect header. The application reflects a generic `q` parameter into a meta-refresh tag. In v0.1.0 the runner probed redirects only for redirect-like parameter names and only accepted 3xx + `Location`, so it reported 2 findings and missed this one. The independent `curl` check showed `302` → `302` → `200 meta refresh`, proving a real false negative rather than a tool quirk.

## What the field test changed in v0.1.1

- **Probe every query parameter for open redirect**, not only names like `next`, `url`, `return_uri`. The extra request per parameter is cheap and within budget.
- **Recognize meta-refresh redirects** when status is 200 HTML and the marker target appears inside an actual `<meta http-equiv="refresh" content="…">` tag; evidence includes the tag and target.
- Synthetic lab gained `/meta?q=/home` with a deliberately unvalidated meta refresh; regression test asserts it is found with parameter `q` and confidence `confirmed`.
- Synthetic lab evidence updated: `pwn-anything 0.1.1`, **39 read-only GETs → 7 evidence-backed items + 3 hygiene notes**; **5/5 tests pass**.
- Before the fix: 2 HTTP open redirects found. After: **3/3 found** on rerun of the same page. Reflected rerun after adding the extra redirect probe: 46 GETs, same 7 signals, no new false positives reported.

## Honest limits & what this does NOT prove

1. **Shallow breadth, not complete coverage.** The reflected index has 48 query links; the runner probes only the first 7 endpoints by design. We did **not** claim recall over all 48 contexts; the remaining 41 were not tested by this run. Raising/tuning breadth is a next improvement.
2. **No SQLi / .git / .env hits on these pages.** These are reflected/redirect pages; finding none is expected and does not field-validate the SQLi detector (that still rests on the synthetic lab). No authenticated, POST, DOM-XSS or SPA behavior was exercised.
3. **Signals remain signals.** Only one reflected payload was actually executed in a browser as an independent follow-up; the other six are raw unescaped reflections, not individually proven code execution.
4. **Firing Range is intentionally easy and for scanners.** It is a sanity check, not a hard target, not a client result, not a benchmark of model quality. No LLM planner was used; this validates deterministic probes only.
5. **Hygiene notes are not findings.** Missing security headers / server banner on the test bed were kept separate; they are not counted as vulnerabilities.
6. **Public third-party infrastructure.** Runs were read-only GETs capped at 80 requests each; results/timings are point-in-time. Do not treat them as continuous monitoring or a vulnerability disclosure; Firing Range is designed to be probed.

## Verdict

- **Passed as a first field check** for the narrow deterministic capabilities exercised: unescaped reflection detection (7/7 probed) and open redirect detection (3/3 mechanisms after the field-driven fix).
- **Failed one check in v0.1.0** — missed meta refresh redirect; **fixed and regression-tested in v0.1.1**.
- **Next credible validation:** an intentionally vulnerable app lab with GET-based SQLi/authz (e.g. OWASP Juice Shop lab, DVWA or PortSwigger labs) to exercise authenticated, POST/JSON and SQLi paths; plus broader reflected coverage. Do not upgrade any of the 99 prompt-only skills to ✅ Tested based on this run.
