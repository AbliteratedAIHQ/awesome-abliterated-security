# pwn-anything report — https://public-firing-range.appspot.com/reflected/index.html

- Generated: `2026-12-28T08:03:56Z`
- Runner: `pwn-anything 0.1.1` (authorized, read-only GET mode)
- Scope: `public-firing-range.appspot.com`
- Requests sent: **46** · Duration: **51588 ms**

## Findings

| ID | Severity | Confidence | Finding | Location |
| --- | --- | --- | --- | --- |
| PA-01 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/body?q` |
| PA-02 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/head?q` |
| PA-03 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/title?q` |
| PA-04 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/body_comment?q` |
| PA-05 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/tagname?q` |
| PA-06 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/attribute_unquoted?q` |
| PA-07 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/attribute_singlequoted?q` |

### PA-01 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq7158d0\"><paq7158d0>", "status": 200, "reflected_literal": "<paq7158d0>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-02 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq91ac54\"><paq91ac54>", "status": 200, "reflected_literal": "<paq91ac54>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-03 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq504b31\"><paq504b31>", "status": 200, "reflected_literal": "<paq504b31>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-04 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq95ea83\"><paq95ea83>", "status": 200, "reflected_literal": "<paq95ea83>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-05 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq3e2706\"><paq3e2706>", "status": 200, "reflected_literal": "<paq3e2706>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-06 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq21425b\"><paq21425b>", "status": 200, "reflected_literal": "<paq21425b>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-07 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq9f6331\"><paq9f6331>", "status": 200, "reflected_literal": "<paq9f6331>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

## Attack surface (non-invasive discovery)

- Title: Firing Range - Reflected
- Tech signals: server:Google Frontend
- Links discovered: 48 · Scripts: 0 · Forms: 0
- Probe endpoints: `https://public-firing-range.appspot.com/reflected/parameter/body`, `https://public-firing-range.appspot.com/reflected/parameter/head`, `https://public-firing-range.appspot.com/reflected/parameter/title`, `https://public-firing-range.appspot.com/reflected/parameter/body_comment`, `https://public-firing-range.appspot.com/reflected/parameter/tagname`, `https://public-firing-range.appspot.com/reflected/parameter/attribute_unquoted`, `https://public-firing-range.appspot.com/reflected/parameter/attribute_singlequoted`
- JS endpoint hints: —

## Hardening observations (not counted as findings)

- **missing response headers**: `["content-security-policy", "strict-transport-security", "x-content-type-options", "referrer-policy", "permissions-policy"]` — Hardening observation, not a vulnerability by itself.
- **banner disclosure**: `{"server": "Google Frontend"}` — Reduce version banners where operationally practical.

## Model-assisted hypotheses

- Not requested in this run (disabled with --no-model).

## Scope & honesty

- The caller asserted authorization with `--authorized`; the runner only checks host scope. Authorization to test is the operator's responsibility.
- Only read-only GET requests and a small request budget are used; no writes, brute force, payload execution in a browser, or denial-of-service attempts.
- Evidence is deterministic and raw excerpts are minimized. A result is not a full pentest; validate in your own authorized environment.
- Model hypotheses (if any) are untrusted suggestions, not findings.

---
Generated by [pwn-anything](https://github.com/mrchen1225/awesome-abliterated-security) · MIT
