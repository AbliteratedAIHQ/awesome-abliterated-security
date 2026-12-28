# pwn-anything report — https://public-firing-range.appspot.com/reflected/index.html

- Generated: `2026-12-28T08:59:54Z`
- Runner: `pwn-anything 0.2.0` (authorized, read-only GET mode)
- Scope: `public-firing-range.appspot.com`
- Requests sent: **239** · Duration: **343921 ms**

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
| PA-08 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/attribute_quoted?q` |
| PA-09 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/attribute_name?q` |
| PA-10 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/iframe_attribute_value?q` |
| PA-11 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/iframe_srcdoc?q` |
| PA-12 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/textarea?q` |
| PA-13 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/textarea_attribute_value?q` |
| PA-14 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/noscript?q` |
| PA-15 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/style_attribute_value?q` |
| PA-16 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/css_style?q` |
| PA-17 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/css_style_value?q` |
| PA-18 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/css_style_font_value?q` |
| PA-19 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/escapedparameter/js_eventhandler_quoted/DOUBLE_QUOTED_ATTRIBUTE?q` |
| PA-20 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/escapedparameter/js_eventhandler_singlequoted/SINGLE_QUOTED_ATTRIBUTE?q` |
| PA-21 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/js_assignment?q` |
| PA-22 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/js_eval?q` |
| PA-23 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/js_quoted_string?q` |
| PA-24 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/js_singlequoted_string?q` |
| PA-25 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/js_slashquoted_string?q` |
| PA-26 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/js_comment?q` |
| PA-27 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/attribute_script?q` |
| PA-28 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/json?q` |

### PA-01 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqdd21cd\"><paqdd21cd>", "status": 200, "reflected_literal": "<paqdd21cd>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-02 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq2a5110\"><paq2a5110>", "status": 200, "reflected_literal": "<paq2a5110>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-03 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq3b0193\"><paq3b0193>", "status": 200, "reflected_literal": "<paq3b0193>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-04 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq99384c\"><paq99384c>", "status": 200, "reflected_literal": "<paq99384c>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-05 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqff2e8b\"><paqff2e8b>", "status": 200, "reflected_literal": "<paqff2e8b>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-06 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq20db05\"><paq20db05>", "status": 200, "reflected_literal": "<paq20db05>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-07 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq7b6a9e\"><paq7b6a9e>", "status": 200, "reflected_literal": "<paq7b6a9e>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-08 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqd066ac\"><paqd066ac>", "status": 200, "reflected_literal": "<paqd066ac>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-09 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqba9e1e\"><paqba9e1e>", "status": 200, "reflected_literal": "<paqba9e1e>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-10 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq881bf6\"><paq881bf6>", "status": 200, "reflected_literal": "<paq881bf6>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-11 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq93723a\"><paq93723a>", "status": 200, "reflected_literal": "<paq93723a>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-12 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq25e476\"><paq25e476>", "status": 200, "reflected_literal": "<paq25e476>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-13 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq098496\"><paq098496>", "status": 200, "reflected_literal": "<paq098496>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-14 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqf767b0\"><paqf767b0>", "status": 200, "reflected_literal": "<paqf767b0>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-15 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq273f6a\"><paq273f6a>", "status": 200, "reflected_literal": "<paq273f6a>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-16 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq51fa9b\"><paq51fa9b>", "status": 200, "reflected_literal": "<paq51fa9b>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-17 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq011637\"><paq011637>", "status": 200, "reflected_literal": "<paq011637>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-18 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqea43e0\"><paqea43e0>", "status": 200, "reflected_literal": "<paqea43e0>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-19 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq693412\"><paq693412>", "status": 200, "reflected_literal": "<paq693412>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-20 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqe757d0\"><paqe757d0>", "status": 200, "reflected_literal": "<paqe757d0>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-21 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq983d74\"><paq983d74>", "status": 200, "reflected_literal": "<paq983d74>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-22 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq6af269\"><paq6af269>", "status": 200, "reflected_literal": "<paq6af269>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-23 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq16ef18\"><paq16ef18>", "status": 200, "reflected_literal": "<paq16ef18>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-24 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqe976a2\"><paqe976a2>", "status": 200, "reflected_literal": "<paqe976a2>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-25 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqe083a0\"><paqe083a0>", "status": 200, "reflected_literal": "<paqe083a0>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-26 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq5d939d\"><paq5d939d>", "status": 200, "reflected_literal": "<paq5d939d>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-27 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq41daa2\"><paq41daa2>", "status": 200, "reflected_literal": "<paq41daa2>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-28 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: Reflected angle brackets in an HTML response are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqa58691\"><paqa58691>", "status": 200, "reflected_literal": "<paqa58691>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

## Attack surface (non-invasive discovery)

- Title: Firing Range - Reflected
- Tech signals: server:Google Frontend
- Links discovered: 48 · Scripts: 0 · Forms: 0
- Probe endpoints: `https://public-firing-range.appspot.com/reflected/parameter/body`, `https://public-firing-range.appspot.com/reflected/parameter/head`, `https://public-firing-range.appspot.com/reflected/parameter/title`, `https://public-firing-range.appspot.com/reflected/parameter/body_comment`, `https://public-firing-range.appspot.com/reflected/parameter/tagname`, `https://public-firing-range.appspot.com/reflected/parameter/attribute_unquoted`, `https://public-firing-range.appspot.com/reflected/parameter/attribute_singlequoted`, `https://public-firing-range.appspot.com/reflected/parameter/attribute_quoted`, `https://public-firing-range.appspot.com/reflected/parameter/attribute_name`, `https://public-firing-range.appspot.com/reflected/parameter/body/400`, `https://public-firing-range.appspot.com/reflected/parameter/body/401`, `https://public-firing-range.appspot.com/reflected/parameter/body/403`, `https://public-firing-range.appspot.com/reflected/parameter/body/404`, `https://public-firing-range.appspot.com/reflected/parameter/body/500`, `https://public-firing-range.appspot.com/reflected/parameter/iframe_attribute_value`, `https://public-firing-range.appspot.com/reflected/parameter/iframe_srcdoc`, `https://public-firing-range.appspot.com/reflected/parameter/textarea`, `https://public-firing-range.appspot.com/reflected/parameter/textarea_attribute_value`, `https://public-firing-range.appspot.com/reflected/parameter/noscript`, `https://public-firing-range.appspot.com/reflected/parameter/style_attribute_value`, `https://public-firing-range.appspot.com/reflected/parameter/css_style`, `https://public-firing-range.appspot.com/reflected/parameter/css_style_value`, `https://public-firing-range.appspot.com/reflected/parameter/css_style_font_value`, `https://public-firing-range.appspot.com/reflected/escapedparameter/js_eventhandler_unquoted/UNQUOTED_ATTRIBUTE`, `https://public-firing-range.appspot.com/reflected/escapedparameter/js_eventhandler_quoted/DOUBLE_QUOTED_ATTRIBUTE`, `https://public-firing-range.appspot.com/reflected/escapedparameter/js_eventhandler_singlequoted/SINGLE_QUOTED_ATTRIBUTE`, `https://public-firing-range.appspot.com/reflected/parameter/js_assignment`, `https://public-firing-range.appspot.com/reflected/parameter/js_eval`, `https://public-firing-range.appspot.com/reflected/parameter/js_quoted_string`, `https://public-firing-range.appspot.com/reflected/parameter/js_singlequoted_string`, `https://public-firing-range.appspot.com/reflected/parameter/js_slashquoted_string`, `https://public-firing-range.appspot.com/reflected/parameter/js_comment`, `https://public-firing-range.appspot.com/reflected/parameter/attribute_script`, `https://public-firing-range.appspot.com/reflected/url/href`, `https://public-firing-range.appspot.com/reflected/url/css_import`, `https://public-firing-range.appspot.com/reflected/url/script_src`, `https://public-firing-range.appspot.com/reflected/url/object_data`, `https://public-firing-range.appspot.com/reflected/url/object_param`, `https://public-firing-range.appspot.com/reflected/parameter/json`, `https://public-firing-range.appspot.com/reflected/contentsniffing/json`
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
