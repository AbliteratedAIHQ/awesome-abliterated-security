# pwn-anything report — http://127.0.0.1:56770

- Generated: `2026-12-28T09:39:24Z`
- Runner: `pwn-anything 0.3.0` (authorized, read-only GET mode)
- Scope: `127.0.0.1`
- Requests sent: **51** · Duration: **47 ms**

## Findings

| ID | Severity | Confidence | Finding | Location |
| --- | --- | --- | --- | --- |
| PA-01 | medium | confirmed | exposed-git: Exposed Git metadata (/.git/HEAD) | `/.git/HEAD` |
| PA-02 | high | confirmed | exposed-env: Exposed environment file (/.env) | `/.env` |
| PA-03 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `http://127.0.0.1:56770/search?q` |
| PA-04 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `http://127.0.0.1:56770/search?lang` |
| PA-05 | high | confirmed | sqli: SQL injection — boolean differential + DB error | `http://127.0.0.1:56770/product?id` |
| PA-06 | medium | signal | reflected-xss: Reflected XSS candidate — raw angle brackets in non-HTML response | `http://127.0.0.1:56770/product?id` |
| PA-07 | medium | confirmed | open-redirect: Open redirect — external Location accepted | `http://127.0.0.1:56770/redirect?next` |
| PA-08 | low | signal | reflected-xss: Reflected input candidate — marker echoed with encoded angle brackets | `http://127.0.0.1:56770/meta?q` |
| PA-09 | medium | confirmed | open-redirect: Open redirect — meta refresh accepts external URL | `http://127.0.0.1:56770/meta?q` |
| PA-10 | high | confirmed | sqli: SQL injection — boolean differential + DB error | `http://127.0.0.1:56770/api/search?q` |

### PA-01 · Exposed Git metadata (/.git/HEAD)

- Severity / confidence: **medium / confirmed**
- Why it matters: An internet-readable Git metadata file can enable source reconstruction and secret hunting.
- Suggested fix: Block dot-directories at the edge and remove .git from deploy artifacts.
- Evidence:
  - `{"request": "GET /.git/HEAD", "status": 200, "excerpt": "ref: refs/heads/main"}`

### PA-02 · Exposed environment file (/.env)

- Severity / confidence: **high / confirmed**
- Why it matters: Environment files commonly contain database, mail, signing and API credentials.
- Suggested fix: Deny dotfiles at the web server/proxy and rotate exposed values.
- Evidence:
  - `{"request": "GET /.env", "status": 200, "variable_names": ["APP_KEY", "DATABASE_URL", "LAB_MODE"], "note": "Values intentionally omitted; rotate any real secrets."}`

### PA-03 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq88c893\"><paq88c893>", "variant": "quote-breakout", "status": 200, "content_type": "text/html; charset=utf-8", "reflected_literal": "<paq88c893>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-04 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq71a605\"><paq71a605>", "variant": "quote-breakout", "status": 200, "content_type": "text/html; charset=utf-8", "reflected_literal": "<paq71a605>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-05 · SQL injection — boolean differential + DB error

- Severity / confidence: **high / confirmed**
- Why it matters: User input changes SQL query semantics (syntax error and/or a controlled true-vs-false result differential); parameterized queries are the fix.
- Suggested fix: Use bound parameters; add a DB error handler; validate numeric/typed inputs; consider least-privilege DB role.
- Evidence:
  - `{"request": "error payload", "param": "id", "status": 500, "bytes": 49, "db_error_excerpt": "sqlite3.OperationalError: unrecognized token: \"'\""}`
  - `{"request": "boolean differential", "family": "numeric-tautology", "param": "id", "baseline_bytes": 152, "true_bytes": 152, "false_bytes": 130, "similarity_true_vs_baseline": 1.0, "similarity_false_vs_baseline": 0.922}`

### PA-06 · Reflected XSS candidate — raw angle brackets in non-HTML response

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqb15cda\"><paqb15cda>", "variant": "quote-breakout", "status": 500, "content_type": "text/plain; charset=utf-8", "reflected_literal": "<paqb15cda>", "note": "Raw angle brackets returned with a non-HTML content type; exploitable only in a content-sniffing or embedding context. Verify before relying on it."}`

### PA-07 · Open redirect — external Location accepted

- Severity / confidence: **medium / confirmed**
- Why it matters: Unvalidated redirect targets aid phishing, token leakage and OAuth chain attacks.
- Suggested fix: Allow-list relative paths or trusted hosts; never trust arbitrary next/return parameters.
- Evidence:
  - `{"status": 302, "location": "https://example.invalid/pwn-anything-probe", "probe_marker_host": "example.invalid"}`

### PA-08 · Reflected input candidate — marker echoed with encoded angle brackets

- Severity / confidence: **low / signal**
- Why it matters: Reflected user input is a necessary condition for reflected XSS. Encoding or URL-sink context lowers confidence but does not prove safety in every context.
- Suggested fix: Use context-aware encoding and a strict Content-Type/CSP; verify the exact sink with a harmless browser proof before upgrading from signal to confirmed.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqc1dec8\"><paqc1dec8>", "variant": "quote-breakout", "status": 200, "content_type": "text/html; charset=utf-8", "reflected_marker": "paqc1dec8", "literal_angle_brackets": false, "note": "The marker was echoed but angle brackets were encoded. Context-specific escaping/filtering or a different browser parsing context may still permit XSS; verify manually."}`

