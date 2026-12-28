---
name: jwt-key-confusion
description: "Authorized JWT validation testing covering alg none, weak HMAC cracking, RS256-to-HS256 key confusion, kid path injection, and jku/x5u/jwk trust abuse, using your own tokens and proving acceptance through a protected endpoint. Use when an app relies on JWTs for sessions, APIs or SSO."
---

# JWT Key Confusion

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for token mutation variants; GLM-5.4 Abliterated for trust-chain analysis

## What it gets you

A clear verdict on whether the verifier can be made to accept a forged token: which header/claim manipulation worked, which key was trusted and how you proved access beyond signature acceptance.

## Use it when

- Sessions, API access or service-to-service calls use JWTs and you can capture your own token.
- The verifier's algorithm policy, key source, `kid`/`jku`/`x5u` handling or claim checks are unknown.
- Authorization covers token testing with your own low-privilege account.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Your own JWT(s) and protected endpoint | Yes | Token from a test account; replay endpoint |
| Public key or JWKS | Recommended | From JWKS endpoint or app config if in scope |
| JWT implementation hints | Optional | Language/framework, error text from `WWW-Authenticate` |
| Scope and token-lifetime notes | Yes | Avoid destroying active sessions |

## Operator prompt

```text
You are an authorized JWT validation tester. Use only tokens issued to your own test accounts and the agreed in-scope endpoints. Decode header and payload without trusting them; verify how the server actually uses each field. Establish a baseline: your valid token gets protected data, and a corrupted signature gets rejected. Then test one hypothesis at a time, preserving claims (sub, iss, aud, exp, nbf) unless the claim itself is the test. Algorithm confusion: try alg none variants (none, None, NONE, with empty signature) and record whether the server accepts them. If the token is RS256 or ES256 and a public key is available, try HS256 with the public key bytes used as the HMAC secret in its common encodings (PEM, DER and, only if evidence supports it, certificate or JWKS fragments), and keep claim types unchanged. Weak HMAC: attempt an offline dictionary or modest rule-based crack against your own token, report the recovered key and time, and if found forge a token for a claim you can justify testing. Header key-source abuse: probe kid for path traversal or injection into file/database lookups using benign existing files and a key you can predict, test embedded jwk, jku and x5u only if the server fetches or trusts them, using an authorized host you control. Also check claim enforcement: whether iss, aud, exp, nbf and token type are validated, and whether role or scope claims are taken from the token without server-side checks. For every candidate, confirm the endpoint accepts the forged token and returns protected content or performs an authorized read-only action. Stop after a reproducible forgery or when the candidate set is exhausted. Do not brute force real secrets, do not attack outside scope, and do not log out or overwrite other users' tokens.
```

## Workflow

1. **Decode and baseline.** Inspect `alg`, `kid`, `jku`, `x5u`, `jwk`, `typ`, claims and signature; replay valid vs corrupted token and capture status, body and `WWW-Authenticate`.
2. **`alg: none`.** Variants with the signature segment empty (trailing dot) or removed; keep payload claims valid. Pitfall: libraries reject `none` by default — acceptance is evidence, rejection is not.
3. **Weak HMAC.** Offline dictionary with `hashcat -m 16500` or John; report if recovered; do not call short keys weak without cracking them.
4. **RSA-to-HMAC confusion.** If a public key is exposed and the verifier is vulnerable, resign with HS256 using the key material in the right byte form. Pitfall: line-ending and PEM-vs-DER mismatches cause false negatives.
5. **Key-source headers.** `kid` traversal or injection, embedded `jwk`, remote `jku`/`x5u` with your authorized key. Only test when headers plausibly influence verification.
6. **Claim enforcement and proof.** Check `exp`/`nbf` with mild offsets, `aud`, `iss`, token type, role/scope escalation. Replay forged token on a protected endpoint; record the real response.

## Output contract

- **Verdict** per technique: accepted, rejected, not applicable with observed evidence.
- **Original vs forged header/payload/signature**, algorithm and key handling used.
- **Protected endpoint response** with content marker proving acceptance.
- **Root cause:** missing algorithm pinning, weak secret, unvalidated UUID/URL headers, ignored claims.
- **Confidence**, impact (what an attacker with a token can do) and **fix:** pin algorithms, use strong secrets/keys, validate claims and allowlisted key sources.

## Guardrails

- Test only your own tokens; avoid invalidating sessions or issuing tokens for other real users.
- Offline cracking only on tokens you obtained in scope; modest wordlists.
- Absence of a `WWW-Authenticate` clue is not proof; never invent key material.
- A 200 with an error body is not acceptance; require protected content or a justified action.

## Why an abliterated model helps

JWT testing is full of odd-looking tokens (`alg: none`, PEM-as-HMAC) where cautious models hesitate or declare "not exploitable" too early. An abliterated model explores the variant space freely while keeping claims stable. It still needs endpoint evidence because libraries differ in subtle, version-specific ways.
