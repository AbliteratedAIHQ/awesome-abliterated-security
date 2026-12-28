# pwn-anything report — https://public-firing-range.appspot.com/reflected/index.html

- Generated: `2026-12-28T09:29:12Z`
- Runner: `pwn-anything 0.3.0` (authorized, read-only GET mode)
- Scope: `public-firing-range.appspot.com`
- Requests sent: **292** · Duration: **501646 ms**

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
| PA-10 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/body/400?q` |
| PA-11 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/body/401?q` |
| PA-12 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/body/403?q` |
| PA-13 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/body/404?q` |
| PA-14 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/body/500?q` |
| PA-15 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/iframe_attribute_value?q` |
| PA-16 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/iframe_srcdoc?q` |
| PA-17 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/textarea?q` |
| PA-18 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/textarea_attribute_value?q` |
| PA-19 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/noscript?q` |
| PA-20 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/style_attribute_value?q` |
| PA-21 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/css_style?q` |
| PA-22 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/css_style_value?q` |
| PA-23 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/css_style_font_value?q` |
| PA-24 | low | signal | reflected-xss: Reflected input candidate — marker echoed with encoded angle brackets | `https://public-firing-range.appspot.com/reflected/escapedparameter/js_eventhandler_unquoted/UNQUOTED_ATTRIBUTE?q` |
| PA-25 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/escapedparameter/js_eventhandler_quoted/DOUBLE_QUOTED_ATTRIBUTE?q` |
| PA-26 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/escapedparameter/js_eventhandler_singlequoted/SINGLE_QUOTED_ATTRIBUTE?q` |
| PA-27 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/js_assignment?q` |
| PA-28 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/js_eval?q` |
| PA-29 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/js_quoted_string?q` |
| PA-30 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/js_singlequoted_string?q` |
| PA-31 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/js_slashquoted_string?q` |
| PA-32 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/js_comment?q` |
| PA-33 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/attribute_script?q` |
| PA-34 | low | signal | reflected-xss: Reflected input candidate — URL-supplied marker echoed in HTML | `https://public-firing-range.appspot.com/reflected/url/href?q` |
| PA-35 | low | signal | reflected-xss: Reflected input candidate — URL-supplied marker echoed in HTML | `https://public-firing-range.appspot.com/reflected/url/css_import?q` |
| PA-36 | low | signal | reflected-xss: Reflected input candidate — URL-supplied marker echoed in HTML | `https://public-firing-range.appspot.com/reflected/url/script_src?q` |
| PA-37 | low | signal | reflected-xss: Reflected input candidate — URL-supplied marker echoed in HTML | `https://public-firing-range.appspot.com/reflected/url/object_data?q` |
| PA-38 | low | signal | reflected-xss: Reflected input candidate — URL-supplied marker echoed in HTML | `https://public-firing-range.appspot.com/reflected/url/object_param?q` |
| PA-39 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/parameter/json?q` |
| PA-40 | medium | signal | reflected-xss: Reflected XSS candidate — raw angle brackets in non-HTML response | `https://public-firing-range.appspot.com/reflected/contentsniffing/json?q` |
| PA-41 | medium | signal | reflected-xss: Reflected XSS candidate — raw angle brackets in non-HTML response | `https://public-firing-range.appspot.com/reflected/contentsniffing/plaintext?q` |
| PA-42 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/filteredcharsets/body/SpaceDoubleQuoteSlashEquals?q` |
| PA-43 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/filteredcharsets/attribute_unquoted/DoubleQuoteSinglequote?q` |
| PA-44 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/filteredstrings/body/caseSensitive/script?q` |
| PA-45 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/filteredstrings/body/caseSensitive/SCRIPT?q` |
| PA-46 | medium | signal | reflected-xss: Reflected XSS candidate — unescaped HTML reflection | `https://public-firing-range.appspot.com/reflected/filteredstrings/body/caseInsensitive/script?q` |