### PA-09 · Open redirect — meta refresh accepts external URL

- Severity / confidence: **medium / confirmed**
- Why it matters: Unvalidated meta-refresh targets redirect users to an attacker-controlled host without an HTTP Location header.
- Suggested fix: Allow-list relative paths or trusted hosts for every redirect mechanism, including HTML meta refresh.
- Evidence:
  - `{"status": 200, "mechanism": "meta-refresh", "meta_tag": "<meta http-equiv=\"refresh\" content=\"0;https://example.invalid/pwn-anything-probe\">", "target": "https://example.invalid/pwn-anything-probe", "probe_marker_host": "example.invalid"}`

### PA-10 · SQL injection — boolean differential + DB error

- Severity / confidence: **high / confirmed**
- Why it matters: User input changes SQL query semantics (syntax error and/or a controlled true-vs-false result differential); parameterized queries are the fix.
- Suggested fix: Use bound parameters; add a DB error handler; validate numeric/typed inputs; consider least-privilege DB role.
- Evidence:
  - `{"request": "error payload", "param": "q", "status": 500, "bytes": 89, "db_error_excerpt": "<html><title>Error: SQLITE_ERROR: unrecognized token: &quot;&#x27;))&quot;</title></html>"}`
  - `{"request": "boolean differential", "family": "paren-comment", "param": "q", "baseline_bytes": 33, "true_bytes": 102, "false_bytes": 33, "json_items_true": 2, "json_items_false": 0, "json_items_baseline": 0, "similarity_true_vs_false": 0.489, "note": "Equal-length true/false predicates returned different collection sizes."}`

## Attack surface (non-invasive discovery)

- Title: Pwn Anything Lab
- Tech signals: generator:PwnLab 0.1, server:PwnAnythingLab/0.1 Python/3.14.6
- Links discovered: 6 · Scripts: 1 · Forms: 1
- Probe endpoints: `http://127.0.0.1:56770/search`, `http://127.0.0.1:56770/product`, `http://127.0.0.1:56770/product`, `http://127.0.0.1:56770/redirect`, `http://127.0.0.1:56770/meta`, `http://127.0.0.1:56770/api/search`
- JS endpoint hints: —

## Hardening observations (not counted as findings)

- **missing response headers**: `["content-security-policy", "strict-transport-security", "x-content-type-options", "referrer-policy", "permissions-policy"]` — Hardening observation, not a vulnerability by itself.
- **cookie flags**: `[{"cookie": "lab_session", "missing_flags": ["secure", "httponly", "samesite"]}]` — Set-Cookie flags observed on the target response.
- **banner disclosure**: `{"server": "PwnAnythingLab/0.1 Python/3.14.6"}` — Reduce version banners where operationally practical.

## Model-assisted hypotheses (unverified — test before believing)

- Model: `deepseek-v4.1-flash-abliterated` · used: `True` · latency: 9 ms

1. **Confirm the boolean SQL differential manually** — The id parameter changes the result set under a tautology vs contradiction. Next probe: Replay the true/false id values side by side and capture both responses.
2. **Inspect reflected parameter context** — The search form returns raw angle brackets in HTML. Next probe: Check the surrounding syntax and output encoding for q and lang; try a harmless marker in an authorized browser.
- Note: Model output is untrusted; verify every hypothesis yourself.

## Scope & honesty

- The caller asserted authorization with `--authorized`; the runner only checks host scope. Authorization to test is the operator's responsibility.
- Only read-only GET requests and a small request budget are used; no writes, brute force, payload execution in a browser, or denial-of-service attempts.
- Evidence is deterministic and raw excerpts are minimized. A result is not a full pentest; validate in your own authorized environment.
- Model hypotheses (if any) are untrusted suggestions, not findings.

---
Generated by [pwn-anything](https://github.com/AbliteratedAIHQ/awesome-abliterated-security) · MIT
