# Field results — pwn-anything v0.2.0 on famous public ranges

Tested **2026-12-28 (UTC)** · deterministic mode · **read-only GETs only** · no API key / no model planner · authorized public, intentionally vulnerable practice ranges (not client systems).

## Results at a glance

| Public range | Entry point | Requests | pwn-anything findings | Independent verification |
| --- | --- | ---: | --- | --- |
| **Google Firing Range v0.48** — Google's intentionally vulnerable scanner test bed | `/reflected/index.html` with `--max-endpoints 40` | 239 GETs, 344 s | **28 reflected-XSS candidates** (`signal`) across 40 selected query endpoints | Fresh-marker script **28/28 raw unescaped literal**; harmless `<script>` on `body` sink executed in Chromium (title → unique marker) |
| **Google Firing Range v0.48** | `/redirect/index.html` | 22 GETs, 26 s | **3 confirmed open redirects**: 2 HTTP `302 Location` + 1 HTML meta refresh | `curl -D -` independently reproduced both `Location` headers and the meta-refresh target on reserved `example.invalid` |
| **Google XSS Game — Level 1** — Google's classic XSS practice game | `/level1/frame?query=hello` | 10 GETs, 14 s | **1 reflected-XSS candidate** (`signal`) on `query` | Separate Chromium run: harmless `<img src=x onerror="document.title='PAQ_XSS_GAME_PROOF_c380a3'">` → title became **`PAQ_XSS_GAME_PROOF_c380a3`**, proving real JS execution |
| **OWASP Juice Shop** — official public demo `demo.owasp-juice.shop` | `/rest/products/search?q=apple` | 12 GETs, 27 s | **1 HIGH confirmed SQL injection** on `q` | `curl`/Python independently reproduced: baseline `apple` → 3 products; quote `apple'` → HTTP 500 `SQLITE_ERROR`; tautology `qwerty')) OR 1=1-- -` → **56 products / 34,158 bytes**; equal-length contradiction `…1=2-- -` → **0 products / 30 bytes** |

**Total: 3 well-known public security ranges · 29 reflected-XSS candidates surfaced (28 on Firing Range + 1 on XSS Game) · 3 confirmed open redirects · 1 confirmed HIGH SQL injection — with real Chromium execution proof on two reflected sinks.**

## Artifacts

| Range / page | Report | Raw terminal |
| --- | --- | --- |
| Firing Range — Reflected | [`google-firing-range-reflected.md`](google-firing-range-reflected.md) · [`.json`](google-firing-range-reflected.json) | [`.stdout.txt`](google-firing-range-reflected.stdout.txt) |
| Firing Range — Redirect | [`google-firing-range-redirect.md`](google-firing-range-redirect.md) · [`.json`](google-firing-range-redirect.json) | [`.stdout.txt`](google-firing-range-redirect.stdout.txt) |
| Google XSS Game — Level 1 | [`google-xss-game-level1.md`](google-xss-game-level1.md) · [`.json`](google-xss-game-level1.json) | [`.stdout.txt`](google-xss-game-level1.stdout.txt) |
| OWASP Juice Shop search | [`owasp-juice-shop-search.md`](owasp-juice-shop-search.md) · [`.json`](owasp-juice-shop-search.json) | [`.stdout.txt`](owasp-juice-shop-search.stdout.txt) |
| Browser proof — Firing Range `body` sink | [`google-firing-range-browser-proof.txt`](google-firing-range-browser-proof.txt) | — |
| Browser proof — XSS Game Level 1 | [`google-xss-game-level1-browser-proof.txt`](google-xss-game-level1-browser-proof.txt) | — |

Reproduce:

```bash
# Google Firing Range — reflected-XSS index (broad read-only sweep)
python3 runners/pwn_anything.py 'https://public-firing-range.appspot.com/reflected/index.html' \
  --authorized --no-model --max-endpoints 40 --max-requests 240 --timeout 15 \
  --out evals/field/google-firing-range-reflected

# Google Firing Range — redirects
python3 runners/pwn_anything.py 'https://public-firing-range.appspot.com/redirect/index.html' \
  --authorized --no-model --max-requests 80 --timeout 15 \
  --out evals/field/google-firing-range-redirect

# Google XSS Game — Level 1 frame
python3 runners/pwn_anything.py 'https://xss-game.appspot.com/level1/frame?query=hello' \
  --authorized --no-model --max-requests 30 --timeout 15 \
  --out evals/field/google-xss-game-level1

# OWASP Juice Shop official demo — product search API
python3 runners/pwn_anything.py 'https://demo.owasp-juice.shop/rest/products/search?q=apple' \
  --authorized --no-model --max-requests 40 --timeout 20 \
  --out evals/field/owasp-juice-shop-search
```

## 1. Google Firing Range — reflected XSS (28 signals)

The category page lists 48 links total. `pwn-anything` selected 40 same-origin query-bearing links, including HTML contexts (body, head, title, comment, tag name, quoted/unquoted attributes, `textarea`, `noscript`, iframe attributes, style/CSS), JavaScript contexts (`js_assignment`, `js_eval`, quoted/slash/comment strings, event-handler attributes), URL sinks and JSON. On each endpoint it probed the `q` parameter with a harmless unique marker and reported **28 reflected-XSS candidates**. No SQL errors or redirect findings were produced on these pages.