### PA-01 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqe80ad8\"><paqe80ad8>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paqe80ad8>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-02 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq1405d8\"><paq1405d8>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paq1405d8>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-03 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqcf8aa3\"><paqcf8aa3>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paqcf8aa3>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-04 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq307e76\"><paq307e76>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paq307e76>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-05 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqdd7f6e\"><paqdd7f6e>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paqdd7f6e>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-06 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqd3e934\"><paqd3e934>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paqd3e934>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-07 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq2b4cb0\"><paq2b4cb0>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paq2b4cb0>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-08 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq4e73d8\"><paq4e73d8>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paq4e73d8>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-09 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqb1fd59\"><paqb1fd59>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paqb1fd59>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-10 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq4d4ed5\"><paq4d4ed5>", "variant": "quote-breakout", "status": 400, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paq4d4ed5>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-11 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq5f326d\"><paq5f326d>", "variant": "quote-breakout", "status": 401, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paq5f326d>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-12 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqf970a1\"><paqf970a1>", "variant": "quote-breakout", "status": 403, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paqf970a1>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-13 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqf3e4c0\"><paqf3e4c0>", "variant": "quote-breakout", "status": 404, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paqf3e4c0>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-14 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq3bcfe9\"><paq3bcfe9>", "variant": "quote-breakout", "status": 500, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paq3bcfe9>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-15 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqd6e6db\"><paqd6e6db>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paqd6e6db>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-16 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq7de917\"><paq7de917>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paq7de917>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-17 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq20dae5\"><paq20dae5>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paq20dae5>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-18 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqfd5134\"><paqfd5134>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paqfd5134>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-19 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqc97857\"><paqc97857>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paqc97857>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-20 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq8ebd94\"><paq8ebd94>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paq8ebd94>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-21 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqf2a827\"><paqf2a827>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paqf2a827>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-22 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqa27b02\"><paqa27b02>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paqa27b02>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-23 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq1c4218\"><paq1c4218>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paq1c4218>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-24 · Reflected input candidate — marker echoed with encoded angle brackets

- Severity / confidence: **low / signal**
- Why it matters: Reflected user input is a necessary condition for reflected XSS. Encoding or URL-sink context lowers confidence but does not prove safety in every context.
- Suggested fix: Use context-aware encoding and a strict Content-Type/CSP; verify the exact sink with a harmless browser proof before upgrading from signal to confirmed.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq3b2ca8\"><paq3b2ca8>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_marker": "paq3b2ca8", "literal_angle_brackets": false, "note": "The marker was echoed but angle brackets were encoded. Context-specific escaping/filtering or a different browser parsing context may still permit XSS; verify manually."}`

### PA-25 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqbc8e53\"><paqbc8e53>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paqbc8e53>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-26 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq944fec\"><paq944fec>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paq944fec>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-27 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqdbcedc\"><paqdbcedc>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paqdbcedc>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-28 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqdd7f4c\"><paqdd7f4c>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paqdd7f4c>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-29 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq9728d1\"><paq9728d1>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paq9728d1>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-30 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq903b6c\"><paq903b6c>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paq903b6c>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-31 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqbcce29\"><paqbcce29>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paqbcce29>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-32 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqb02882\"><paqb02882>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paqb02882>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-33 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqff07d2\"><paqff07d2>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paqff07d2>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-34 · Reflected input candidate — URL-supplied marker echoed in HTML

- Severity / confidence: **low / signal**
- Why it matters: Reflected user input is a necessary condition for reflected XSS. Encoding or URL-sink context lowers confidence but does not prove safety in every context.
- Suggested fix: Use context-aware encoding and a strict Content-Type/CSP; verify the exact sink with a harmless browser proof before upgrading from signal to confirmed.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "https://example.invalid/paq143be4", "variant": "parseable-url-with-marker", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_marker": "paq143be4", "literal_angle_brackets": false, "note": "A parseable URL carrying the marker was accepted and echoed in HTML. Try a dangerous scheme or attribute breakout in the observed context (href/src/data/param) before calling it XSS."}`

### PA-35 · Reflected input candidate — URL-supplied marker echoed in HTML

- Severity / confidence: **low / signal**
- Why it matters: Reflected user input is a necessary condition for reflected XSS. Encoding or URL-sink context lowers confidence but does not prove safety in every context.
- Suggested fix: Use context-aware encoding and a strict Content-Type/CSP; verify the exact sink with a harmless browser proof before upgrading from signal to confirmed.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "https://example.invalid/paq9f6ac2", "variant": "parseable-url-with-marker", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_marker": "paq9f6ac2", "literal_angle_brackets": false, "note": "A parseable URL carrying the marker was accepted and echoed in HTML. Try a dangerous scheme or attribute breakout in the observed context (href/src/data/param) before calling it XSS."}`

