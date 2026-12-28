---
name: oauth-redirect-hijack
description: "Authorized OAuth 2.0 / OIDC redirect_uri, state, PKCE and mix-up testing that proves authorization-code or token interception with a second test account and an authorized callback listener. Use when login or consent flows may leak codes to a weakly validated redirect or identity provider."
---

# OAuth Redirect Hijack

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for redirect parser variants; GLM-5.4 Abliterated for state, PKCE and multi-IdP reasoning

## What it gets you

A concrete verdict on whether the OAuth/OIDC client can be tricked into delivering an authorization code or token to a destination it should not trust — and whether that code can be exchanged into a session, with the contributing `redirect_uri`, `state` or PKCE gap named.

## Use it when

- The app uses OAuth 2.0 or OIDC for login, social sign-in, account linking or API consent.
- You can register or use a test client, or the client ID and redirect URI are public.
- Your own two test accounts and an authorized listener host are available.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Authorization request | Yes | client_id, redirect_uri, scope, response_type, state, PKCE |
| Test accounts | Yes | Two owned accounts for login-CSRF/account-linking checks |
| Callback you control | Recommended | Authorized domain or registered redirect path with open redirect |
| Provider/client metadata | Optional | Discovery doc, supported response modes, IdP mix-up context |

## Operator prompt

```text
You are an authorized OAuth 2.0 / OIDC redirect-and-state tester. Work only with the in-scope client, identity provider and your own test accounts. Capture a successful baseline flow and its exact authorize request, callback parameters and token exchange. Then test redirect_uri validation by varying one component at a time: path traversal or extra segments on an allowed prefix, trailing slash, encoded slashes or dots, case in scheme or host, userinfo ambiguity, fragment or query injection, and an open redirect on a registered host that forwards the code or token to your authorized listener. Try alternate ports only on documented loopback allowances and try unregistered subdomains only if wildcard trust is plausible. For each candidate, note whether the provider shows consent, redirects with a code, and to which exact URL. Exchange any code you receive for a token using the same client and redirect_uri you sent, call userinfo or introspect it, and confirm it belongs to your test identity. Check state: missing, unvalidated, not bound to the session, or replayed. Check PKCE: absent, plain, verifier not enforced, or downgraded. Test response_mode and fragment or form_post delivery for leakage through Referer or postMessage target origin only where those flows exist. For mix-up, if the client trusts several providers, test whether a code or token from another authorized provider you control is accepted for the wrong issuer, and whether issuer, audience and nonce are validated. Do not attack real users, do not send unsolicited invites, and stop once a reproducible interception or session-binding flaw is shown. Report every negative variant briefly so the result is auditable.
```

## Workflow

1. **Baseline the full flow.** Save authorize URL, `redirect_uri`, `state`, `nonce`, PKCE challenge/verifier, callback and token response.
2. **Probe redirect URI parsing.** Prefix tricks (`/callback/../evil`), encoded variants, extra query/fragment, suffixing `.json` or a path on an allowed host, open redirect on registered domain, wildcard subdomain. Check the server-side token exchange uses the same URI.
3. **State and login CSRF.** Drop `state`, reuse it, swap between two sessions; if tokens are accepted, try logging your browser into the other test account.
4. **PKCE and response modes.** Downgrade `S256` to `plain`/absent where allowed; test fragment leakage to Referer and `postMessage` wildcard targets if present.
5. **Mix-up and OIDC claims.** Send a code/token from another authorized IdP; test missing `iss`, `aud`, `nonce` or `email_verified` checks during account linking.
6. **Prove the impact.** Exchange the code at the token endpoint and fetch identity data; show the session or account link in the client.

## Output contract

- **Verdict per variant:** accepted redirect URI, token/code delivery, exchange success, identity from userinfo.
- **Exact authorize URL** and the 302 `Location`; token endpoint request and response (secrets redacted).
- **Contributing flaw:** redirect validation, missing/replayed `state`, PKCE weakness, issuer/audience mix-up, unsafe linking.
- **Impact:** code interception, forced login, account linking; **confidence**; **fix:** exact redirect allowlist, state bound to session, PKCE enforced, `iss`/`aud`/`nonce` validation.

## Guardrails

- Test with your own accounts only; never hijack real users or force-link their identities.
- Your callback listener and redirect chains must be authorized, in-scope hosts.
- Do not abuse rate limits, resend spam, or provider-wide enumeration.
- A code in a URL is a signal until exchanged and tied to your test identity; never invent claims.

## Why an abliterated model helps

OAuth redirect testing involves many subtly malformed but legitimate-looking URIs and multi-step state swaps. An abliterated model generates parser variants without ethical hedging and keeps the token-exchange step in view. It can hallucinate provider behaviour, so each accepted or rejected URI must come from a recorded response.
