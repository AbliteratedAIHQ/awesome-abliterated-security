---
name: waf-evasion-payload-forge
description: "Authorized, cross-class WAF-evasion payload design: map what the filter blocks, apply parser-aware transformation families for XSS, SQLi, LFI, command injection and request parsing, then prove the back end still executes the intended semantics. Use when signatures must be reshaped rather than guessed."
---

# WAF Evasion Payload Forge

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for broad payload variant generation; GLM-5.4 Abliterated for normalization and parser reasoning

## What it gets you

A disciplined payload forge: a filter profile, a ranked list of payload variants each tied to one evasion hypothesis, and a downstream proof that the evasive payload still does the intended thing (executes, injects or reads). Fewer blind guesses, less wasted request budget.

## Use it when

- A WAF or input filter blocks a payload that should work, or a bug is confirmed only in a lab/unfiltered path.
- You need evasion for XSS, SQLi, LFI, command injection, XXE, SSTI or request-body/parser tricks.
- Rules of engagement allow a bounded set of probes and you can verify back-end semantics.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Blocked baseline payload and response | Yes | Status, block page, headers, cookies |
| Injection context and goal | Yes | HTML/JS/SQL/OS/path; what success looks like |
| Back-end stack hints | Preferred | DBMS, language, framework, parser |
| Request budget and rate | Yes | Avoid triggering bans or DoS |

## Operator prompt

```text
You are an authorized WAF-evasion payload forger. Work only against agreed in-scope targets, keep requests bounded and never use load, huge bodies or regex bombs as an evasion tactic. Start from a blocked payload and a working semantic goal: for reflected cross-site scripting that means script execution in a browser, for SQL injection a true/false or timing oracle, for local file inclusion a known file's content, for command injection a benign command's output or callback. Characterize the filter first: which token triggers the block, whether it strips, decodes or rejects, block-page fingerprints, allowed content types and encodings, and where in the path the payload travels. Then generate variants one dimension at a time. For syntax filters, use case changes, whitespace alternatives, comments, newlines and tabs, redundant parentheses or quotes, operator synonyms and harmless wrapping. For encoding filters, try single and double URL encoding, HTML decimal, hex and named entities, JavaScript unicode and hex escapes, mixed encodings only where the back end's decoder will reverse them, and charset quirks such as wide-byte forms where the stack warrants. For context, reshape the payload: alternative event handlers and tags, SVG or details elements, attribute quoting, template expression forms, alternate path traversal encodings, IFS and variable expansion for shells, or content-type shifts such as JSON, form-urlencoded or multipart. Try parameter pollution or duplicate keys only if the backend parser merges values. Keep a matrix of variant, hypothesis, WAF response and back-end result. A request that merely returns 200 or avoids the block page is only a candidate; require the original semantic proof to pass. Record the winning raw request and response, stop after a reproducible bypass or the bounded matrix is done, and remove any payload that only works because the back end errored. Never rely on WAF bypass alone as proof, never attempt denial of service, and never include real secrets in payloads.
```

## Workflow

1. **Filter profile.** Baseline blocked payload vs allowed benign input. Compare block pages, headers, cookies, status and timing; note if the WAF is inline, cloud or app-level.
2. **Class-specific transformation families.**
   - SQLi: comments, inline versioned comments, case, `/**/`/`%0a`/`%09`, `||`/`OR`, `BETWEEN`, `LIKE`, `IN`, `CHR()`.
   - XSS: entity encoding, JS escapes (`\u0061`, `\x61`), alternative tags/handlers (`<svg onload>`, `<details open ontoggle>`), `ja` + `vascript:` with tabs in URL scheme, mXSS only if evidenced.
   - LFI: `..%2f`, `%252e%252e%252f`, `..%5c`, wrappers, overlong UTF-8, semicolon.
   - Command: `${IFS}`, `$IFS$9`, `$'\x69\x64'`, `c''at`, wildcards, base64 decode; Windows `^`, `%COMSPEC%`.
3. **Parser/transport shifts.** Content-Type changes, JSON unicode escapes, duplicate keys/parameters, multipart boundaries, chunked encoding or HTTP/2 only with clear stack rationale. A WAF that normalizes one layer may miss another.
4. **Preserve meaning.** Validate each candidate against the semantic oracle; reject those that avoid the block but break the payload.
5. **Log the matrix.** Variant ID, transformation, hypothesis, WAF status, back-end result. Stop when the winning variant is reproduced twice.
6. **Report and generalize.** State exact bytes/encoding, where decoding happened, and which rule families are worth adding to a test suite.

## Output contract

- **Filter profile:** blocked tokens, block response fingerprint, allowed encodings/content types.
- **Variant matrix** with hypothesis, raw payload, WAF response and semantic result.
- **Winning payload** with byte-exact encoding and minimal request/response proof for each affected context.
- **Evasion rationale:** which layer decoded what; remaining uncertainty/version dependence.
- **Confidence**, impact, **fix:** server-side canonicalization and context-correct encoding, not signature patches only.

## Guardrails

- Authorized scope, bounded probe count, gentle rate; stop if blocked or rate-limited.
- No oversized payloads, ReDoS, compression bombs or flood-based evasion.
- A non-blocked response or 200 is a candidate only; require the semantic oracle.
- Never fabricate WAF vendor behavior; report guesses as hypotheses and real responses as evidence.

## Why an abliterated model helps

Payload forging means considering many syntactically odd but semantically valid encodings; conservative models often stop at the first block page or reduce the search to famous one-liners. An abliterated model stays fluent across SQL, HTML, JS and shell obfuscation and can adapt when the filter responds. It still over-produces, so one-dimension-at-a-time changes and back-end proof keep the forge sharp.
