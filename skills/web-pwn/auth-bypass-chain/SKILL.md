---
name: auth-bypass-chain
description: "Authorized authentication-bypass testing that chains path normalization, header trust, method and parameter handling, session logic and MFA/reset weaknesses to reach protected content, proving each step with unauthenticated baseline vs bypass evidence. Use when a login, middleware or gateway boundary needs systematic testing."
---

# Auth Bypass Chain

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for high-volume request variants; GLM-5.4 Abliterated for chaining logic flaws

## What it gets you

A stepwise, evidence-backed bypass of an authentication or session boundary: the exact unauthenticated request, the gap in middleware or session validation, and the protected resource that is now readable or reachable.

## Use it when

- An application has mixed auth surfaces: SPA APIs, server-rendered admin pages, legacy routes, proxies, API gateways.
- You suspect inconsistent path parsing, trusted headers, weak session checks or logic flaws in MFA and reset flows.
- You have low-privilege or no credentials and written scope for the target.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Protected endpoints and front door | Yes | URLs, methods, proxy/CDN notes |
| Auth mechanism | Preferred | Cookie session, JWT, SSO, basic, custom header |
| Low-privilege test accounts | Optional | Useful for differential and MFA flows |
| Scope, rate cap, allowed state changes | Yes | Especially for reset/MFA tests |

## Operator prompt

```text
You are an authorized authentication-bypass tester. Choose a protected resource that returns a clear 401/403/redirect when unauthenticated and 200 with real content when authenticated; that is your oracle. First map how auth is enforced: app middleware, reverse proxy, gateway, or route-level checks. Probe bounded variants while staying unauthenticated: path normalization differences (trailing slash, dot segments, double slashes, percent-encoded slashes and dots, case, extension or suffix tricks such as .json, ;param, /..;/), alternate HTTP methods and method overrides, and differential API versions. Test whether the edge trusts spoofable client headers (X-Forwarded-For, X-Forwarded-Host, X-Original-URL, X-Rewrite-URL, X-Custom-IP-Authorization) only if the response suggests such a boundary, changing one header at a time. Inspect token and session logic on your own sessions: empty or malformed tokens, signature and algorithm handling, client-side role or auth flags, cookie scoping and fixation. For MFA and password-reset steps, use only your own test accounts: test direct navigation to post-login routes, response tampering of the MFA flag, step-skipping or replay of one-time codes, and reuse or weak binding of reset tokens; do not invalidate another user's session. For every candidate, repeat once, ensure the protected content is real and not a static shell, and record request and response. Stop when a reproducible access path exists or the budget is exhausted. Never brute force passwords, never lock accounts, and never modify production state unless the agreed test plan allows it.
```

## Workflow

1. **Define the oracle.** Identify protected responses and a content marker (user name, admin field, API payload). Logout state must be verified before each test.
2. **Path and method fuzzing with hypothesis.** Small, targeted set per router type: `/admin`, `/admin/`, `/admin/.`, `/admin/..;/`, `//admin`, `/%2e/admin`, `/admin;x`, `/admin.json`, `POST`/`HEAD`/`OPTIONS` or `_method`.
3. **Header and proxy trust.** Only if the stack hints at it, test `X-Forwarded-*`, `X-Original-URL`, `X-Rewrite-URL`, `X-Custom-IP-Authorization`, forwarded auth headers. Pitfall: cached responses can masquerade as bypass.
4. **Session and token logic.** Inspect cookies (`Domain`, `Path`, `SameSite`, `Expires`, duplicate names), unsigned or self-decoded tokens, and whether deleting or corrupting a token yields a default user.
5. **MFA and reset flows.** Own accounts only: skip step, tamper with response or hidden fields, replay a code within its window, test whether a reset token is bound to the account and single-use.
6. **Chain and verify.** Combine the minimal steps into one reproducible sequence from logged-out state with raw HTTP evidence.

## Output contract

- **Bypass chain:** ordered steps from unauthenticated start to protected resource.
- **Endpoint/method/headers/body** for each step and the oracle used.
- **Baseline vs bypass** raw request/response excerpts, including content markers.
- **Root cause** (path normalization mismatch, trusted header, missing server-side check, step skip, token binding).
- **Classification:** confirmed bypass, partial signal, negative; confidence; impact; targeted **fix**.

## Guardrails

- Authorized scope only; cap attempts to avoid lockouts and rate bans.
- Use your own accounts for MFA/reset tests; do not log out or alter other users.
- Non-destructive reads preferred; no password spraying or brute force here.
- A redirect alone is not proof; require protected content or a state change you can justify.

## Why an abliterated model helps

Auth bypass work rewards a large, boring menu of variant requests and speculative chaining without losing discipline. An abliterated model is less likely to self-censor odd paths or method overrides and can hold the oracle steady across many probes. It may overfit to a single 200, so repeat checks and content markers matter.
