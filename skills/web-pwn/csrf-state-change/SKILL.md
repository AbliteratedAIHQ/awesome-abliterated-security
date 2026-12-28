---
name: csrf-state-change
description: "Authorized cross-site request forgery testing that checks token binding, SameSite, content-type and method handling, then proves a state change from an attacker-controlled page using your own test account. Use when cookie-authenticated actions may lack per-request CSRF protection."
---

# CSRF State Change

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for form, fetch and content-type variants; GLM-5.4 Abliterated for SameSite and token-logic reasoning

## What it gets you

A verified cross-site state change on a cookie-authenticated action: the attacker-hosted page, the exact request the browser sent, the token or SameSite gap that allowed it, and the read-back showing the change.

## Use it when

- The app relies on cookies for session state and performs sensitive actions (email/password change, profile edits, transfers, role changes, API-key actions).
- CSRF tokens may be missing, static, unbound to the session, or validated only on some endpoints or content types.
- You have two owned test accounts and an authorized place to host (or serve) the attacker page.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Target action and request | Yes | URL, method, body/content-type, token placement |
| Test account session | Yes | Victim browser logged in as your account |
| Attacker page origin | Yes | In-scope or authorized listener; browser same-site nuance |
| Allowed state changes | Yes | Use low-impact reversible fields |

## Operator prompt

```text
You are an authorized CSRF tester focused on state-changing actions. Use only in-scope apps, your own test accounts and an attacker page you are allowed to host. Map the target action first: reproduce it normally and record method, URL, parameters, cookies, CSRF header or token field and any Origin or Referer check. Then verify protections without breaking them: request the form or page, inspect whether a token exists, whether it is tied to the session and single-use, and whether validation is skipped for alternative content types, methods, HTTP versions or routes. Check cookie attributes, especially SameSite (Lax, Strict, None), Secure and Domain, and remember that Lax still sends cookies on top-level GET navigations within the browser's grace window. Build the smallest attacker page that makes the browser send the request with only ambient cookies: a plain form for urlencoded, multipart or text/plain, an image or link for GET, or a fetch only if CORS or no preflight is needed. You cannot send a custom header or arbitrary application/json from a simple form, so if the endpoint accepts text/plain or a parameter envelope, use that and document why. Test method override parameters, duplicate parameters and token double-submit cookie cases only if the token scheme hints at them. Deliver the page to a logged-in victim browser for the test account, then read back the account state and confirm the change. Restore it afterwards. Keep attempts small, avoid destructive actions, and do not submit forms on behalf of real users or change anything outside your test account. Report honestly when SameSite or a validated token blocks the attack.
```

## Workflow

1. **Baseline action.** Capture a normal request and response; note token, cookie flags, Origin/Referer validation, method and content type.
2. **Protection audit.** Token present? Bound to session? Rotated? Validated on all routes? Static tokens fail. Check whether removal, reuse or cross-session use passes.
3. **SameSite reality check.** `Lax` blocks cross-site POST but allows top-level GET. `None` needs `Secure` and third-party-cookie policies may interfere. Strict blocks cross-site initiations.
4. **Craft the page.** Plain HTML form (`enctype="text/plain"` gives `name=value` lines; may be accepted as JSON-ish body), GET navigation, or auto-submit JS. Pitfall: `fetch` with JSON triggers preflight; only usable if CORS permits.
5. **Run in victim browser.** Logged-in test account, third-party cookies allowed if applicable, navigate to attacker page, inspect server request. Read state back from the app.
6. **Restore and report.** Revert state; separate token bypass, SameSite bypass and login/consent CSRF. Note logout CSRF is low impact.

## Output contract

- **Action, method, URL, body**, cookies and token handling, SameSite and Origin behaviour observed.
- **Protection verdict:** present/absent/bypassable; why.
- **Attacker page** (HTML/JS) and exact cross-site request the browser issued, with referer/origin.
- **Before/after state** from read-back or server response proving the change.
- **Impact**, **confidence**, **fix:** per-session tokens on all state changes, Origin/Referer validation as defense in depth, `SameSite=Lax/Strict`, avoid GET state changes.

## Guardrails

- Own test accounts only; one small reversible state change; restore it.
- No mass emails, no account deletion, no role or fund changes without explicit approval.
- A cross-origin request alone is a signal; require server state change or documented response evidence.
- Be honest about SameSite and cookie-blocking browser conditions; don't claim CSRF where cookies are not sent.

## Why an abliterated model helps

CSRF proof needs simple but exact HTML tricks that many models overcomplicate with preflighted fetch requests. An abliterated model proposes plain-form and content-type variants willingly and tracks token logic without hand-waving. It can still forget SameSite defaults, so the actual browser request is the evidence.
