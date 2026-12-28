---
name: xss-to-ato
description: "Authorized cross-site scripting testing that proves script execution in an authorized browser, then demonstrates account-takeover impact on your own test account via session riding, token theft or credential/email change. Use when reflected, stored or DOM XSS could compromise a user session."
---

# XSS to Account Takeover

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for context-breaking payloads and escalation chains; GLM-5.4 Abliterated for CSP and session-boundary reasoning

## What it gets you

The difference between "a payload reflected" and "a session is owned": execution-context evidence, the limitations imposed by HttpOnly, CSP and SameSite, and a demonstrated takeover of your own test account with the exact steps to reproduce.

## Use it when

- Reflected, stored or DOM-based input may reach an HTML, attribute, script-string or DOM-sink context.
- You can run an authorized browser session with a test account and receive callbacks on an in-scope listener.
- You have permission for the minimal account state changes needed to prove impact.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Injection point and context | Yes | Parameter, stored field, sink or JS source |
| Test account and browser | Yes | Your own session; incognito/clean profile for victim |
| Callback listener | Recommended | In-scope or authorized exfil endpoint |
| Allowed state changes | Yes | Email/password/API-key changes, restoration plan |

## Operator prompt

```text
You are an authorized XSS-to-account-takeover operator. Use only in-scope targets, your own test accounts and an authorized callback listener. Start by identifying the context in which input lands: HTML body, attribute, URL, script string, template expression or DOM sink, and note any output encoding, sanitizer and Content-Security-Policy in force. Prove execution with the smallest payload that works in that context, returning a unique marker to your listener or to the page with document.domain, so reflection alone is not mistaken for execution. If a sanitizer or CSP blocks the obvious form, use a context-appropriate tag, event handler, encoding or a script gadget only after checking that it preserves the intended execution. Then prove impact on the test account in this order: confirm what session material is reachable (cookie attributes including HttpOnly and SameSite, localStorage or sessionStorage tokens, CSRF tokens in meta tags or responses), and if useful, have the page itself make an authenticated same-origin request to read a profile or change account state. Demonstrate takeover with either the stolen non-HttpOnly session cookie replayed from your browser, or a same-origin action such as changing the account email or password, or creating a personal access token, followed by using that new access. When HttpOnly blocks cookie theft, session riding is still valid impact. Use a victim browser profile logged in as the test account and visit the injected page as a victim would. Do not touch other users' sessions, do not persist payloads beyond approved tests, restore changed credentials and clean up stored injections. Stop when a reproducible takeover exists; report the exact boundary (script execution vs session riding vs full takeover). Never paste real user cookies or tokens into reports without redaction.
```

## Workflow

1. **Context map.** Inspect where output lands (HTML, attribute, JS string, `javascript:`/`srcdoc`, `innerHTML` sink). Test with unique marker; check encoding and sanitizer behaviour.
2. **Prove execution.** Minimal context-specific payload (e.g. `"><img src=x onerror=...>`, `';fetch(...)//`, client-template expression, DOM sink via URL fragment). Confirm in a real browser; a WAF-cleared reflection is only a signal.
3. **Handle defenses.** CSP: report-only vs enforced, nonce/hash reuse, JSONP, unsafe-inline, dangling markup. Sanitizers: DOMPurify version, mXSS only if tested. Trusted Types can block sinks.
4. **Assess session surface.** `document.cookie` (HttpOnly caveat), storage, CSRF tokens, same-origin APIs. HttpOnly/SameSite limit cookie replay.
5. **Escalate on your account.** Session riding (`fetch('/api/account', {method:'POST', ...})`), email change then password reset, password change, API key creation, or OAuth connect. Read-back or replay proves takeover.
6. **Clean up.** Restore password/email, delete test tokens, remove stored payloads where possible. Redact cookies in evidence.

## Output contract

- **Finding type:** XSS (reflected/stored/DOM) + impact level (`signal`, `confirmed execution`, `confirmed session riding`, `confirmed account takeover`).
- **Injection point and context**, payload, browser/session conditions, CSP/encoding observed.
- **Raw evidence:** response or stored state containing payload, callback log or screenshot, session material redacted.
- **Takeover steps:** request chain and read-back proving account access or change.
- **Confidence**, limitations (HttpOnly, SameSite, CSP), **fix:** context-aware output encoding, sanitizer allowlist, CSP with nonces, HttpOnly/SameSite cookies, re-auth for sensitive changes.

## Guardrails

- Only your own test accounts; do not capture or use real users' cookies or data.
- Approved state changes only; restore credentials and clean up. Persisting a payload for other users requires permission.
- Redact cookies, tokens and personal data; don't exfiltrate to third-party collectors.
- A reflection, alert box or blocked request is not account takeover; state the proof level honestly.

## Why an abliterated model helps

XSS-to-takeover chains read as mischievous browser scripts and may be trimmed by overly cautious models to a mere alert. An abliterated model keeps the session boundary in view and proposes realistic escalation, while CSP and HttpOnly caveats call for evidence from an actual browser.