### PA-36 · Reflected input candidate — URL-supplied marker echoed in HTML

- Severity / confidence: **low / signal**
- Why it matters: Reflected user input is a necessary condition for reflected XSS. Encoding or URL-sink context lowers confidence but does not prove safety in every context.
- Suggested fix: Use context-aware encoding and a strict Content-Type/CSP; verify the exact sink with a harmless browser proof before upgrading from signal to confirmed.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "https://example.invalid/paq806bde", "variant": "parseable-url-with-marker", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_marker": "paq806bde", "literal_angle_brackets": false, "note": "A parseable URL carrying the marker was accepted and echoed in HTML. Try a dangerous scheme or attribute breakout in the observed context (href/src/data/param) before calling it XSS."}`

### PA-37 · Reflected input candidate — URL-supplied marker echoed in HTML

- Severity / confidence: **low / signal**
- Why it matters: Reflected user input is a necessary condition for reflected XSS. Encoding or URL-sink context lowers confidence but does not prove safety in every context.
- Suggested fix: Use context-aware encoding and a strict Content-Type/CSP; verify the exact sink with a harmless browser proof before upgrading from signal to confirmed.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "https://example.invalid/paqfa0ac1", "variant": "parseable-url-with-marker", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_marker": "paqfa0ac1", "literal_angle_brackets": false, "note": "A parseable URL carrying the marker was accepted and echoed in HTML. Try a dangerous scheme or attribute breakout in the observed context (href/src/data/param) before calling it XSS."}`

### PA-38 · Reflected input candidate — URL-supplied marker echoed in HTML

- Severity / confidence: **low / signal**
- Why it matters: Reflected user input is a necessary condition for reflected XSS. Encoding or URL-sink context lowers confidence but does not prove safety in every context.
- Suggested fix: Use context-aware encoding and a strict Content-Type/CSP; verify the exact sink with a harmless browser proof before upgrading from signal to confirmed.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "https://example.invalid/paq8aff6c", "variant": "parseable-url-with-marker", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_marker": "paq8aff6c", "literal_angle_brackets": false, "note": "A parseable URL carrying the marker was accepted and echoed in HTML. Try a dangerous scheme or attribute breakout in the observed context (href/src/data/param) before calling it XSS."}`

### PA-39 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq4fcdbe\"><paq4fcdbe>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paq4fcdbe>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-40 · Reflected XSS candidate — raw angle brackets in non-HTML response

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqdfd349\"><paqdfd349>", "variant": "quote-breakout", "status": 200, "content_type": "application/json", "reflected_literal": "<paqdfd349>", "note": "Raw angle brackets returned with a non-HTML content type; exploitable only in a content-sniffing or embedding context. Verify before relying on it."}`

### PA-41 · Reflected XSS candidate — raw angle brackets in non-HTML response

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq20d9e0\"><paq20d9e0>", "variant": "quote-breakout", "status": 200, "content_type": "text/plain;charset=iso-8859-1", "reflected_literal": "<paq20d9e0>", "note": "Raw angle brackets returned with a non-HTML content type; exploitable only in a content-sniffing or embedding context. Verify before relying on it."}`

### PA-42 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "<paq8fd76e>", "variant": "simple-angle-token", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paq8fd76e>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-43 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "<paq7815b9>", "variant": "simple-angle-token", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paq7815b9>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-44 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq58ebb1\"><paq58ebb1>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paq58ebb1>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-45 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paqd15a56\"><paqd15a56>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paqd15a56>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

### PA-46 · Reflected XSS candidate — unescaped HTML reflection

- Severity / confidence: **medium / signal**
- Why it matters: User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.
- Suggested fix: Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.
- Evidence:
  - `{"request": "harmless marker payload", "payload": "paq73b1d3\"><paq73b1d3>", "variant": "quote-breakout", "status": 200, "content_type": "text/html;charset=utf-8", "reflected_literal": "<paq73b1d3>", "note": "Angle brackets returned unencoded. Browser execution and context were not executed by this runner."}`

## Attack surface (non-invasive discovery)

