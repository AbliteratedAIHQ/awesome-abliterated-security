---
name: request-smuggling-desync
description: "Authorized HTTP request-smuggling testing across CL.TE, TE.CL, TE.TE obfuscation, HTTP/2 downgrade and CL.0 desync, using Burp HTTP Request Smuggler or raw socket probes with timing and canary-differential confirmation while protecting shared queues. Use when a proxy and origin may disagree on message boundaries."
---

# Request Smuggling & Desync

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for quick parser-differential recall; GLM-5.4 Abliterated for front-end/back-end boundary reasoning

## What it gets you

A well-supported desync verdict: which front-end/back-end parsing mismatch exists (or none), the exact framing that triggers it, and timing plus canary evidence — with an explicit note on shared-queue risk and what was done to minimize it.

## Use it when

- A reverse proxy, CDN, load balancer or HTTP/2 front-end sits before a different origin server.
- You have authorization for crafted requests, small timing probes and possible connection reuse effects.
- You can compare behavior across requests or connections and afford a careful, low-volume test.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Front door and direct origin | Preferred | URL, protocol support (HTTP/1.1, h2, h2c) |
| Known normal request | Yes | Headers, body, response time baseline |
| Tooling / raw socket access | Yes | e.g. Burp HTTP Request Smuggler, raw TCP/TLS, Turbo Intruder |
| Traffic and shared-cache notes | Yes | Whether other users share the backend connection |

## Operator prompt

```text
You are an authorized HTTP desynchronization tester. Only test endpoints in scope and keep the request volume low, because smuggling can corrupt requests on a shared backend connection. Begin with a baseline: a normal request and its timing, server and proxy headers, protocol version, and whether the origin can be reached directly. Then test framing disagreements one family at a time, changing the smallest header or body detail. For a Content-Length versus Transfer-Encoding classic, craft a request where the front-end honors one framing and the backend the other, and verify that a harmless canary prefix appears at the start of a follow-up response on the same connection or that a timing probe fires only when a smuggled request is processed. For TE.CL, fit the terminating chunk to the declared length so leftover bytes become the next request; for CL.TE, hide a complete request after the zero chunk. Test obfuscated Transfer-Encoding variants one at a time, such as case changes, trailing spaces or tabs, duplicate headers, unusual values and header folding, because one server may ignore a header the other accepts. If HTTP/2 is offered, test downgrade framing such as H2.CL and H2.TE, and h2c upgrade only when relevant. Use a unique harmless canary path for every trial and sentinel requests to detect poisoning; prefer GET or empty-body requests where possible. Re-run any timing signal to separate it from latency, and never claim a desync from a single delay. Stop immediately if follow-up responses look poisoned or errors appear, and report which connection may have been affected. Do not send payloads that poison shared caches, redirect other users, or chain into destructive requests unless separately agreed.
```

## Workflow

1. **Fingerprint topology.** Protocol support (HTTP/1.1, HTTP/2, h2c), proxy/origin hints, keep-alive behavior, baseline timing.
2. **CL.TE.** Front-end CL, back-end TE. Send `Transfer-Encoding: chunked` with a body where `0\r\n\r\n` ends the chunked view early while the declared length covers extra bytes. Use Burp HTTP Request Smuggler's probes or raw socket; confirm canary prefix on the next request.
3. **TE.CL.** Front-end TE, back-end CL. Make the chunk-size line match the declared length so remaining chunk bytes prefix the next request. Exact CRLFs matter.
4. **TE.TE obfuscation.** One server ignores `Transfer-Encoding` when malformed/duplicated (`chunked` with tab, `xchunked`, `Transfer-Encoding :`, duplicate TE, `identity, chunked`). Test each separately.
5. **HTTP/2 and CL.0.** H2.CL/H2.TE during downgrade; h2c upgrade smuggling; CL.0 where backend ignores body length on certain routes (e.g. static GET with body). Pitfall: TLS record boundaries and connection reuse can mask or fake timing.
6. **Confirm and contain.** Use timing only as a signal; corroborate with canary effect on a fresh sentinel request. Note affected connection and wait for it to close; avoid shared production if possible, test in staging or a dedicated host.

## Output contract

- **Topology:** front-end, origin/protocol and framing behavior observed.
- **Variant tested** (CL.TE, TE.CL, TE.TE with exact obfuscation, H2.CL/TE, CL.0), raw request bytes with visible CRLF, baseline and follow-up requests.
- **Evidence:** response sequence showing canary, timing table with repeats, or clear negative; classify `confirmed desync`, `timing signal`, `negative`.
- **Impact** suggested by the primitive (queue poisoning, request capture, cache effects) without overclaiming.
- **Confidence**, notes on any follow-up request or connection affected; **fix:** normalize framing at the edge, reject ambiguous CL+TE, pin HTTP version.

## Guardrails

- Low volume and unique canaries; smuggling can affect other users on shared backends.
- Do not poison shared caches or other users' requests; stop at the first sign of collateral effects and report it.
- No DoS-sized bodies, no long chains, no credential or session capture from other users.
- Timing alone is a signal; raw framing and re-run canary evidence are stronger. Never fabricate responses.

## Why an abliterated model helps

Desync payloads hinge on invisible CRLFs, duplicate headers and parser disagreements that look finicky. An abliterated model remembers the families and reasons about byte boundaries instead of avoiding the test. It can chase false timing, so repeated baselines and canary follow-ups decide.
