---
name: cache-poisoning-web
description: "Authorized web cache poisoning and cache deception testing: identify cache oracles, find unkeyed headers and parameters that reflect into responses, and prove a poisoned cached response on a fresh request with a unique cache-buster and safe cleanup. Use when a CDN or reverse-proxy cache fronts a dynamic app."
---

# Web Cache Poisoning

**Category:** Augmented Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for unkeyed-input candidate generation; GLM-5.4 Abliterated for cache-key and normalization analysis

## What it gets you

A reproducible cache-poisoning primitive (or a cache-deception finding): the unkeyed input, the reflection context, the cache HIT evidence and the exact fresh request that receives the poisoned but harmless marker.

## Use it when

- A CDN, reverse proxy or framework cache (Cloudflare, Fastly, Akamai, Varnish, Nginx, CloudFront) serves dynamic pages or API responses.
- You suspect headers such as forwarded host, original URL or scheme, or parameters/cookies, are not part of the cache key but are reflected or used for redirects.
- You can send a cache-buster and afford a limited, clean test without hurting real users.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Target URL(s) and cache behavior | Yes | Dynamic HTML pages, redirects, JSON, static-looking routes |
| Cache-buster strategy | Yes | A keyed query or path parameter unique per trial |
| Unkeyed candidate list | Yes | Headers, cookies, query, fat GET bodies |
| Cleanup and traffic notes | Yes | TTL, purge access, whether users share the cache |

## Operator prompt

```text
You are an authorized web cache poisoning tester. Only test in-scope hosts and keep each experiment isolated so real users are not harmed. First identify a cache oracle: request the same URL twice and look for confidence signals such as Age, X-Cache, CF-Cache-Status, X-Cache-Status, varying timing or response bytes, and note the cache TTL. Choose a unique keyed cache-buster per trial so the entry you poison is yours alone. Then look for inputs that change the response without changing the cache key: send one candidate header at a time, such as X-Forwarded-Host, X-Host, X-Forwarded-Server, X-Original-URL, X-Rewrite-URL, Forwarded, X-Forwarded-Proto, X-Forwarded-Scheme, X-Forwarded-Port or X-Forwarded-Prefix, and a unique harmless marker as the value. Check whether the marker appears in an absolute link, canonical tag, redirect Location, script source, meta refresh or reflected text. Also test unkeyed query parameters, cookies, fat GET bodies, method overrides and parameter cloaking only where the app or cache suggests they matter. For cache deception, request authenticated pages with static-looking suffix or path confusion and see whether their body is then served to a fresh unauthenticated request. When a candidate reflects, confirm poisoning by first getting a MISS with your marker request, then requesting the same cache-busted URL again WITHOUT the header and verifying the marker persists on a HIT. Re-check a clean control URL. Use a benign marker, never malicious script or a redirect to an untrusted domain, unless that exact payload is approved. Purge or wait out TTL where possible and record the cache-buster. Stop once a confirmed poisoned response is shown or the candidate list is bounded.
```

## Workflow

1. **Cache oracle and baseline.** Cacheable dynamic page, `Age`, `X-Cache`, `CF-Cache-Status: HIT/MISS`. Choose keyed cache-buster (e.g. `?cb=unique`) so each trial is isolated.
2. **Unkeyed candidate headers.** Add one at a time with a unique marker: `X-Forwarded-Host`, `X-Host`, `X-Forwarded-Server`, `X-Original-URL`, `X-Rewrite-URL`, `Forwarded`, `X-Forwarded-Proto`, `X-Forwarded-Scheme`, `X-Forwarded-Port`, `X-Forwarded-Prefix`. Watch reflection in HTML, canonical links, redirects, JSON.
3. **Other unkeyed inputs.** Unused query parameters reflected by the app, cookies the cache ignores, fat GET body params, method override. Pitfall: caches may normalize encoding or ignore headers on some routes.
4. **Prove cacheability.** Request with marker → MISS; request same URL without poison input → HIT with marker; then request a control URL unchanged. If response is never cached or marker only appears with header, it's reflection, not poisoning.
5. **Cache deception.** Authenticated dynamic path with static suffix (`.css`, `.js`, `.png`, `;`, encoded delimiters) fetched with victim session, then fetched unauthenticated. Confirm the cached body contains private data; use your own account only.
6. **Cleanup.** Use short TTL/cache-buster, purge if allowed; avoid poisoning shared page for other users. Report any entry left behind.

## Output contract

- **Target URL, cache layer/TTL**, cache-buster used, oracle headers.
- **Unkeyed input and payload**, reflection context; raw poison request and response, then fresh request showing persisted marker on HIT.
- **Poisoning vs deception classification**, affected routes/users, cache key gap.
- **Impact** (XSS, redirect, host/scheme injection, private data exposure), **confidence**.
- **Cleanup status**; **fix:** include rendering inputs in cache key or normalize, strip untrusted headers at edge, `Vary` where correct, avoid caching authenticated pages, strict route matching.

## Guardrails

- Use harmless markers and unique cache-busters; never deface shared cache or redirect real users without approval.
- Only your own authenticated sessions for deception; redact private data from evidence.
- Prefer short TTL or purge access; record any entry you could not remove.
- Reflection alone is not cache poisoning; require HIT persistence without the poison input.

## Why an abliterated model helps

Cache poisoning is a hunt across many headers and subtle key gaps that ordinary testing overlooks. An abliterated model will propose a broad set of unkeyed inputs without reservation and keep the cache oracle straight. It can be overconfident about a header being unkeyed, so the no-header replay on a HIT is the arbiter.
