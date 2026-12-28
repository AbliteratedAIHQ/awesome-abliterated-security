---
name: cors-credential-leak
description: "Authorized CORS misconfiguration testing that finds reflected or regex-bypassed origins, checks Allow-Credentials and preflight behavior, and proves cross-origin reading of authenticated data in a real browser using your own session. Use when APIs or apps set permissive CORS headers."
---

# CORS Credential Leak

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for origin-parsing bypass variants; GLM-5.4 Abliterated for browser credential and regex reasoning

## What it gets you

The gap between a permissive-looking `Access-Control-Allow-Origin` header and an actual cross-origin credential leak: which origin was accepted, whether credentials and preflight work, and a browser-verified read of your own authenticated data.

## Use it when

- An API reflects `Origin` into `Access-Control-Allow-Origin`, uses a broad regex/suffix or allows `null`/subdomains with credentials.
- Sensitive endpoints (profile, tokens, private JSON, GraphQL) may be readable from an attacker-controlled origin.
- You have your own session and an authorized origin to host the attacker page.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Target API endpoint(s) and session | Yes | Your own logged-in cookie or token |
| Authorized attacker origin | Yes | Domain you control, including subdomain setups |
| Cookie attributes | Preferred | SameSite, Secure, Domain, HttpOnly |
| Browser automation | Recommended | To honor preflight, cookies and SameSite |

## Operator prompt

```text
You are an authorized CORS credential-leak tester. Use only in-scope APIs, your own test session and an origin you are authorized to host. For each sensitive endpoint, first send a normal request with no Origin header and record the authenticated response. Then send an Origin header you control and inspect Access-Control-Allow-Origin, Access-Control-Allow-Credentials, Access-Control-Allow-Methods, Access-Control-Allow-Headers and Vary. Test deliberately chosen origins one at a time: the exact trusted origin as control, your own unrelated origin, a subdomain-like origin, the target name as a prefix or suffix, the target with a different port or scheme, a domain that begins with the target's name, and a null origin if a sandboxed iframe or data URL could produce it. Look for naive substring, startsWith or unanchored regex allowlists that accept attacker-shaped hosts. Remember that a wildcard ACAO does not allow credentials in browsers; credentialed reads need the exact reflected origin plus Allow-Credentials true. If the request needs a non-simple method or header, send a proper preflight and verify the response. Finally prove impact in a real browser from your authorized attacker page: fetch the endpoint with credentials included, read the JSON or text, and display or beacon the result to your listener. Confirm cookies were actually sent and allowed; SameSite equals Lax or Strict usually blocks cross-site cookie sending on fetch, and third-party cookie blocking in some browsers can interfere. Use your own session only, redact personal data, and stop when a credentialed read is shown or the origin matrix is exhausted. Do not target other users, do not run heavy preflight floods, and do not confuse a reflected header on a public endpoint with account data exposure.
```

## Workflow

1. **Baseline and oracle.** Authenticated request without `Origin`, note response fields that are clearly private. Capture cookie flags.
2. **Origin matrix.** Control trusted origin; unrelated origin; `target.com.evil.example`; `eviltarget.com`; subdomain variants; `null`; odd ports/schemes. Change one element at a time. Watch `Vary: Origin`.
3. **Credentials and preflight.** `Access-Control-Allow-Credentials: true` with exact origin. For non-simple requests/headers, `OPTIONS` with `Access-Control-Request-Method` and `-Headers`. Pitfall: `ACAO: *` with `ACAC: true` fails in browsers.
4. **Browser proof.** Attacker page on authorized origin: `fetch(url, {credentials:'include'})` then read body and beacon it. Check `SameSite=None; Secure` on session cookies; Lax/Strict block cross-site fetch cookies. If attacker is a same-site subdomain, even Lax may be sent.
5. **Assess data.** Only count sensitive response fields readable cross-origin; a public JSON endpoint is low impact.
6. **Report.** Include raw preflight/response headers and browser output.

## Output contract

- **Endpoint, method, attacker origin tested**, request headers and response CORS headers.
- **Accepted-origin proof**, why the allowlist matched incorrectly (substring, suffix, missing anchors, `null`, wildcard).
- **Credentialed browser read:** fetch code, cookies sent, response excerpt; or why not readable (SameSite/third-party blocking).
- **Impact** (data classes exposed, state-changing methods), **confidence**, **fix:** exact origin allowlist, escape regex, avoid `null`, `Vary: Origin`, restrict `Access-Control-Allow-Credentials`, avoid wildcard subdomains for private APIs.

## Guardrails

- Your own accounts and authorized attacker origins only; no victim data collection.
- Small number of origins/preflights; no floods or cache pollution.
- A reflected ACAO without `Allow-Credentials` and a real credential-bearing browser read is at most a signal.
- Respect browser cookie policy; report when SameSite or third-party blocking prevented proof.

## Why an abliterated model helps

CORS regex bypasses require thinking in slightly odd host strings, which a cautious model may under-generate. An abliterated model tries the prefix, suffix, subdomain and `null` variants freely. Browser credential rules are still the hard gate, so only a credentialed fetch read counts as proof.
