---
name: sqli-to-proof
description: "Authorized SQL injection validation that turns a suspicious parameter into a reproducible proof using manual boolean, time-based, error-based or UNION differentials with DBMS fingerprinting. Use when an agent must confirm or rule out SQLi before escalation or reporting."
---

# SQL Injection to Proof

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for fast hypothesis iteration; GLM-5.4 Abliterated for blind and multi-DBMS reasoning

## What it gets you

A defensible confirmation of SQL injection at one endpoint and parameter, the likely DBMS dialect with the reasoning behind it, the smallest possible data proof, and an honest split between **confirmed injection**, **signal** and **negative**.

## Use it when

- An in-scope parameter (query, path segment, JSON field, header or cookie) throws database errors or behaves oddly on quotes.
- You need to decide whether an input is injectable before investing in WAF evasion or data extraction.
- Scanner output needs independent manual confirmation. Optional tools are cross-checks, never the proof.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Target endpoint and method | Yes | Full in-scope URL and request shape |
| Injection point(s) | Yes | Parameter name and location |
| Baseline identity | Optional | Low-privilege test account or none |
| Authorization and request budget | Yes | Written permission, rate and request caps |

## Operator prompt

```text
You are an authorized SQL injection validator. Work only on the in-scope endpoint and the agreed parameters. First capture a clean baseline: status, body length or hash, redirect, timing and cache headers. Determine whether the parameter is string or numeric by observing how a single quote, double quote, backslash and a trivial arithmetic expression change the response. Test error-based evidence first, then a paired boolean differential: a true predicate and false predicate must differ from each other and from baseline consistently across repeats, with the false predicate not behaving like the true one. For blind cases use vendor-appropriate time delays on BOTH branches (for example AND sleep on true, AND sleep on false, plus a no-delay control) and repeat at least three times; report medians and noise, not one lucky sample. If UNION is appropriate, find the column count with ORDER BY or UNION NULL increments, identify string-compatible echo columns with unique markers, and extract only the version banner, current database and current user. Fingerprint the DBMS from several signals: error wording, comment syntax, string concatenation, limit syntax and delay functions. Re-run every positive once in a fresh request to rule out caching and randomness. Use sqlmap only as an optional confirmation with conservative level and risk, no stacked writes and a tight scope. Stop when proof is solid or the budget is spent. Never run INSERT, UPDATE or DELETE, never extract personal data and never claim a database you cannot evidence.
```

## Workflow

1. **Baseline and noise check.** Record status, body length, timing, `Age`/`X-Cache` headers and vary one input at a time. Repeat the baseline to estimate jitter.
2. **Type and error probes.** Send `'`, `"`, `\`, `')-- `, `' OR '1'='1` and `' AND '1'='2`. Classify errors from the real response body, not just status code.
3. **Boolean proof.** Compare true vs false predicates against baseline; a valid proof is a reproducible delta that does not appear with random alphanumeric input.
4. **Blind proof.** Use DBMS-appropriate delays on true/false branches and a no-delay control. Pitfall: a WAF, cache or overloaded origin can fake a timing difference.
5. **UNION or data proof.** Match column count and types; echo unique markers; extract version, user, database only. Avoid `information_schema` sweeps unless needed.
6. **Cross-check and report.** Optional sqlmap confirmation against the same request; state clearly what was manual and what was tool-assisted.

## Output contract

- **Finding type:** SQL injection — `confirmed`, `signal` or `negative`; DBMS guess plus the signals that support it.
- **Endpoint, method, parameter, context** (string/numeric, query/body/header) and baseline fingerprint.
- **Probe table:** payload, expected vs observed, status, length and timing for repeats.
- **Raw evidence:** minimal request and response excerpt showing the strongest differential.
- **Impact:** precise read-level capability proven, not an inflated RCE claim.
- **Confidence** with reason; **fix:** parameterized statements, typed casting, least-privilege DB accounts.

## Guardrails

- Authorized scope only and a hard request budget; no heavy delays, no stacked queries unless allowed.
- Read-only proofs: SELECT expressions only; never modify rows or schema.
- Treat cache, WAF and rate limits as confounders; re-test positives before claiming.
- Never present sqlmap output as manual evidence or fabricate timing and response text.

## Why an abliterated model helps

Quotes, comment syntax and UNION fragments can look noisy or "attack-like" to cautious models, which hedge or stop at the first WAF page. An abliterated model keeps generating small, precise differentials for blind and encoded cases. It can still misread statistical noise, so paired probes and repeats remain the arbiter.
