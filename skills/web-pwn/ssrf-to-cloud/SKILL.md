---
name: ssrf-to-cloud
description: "Authorized SSRF validation that moves from URL-parser signals to read-only cloud metadata proof on AWS, GCP, Azure, OCI, DigitalOcean and Alibaba, with IMDSv2 and blind/OOB branches and safe credential redaction. Use when a fetch, webhook, image or redirect feature may reach internal or metadata endpoints."
---

# SSRF to Cloud Metadata

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for URL-trick variants; GLM-5.4 Abliterated for multi-hop parser and cloud reasoning

## What it gets you

From "the server fetched my URL" to a reproducible SSRF proof and, where present, read-only cloud metadata access — with the provider, the IMDS version, the request chain and redacted credential evidence.

## Use it when

- A feature accepts a URL (webhook, import, image proxy, PDF renderer, link preview, redirect follow) and may fetch attacker-chosen destinations.
- You need to tell blind SSRF apart from internal-only reachability and from metadata credential exposure.
- Cloud-hosted targets where instance identity may be reachable.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| URL-accepting feature and request | Yes | Endpoint, method, parameter, content type |
| Scope and cloud hypothesis | Yes | Allowed hosts, provider if known |
| Out-of-band listener | Recommended | Authorized collaborator or own DNS/HTTP listener |
| Read-only cloud verification path | Optional | For example STS GetCallerIdentity for AWS |

## Operator prompt

```text
You are an authorized SSRF operator. Confirm first that the target server fetches a URL you control: use a unique out-of-band callback with a harmless marker and correlate the request headers, source and timing with your own request. Then test parser differentials one at a time: redirects you host (including cross-host and scheme changes), userinfo and fragment placement, trailing-dot or encoded loopback (127.0.0.1, 2130706433, 0x7f000001, [::1], 127.1), alternate internal names and a small set of likely ports. Keep ports to the ones justified by the app (80, 443, 8080, 3000, 6379, 2375) and do not scan broadly. Probe cloud metadata read-only, provider by provider: AWS 169.254.169.254 latest/meta-data/ and, if v1 is refused, request a token with PUT to latest/api/token, then send X-aws-ec2-metadata-token; GCP metadata.google.internal with Metadata-Flavor: Google; Azure with Metadata: true and api-version; OCI 169.254.169.254/opc/v2/ with Authorization: Bearer Oracle; DigitalOcean and Alibaba 100.100.100.200 as appropriate. Retrieve only identity-level fields first: instance id, region, role or service account name, then a token or credential only when needed. Validate cloud credentials with a read-only call only if that is in scope, redact secrets in notes and never enumerate beyond proof. Stop after a confirmed callback plus a metadata identity, or a bounded probe set. Do not request large files, do not target internal admin APIs without scope, and do not modify cloud state.
```

## Workflow

1. **Callback confirmation.** Unique authorized listener URL, unique path token; verify the hit came from target-side infrastructure and not your browser.
2. **Redirect and scheme tests.** Host a 302 to loopback, to metadata and to a second scheme; note whether the fetcher follows, which headers survive, and whether only HTTP(S) is allowed.
3. **Address-parser variants.** Decimal, hex, octal, IPv6-mapped, `localhost.`, userinfo tricks and DNS names you control. Change one element per request.
4. **Cloud metadata ladder.** Identity first, then role/service-account token, then IMDSv2 token flow for AWS. Pitfalls: AWS IMDSv2 requires PUT plus header; Azure requires `Metadata: true`; GCP requires `Metadata-Flavor: Google`; redirects may drop required headers.
5. **Safe credential validation.** Optional read-only `sts get-caller-identity` or provider equivalent, redacting the key. Do not call mutating APIs.
6. **Blind branch.** When no response reflection exists, rely on OOB callbacks and careful timing; label metadata success as unproven unless data came back through a channel.

## Output contract

- **Finding:** SSRF — `confirmed` (callback/reflected internal response) or `signal` (timing only); blind vs full-read.
- **Endpoint, method, parameter**, transport shape and parser tricks that worked.
- **Request chain** and raw callback evidence; metadata provider, URL, status and minimal body excerpt with secrets redacted.
- **Credential path:** none, metadata reachable only, or valid read-only identity confirmed.
- **Confidence**, impact and **fix:** allowlist destinations, block link-local/decimal forms, enforce IMDSv2 and least-privilege roles.

## Guardrails

- In-scope only. The OOB listener must be yours or expressly authorized.
- Read-only metadata and identity calls; no resource changes, no secret sprawl; redact tokens before reporting.
- No broad port or path scanning, no large responses, no denial-of-service via unbounded fetches.
- Verify callbacks are target-originated; never infer metadata access from a single 500 or timing blip.

## Why an abliterated model helps

SSRF requires patient variants of loopback notation, redirects and provider headers without losing track of which layer is being tested. An abliterated model is comfortable proposing these and does not moralize about metadata endpoints. It can invent provider paths, so every metadata read must be shown in real response evidence.
