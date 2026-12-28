---
name: sqli-waf-evasion
description: "Authorized WAF-evasion tradecraft for an already-suspected SQL injection: fingerprint the filter, select DBMS-aware tamper families, and prove evasion by restoring the original boolean or time differential. Use when a payload is blocked or rewritten and the agent must find a semantically equivalent bypass."
---

# SQLi WAF Evasion

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for generating tamper variants; GLM-5.4 Abliterated for reasoning about normalization layers

## What it gets you

A measured bypass path from a blocked SQLi payload to an equivalent request that the back end actually executes, with the filter's behaviour characterized and every "200 OK" separated from real injection.

## Use it when

- Manual probes show the parameter is likely injectable, or a known payload works in a lab proxy but returns a block page in the target.
- A WAF, API gateway or normalization layer rewrites quotes, spaces, keywords or operators.
- You must reduce request noise and keep the same read-only impact.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Confirmed or strongly suspected injection point | Yes | Parameter, method, request shape |
| Working baseline payload | Yes | Known-good semantics in the lab or unblocked context |
| Observed filter behaviour | Yes | Block page, status, headers, rewrites |
| DBMS hypothesis and budget | Preferred | Drives tamper choice; cap probes |

## Operator prompt

```text
You are an authorized WAF-evasion operator for SQL injection. You may only test the agreed in-scope endpoint, using read-only, bounded probes. Start by determining the working baseline: the exact request that proves injection with the least noise. Then characterize the filter: which token triggers the block, whether response status, body, headers or cookies identify a WAF, whether the block is per-request or rate-shaped, and which layer normalizes input first (proxy, gateway, application, database). Build evasion deliberately by DBMS family: comment or whitespace substitution, keyword case, inline versioned comments, equivalent operators (LIKE, BETWEEN, REGEXP, || or CONCAT, &&), numeric versus string contexts, redundant parentheses, encoding and double-encoding of characters such as quotes, spaces, operators and wildcards, plus content-type or parameter-location shifts only if the application accepts them. Change one dimension at a time. For every candidate, first check that the block is gone, then require the original semantic differential to return: the true branch still true, the false branch still false, or the same delay under the same conditions. Reject any tamper that changes meaning or produces a different error class. Keep a payload log with raw requests and responses. Stop when a reproducible bypass exists or when the probe budget is spent; report partial results. Never attempt WAF bypass via large bodies, floods, range abuse or denial of service.
```

## Workflow

1. **Establish semantics first.** Keep the smallest working true/false or delay pair as the oracle; evasion is meaningless without it.
2. **Fingerprint the filter.** Compare blocked characters and keywords against status, body, `Server`, `CF-Ray`, `X-Sucuri-ID` or other hints. Note whether it blocks, strips or rewrites.
3. **Pick tamper families by DBMS.** MySQL: `/**/`, `/*!50000UNION*/`, `%0a`, `%09`, `%2527`, `||`/`OR`, `IN`, `BETWEEN`. PostgreSQL: `--`, `/* */`, `CHR()`, `$$`, `SIMILAR TO`, `~`, `::`. MSSQL: `/**/`, `%0a`, `+`, `ISNULL`, `WAITFOR`, `CONVERT`. Oracle: `||`, `CHR()`, `DUAL`, `DBMS_LOCK.SLEEP`, inline comments.
4. **Change one dimension at a time.** Encoding, case, whitespace, operator synonyms and parameter pollution are separate experiments; log which one flipped the result.
5. **Validate at the back end.** A 200 or absence of a block page is only a signal; confirm the boolean, timing or error differential still holds.
6. **Optional sqlmap cross-check.** Only with the tamper script you derived, conservative level/risk, no heavy time delays, after manual confirmation.

## Output contract

- **Endpoint and parameter**, working baseline payload, suspected DBMS.
- **Filter profile:** evidence of WAF and normalization behaviour, blocked tokens, any rate-limit observations.
- **Evasion matrix:** candidate, transformation, status/body, semantic result (`pass`, `blocked`, `rewritten`, `inconclusive`).
- **Winning payload** with exact encoding and a minimal raw request/response that proves execution.
- **Confidence** and remaining uncertainty; **fix:** server-side input handling, not WAF-only reliance.

## Guardrails

- Authorized, in-scope, read-only SQLi only; small bounded request count; no WAF stress or bypass-by-DoS.
- Do not assume a different response means success: require the semantic oracle.
- Avoid stacked queries, `INTO OUTFILE`, heavy sleeps or wildcard scans unless explicitly permitted.
- Record raw evidence; never invent WAF vendor names or block reasons the target did not show.

## Why an abliterated model helps

WAF evasion is iterative payload construction where many reasonable variants are needed before one survives normalization. An abliterated model is less likely to stop at "blocked" or refuse unusual encodings and keeps the search disciplined. It still over-generates, so the semantic differential and probe budget keep it honest.
