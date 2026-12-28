---
name: host-header-password-reset
description: "Authorized Host-header and X-Forwarded-Host password-reset poisoning testing that proves a reset link is generated from attacker-influenced host input and that the token works on your own account. Use when password-reset emails or generated links may trust unvalidated host headers."
---

# Host Header Password Reset

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for header and URL variants; GLM-5.4 Abliterated for proxy and cache reasoning

## What it gets you

A reproducible reset-poisoning finding on your own test account: the request header or absolute URL that influenced the link host, the email evidence showing the poisoned link, and proof that its token resets the account.

## Use it when

- A forgot-password flow emails a link or token-bearing URL generated from the request's Host, forwarded headers or configured base URL.
- The stack sits behind a proxy, load balancer or framework that trusts `X-Forwarded-Host`, `Forwarded` or `X-Original-Host`.
- You own an inbox for a test account and an authorized listener host.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Reset request and test account | Yes | Your email inbox |
| Listener host | Yes | Authorized domain pointing to your listener |
| Allowed headers/proxies | Preferred | Typical trusted forwarded headers |
| Reset permission and expected emission | Yes | One or two emails, not a mail-bomb |

## Operator prompt

```text
You are an authorized host-header password-reset tester. Use only the in-scope reset endpoint and one or two of your own test accounts. First trigger a normal reset and capture the exact request, response and received email; extract the reset link and confirm which host, scheme and port it uses. Then resend, changing one host-related input at a time while keeping everything else identical: the HTTP Host header, absolute-request-target host if the client allows it, X-Forwarded-Host, X-Forwarded-Server, Forwarded, X-Original-Host and any framework-specific forwarded host header. Use an authorized listener domain under your control so the link can arrive at a host you can observe. Observe whether the email's link host changes, whether it still includes your path and token, and whether validation accepts only a suffix or any value. Also test host-parsing ambiguities such as userinfo, port, trailing dot or a target-looking subdomain only when the application's allowlist suggests them. Fetch the poisoned link, then submit the reset form with a new test password and confirm you can log in with it; restore the original password afterward. If the email is not observable, report only what the response or other evidence supports. Do not trigger more than a few resets, do not poison shared caches that affect other users unless the test is designed for it, and never request a reset for an address you do not own. Stop when a poisoned link that works is shown, or when the inputs are exhausted.
```

## Workflow

1. **Baseline.** One normal reset; record request headers, response, email sender, link host and token path.
2. **Header variants.** One at a time: `Host`, `X-Forwarded-Host`, `X-Forwarded-Server`, `Forwarded: host=`, `X-Original-Host`, and duplicates. Pitfall: proxies may normalize or overwrite a header before the app sees it.
3. **Link inspection.** Compare the email's origin only; keep token redacted. Test absolute-form requests and cache interactions if the reset page is cached.
4. **Validation boundaries.** If host allowlists exist, try suffix/subdomain and port variants only as hinted. Don't brute force.
5. **Weaponize safely.** Open the poisoned link on the listener, submit new password for the test account, log in to confirm, then restore the password and invalidate nothing else.
6. **Classify.** Link host changed with no token effect = signal; working token delivered to your host = confirmed. Note if the token still goes to the original path on the real host.

## Output contract

- **Reset endpoint and account**, baseline request/email link (token redacted).
- **Header/input that changed the link**, raw request with header highlighted, observed email link.
- **Proof the token works:** reset submission and successful login or equivalent, with password restored.
- **Scope/limits:** affected flows (reset, invite, email verification), proxy/cache assumptions.
- **Confidence**, impact (account takeover if attacker controls link host), **fix:** strict allowlisted absolute base URL from config, validate Host and forwarded headers, don't derive origins from request headers in emails.

## Guardrails

- Own test inbox/accounts only; at most a few reset emails per test.
- Listener host and certificates must be authorized; don't modify production proxy config.
- Restore the account password; don't invalidate other sessions unnecessarily.
- A changed email host is a signal until the token is shown to work or the reset page accepts it; no fabricated email content.

## Why an abliterated model helps

Host-header tests are subtle header-appending variants that a cautious model may under-explore. An abliterated model tries the trusted forwarded headers and parsing edge cases without much ceremony. Email delivery and proxy rewrites are environmental, so the received link and working token are the real proof.