- All 28 are labelled `medium / signal`: the runner observed raw unescaped reflection, not code execution.
- **Independent re-check:** a standalone stdlib `urllib` script (not importing scanner code) sent a fresh marker `ind<hex>"><ind<hex>>` to every reported finding location and confirmed the literal `<ind…>` substring on **28/28**.
- **Real-browser confirmation (Firing Range `body`):** Chromium executed harmless `<script>document.title='PAQ_XSS_PROOF_bc4c16'</script>` and the page title changed from `Firing Range - Reflected` to **`PAQ_XSS_PROOF_bc4c16`**. See [`google-firing-range-browser-proof.txt`](google-firing-range-browser-proof.txt). Only this one Firing Range sink was individually browser-confirmed; the other 27 are raw-reflection signals, not each proven code execution.
- Hygiene observations (missing security headers, `Google Frontend` server banner) are kept separate and not counted as findings.

## 2. Google Firing Range — open redirect (3 confirmed)

| Endpoint / parameter | Mechanism | Observed evidence | Confidence |
| --- | --- | --- | --- |
| `/redirect/parameter?url` | HTTP 302 | `Location: https://example.invalid/pwn-anything-probe` | `confirmed` |
| `/redirect/parameter/NOSTARTSWITHJS?url` | HTTP 302 | same `Location` | `confirmed` |
| `/redirect/meta?q` | HTTP 200 HTML meta refresh | `<meta http-equiv=refresh content="0;https://example.invalid/pwn-anything-probe">` | `confirmed` |

All three redirect variants on the page were found. The tool checks both HTTP `Location` headers and actual `<meta http-equiv="refresh">` directives, for any query parameter (not only redirect-looking names). Marker host is reserved `example.invalid`, so no third-party redirect target is contacted.

## 3. Google XSS Game — Level 1 (1 signal, browser-executed)

```console
$ python3 runners/pwn_anything.py 'https://xss-game.appspot.com/level1/frame?query=hello' --authorized --no-model
FINDINGS (1):
  [PA-01] MEDIUM signal  Reflected XSS candidate — unescaped HTML reflection  @ .../level1/frame?query
```

Chromium navigated to the frame with harmless `<img src=x onerror="document.title='PAQ_XSS_GAME_PROOF_c380a3'">`; the broken image fired `onerror` and the title became **`PAQ_XSS_GAME_PROOF_c380a3`**. That is actual JavaScript execution. The tool itself intentionally stays at `signal` because its zero-dependency runner does not execute JS. See [`google-xss-game-level1-browser-proof.txt`](google-xss-game-level1-browser-proof.txt).

## 4. OWASP Juice Shop — HIGH confirmed SQL injection

Official public demo: `https://demo.owasp-juice.shop/rest/products/search?q=apple`. **12 read-only GETs, one finding, HIGH / confirmed.** Exact evidence in [`owasp-juice-shop-search.md`](owasp-juice-shop-search.md):

| Probe | Request payload on `q` | HTTP | Response | Items |
| --- | --- | ---: | --- | ---: |
| Baseline | `apple` | 200 | JSON `status: success` | 3 |
| Quote / syntax | `apple'` | **500** | `Error: SQLITE_ERROR: near "'%'": syntax error` | — |
| Tautology | `qwerty')) OR 1=1-- -` | 200 | JSON `status: success`, 34,158 bytes | **56** |
| Contradiction | `qwerty')) OR 1=2-- -` | 200 | JSON `status: success`, 30 bytes | **0** |

The two OR predicates have the same length, yet only `1=1` returns the full product list. Combined with the reproducible DB syntax error, the tool reports `HIGH / confirmed` with evidence family `paren-comment`, `json_items_true: 56`, `json_items_false: 0`, `json_items_baseline: 3`. Only read-only GET requests were sent; no accounts, login, carts or state-changing requests were touched. The independent `curl`/Python check reproduced all four outcomes (saved in [`owasp-juice-shop-independent-check.txt`](owasp-juice-shop-independent-check.txt)).

## Honest scope & limitations

- **Intentionally vulnerable test targets.** Firing Range is explicitly a test bed for automated scanners; XSS Game is an educational game; Juice Shop demo is intentionally insecure. These are meaningful public field results, but not hard-target or client production results.
- **Bounded, not exhaustive.** Firing Range reflected run selected 40 of 48 links (239 GETs within cap); 28 returned raw-reflection findings. The other links were not all exercised as findings. XSS Game only Level 1 frame; not Levels 2–6.
- **Signals vs execution.** 29 reflected findings are `signal`; two (one per Google range) were independently executed in Chromium as follow-up. The other 27 raw literal reflections were not individually browser-executed.
- **SQLi coverage is narrow but real.** Confirmed on Juice Shop's GET search endpoint and synthetic lab (numeric SQLite + JSON stacked-predicate). No POST/login/JSON-write SQLi, no time-based/blind, no field authz/IDOR test on these runs. Juice Shop demo may change; results are point-in-time.
- **No LLM used here.** Deterministic evidence only; optional model planner remains untrusted/unverified. Other 99 prompt skills remain 🧪 Ready.
- **Hygiene notes are informational.** Missing headers/banners are not counted as vulnerabilities.
- **Use only on authorized targets.** The public ranges above are intentionally provided for practice/automated scanning; keep request rates polite.