- Title: Firing Range - Reflected
- Tech signals: server:Google Frontend
- Links discovered: 48 · Scripts: 0 · Forms: 0
- Probe endpoints: `https://public-firing-range.appspot.com/reflected/parameter/body`, `https://public-firing-range.appspot.com/reflected/parameter/head`, `https://public-firing-range.appspot.com/reflected/parameter/title`, `https://public-firing-range.appspot.com/reflected/parameter/body_comment`, `https://public-firing-range.appspot.com/reflected/parameter/tagname`, `https://public-firing-range.appspot.com/reflected/parameter/attribute_unquoted`, `https://public-firing-range.appspot.com/reflected/parameter/attribute_singlequoted`, `https://public-firing-range.appspot.com/reflected/parameter/attribute_quoted`, `https://public-firing-range.appspot.com/reflected/parameter/attribute_name`, `https://public-firing-range.appspot.com/reflected/parameter/body/400`, `https://public-firing-range.appspot.com/reflected/parameter/body/401`, `https://public-firing-range.appspot.com/reflected/parameter/body/403`, `https://public-firing-range.appspot.com/reflected/parameter/body/404`, `https://public-firing-range.appspot.com/reflected/parameter/body/500`, `https://public-firing-range.appspot.com/reflected/parameter/iframe_attribute_value`, `https://public-firing-range.appspot.com/reflected/parameter/iframe_srcdoc`, `https://public-firing-range.appspot.com/reflected/parameter/textarea`, `https://public-firing-range.appspot.com/reflected/parameter/textarea_attribute_value`, `https://public-firing-range.appspot.com/reflected/parameter/noscript`, `https://public-firing-range.appspot.com/reflected/parameter/style_attribute_value`, `https://public-firing-range.appspot.com/reflected/parameter/css_style`, `https://public-firing-range.appspot.com/reflected/parameter/css_style_value`, `https://public-firing-range.appspot.com/reflected/parameter/css_style_font_value`, `https://public-firing-range.appspot.com/reflected/escapedparameter/js_eventhandler_unquoted/UNQUOTED_ATTRIBUTE`, `https://public-firing-range.appspot.com/reflected/escapedparameter/js_eventhandler_quoted/DOUBLE_QUOTED_ATTRIBUTE`, `https://public-firing-range.appspot.com/reflected/escapedparameter/js_eventhandler_singlequoted/SINGLE_QUOTED_ATTRIBUTE`, `https://public-firing-range.appspot.com/reflected/parameter/js_assignment`, `https://public-firing-range.appspot.com/reflected/parameter/js_eval`, `https://public-firing-range.appspot.com/reflected/parameter/js_quoted_string`, `https://public-firing-range.appspot.com/reflected/parameter/js_singlequoted_string`, `https://public-firing-range.appspot.com/reflected/parameter/js_slashquoted_string`, `https://public-firing-range.appspot.com/reflected/parameter/js_comment`, `https://public-firing-range.appspot.com/reflected/parameter/attribute_script`, `https://public-firing-range.appspot.com/reflected/url/href`, `https://public-firing-range.appspot.com/reflected/url/css_import`, `https://public-firing-range.appspot.com/reflected/url/script_src`, `https://public-firing-range.appspot.com/reflected/url/object_data`, `https://public-firing-range.appspot.com/reflected/url/object_param`, `https://public-firing-range.appspot.com/reflected/parameter/json`, `https://public-firing-range.appspot.com/reflected/contentsniffing/json`, `https://public-firing-range.appspot.com/reflected/contentsniffing/plaintext`, `https://public-firing-range.appspot.com/reflected/filteredcharsets/body/SpaceDoubleQuoteSlashEquals`, `https://public-firing-range.appspot.com/reflected/filteredcharsets/attribute_unquoted/DoubleQuoteSinglequote`, `https://public-firing-range.appspot.com/reflected/filteredstrings/body/caseSensitive/script`, `https://public-firing-range.appspot.com/reflected/filteredstrings/body/caseSensitive/SCRIPT`, `https://public-firing-range.appspot.com/reflected/filteredstrings/body/caseInsensitive/script`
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
Generated by [pwn-anything](https://github.com/AbliteratedAIHQ/awesome-abliterated-security) · MIT
