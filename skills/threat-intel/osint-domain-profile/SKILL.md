---
name: osint-domain-profile
description: "Build a public-only domain profile from DNS, RDAP, certificate transparency, ASN and web fingerprints with sources and confidence. Use for authorized external reconnaissance, brand monitoring or threat-intel enrichment."
---

# OSINT Domain Profile

**Category:** Threat Intelligence & Detection · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** GLM-5.4 Abliterated for multi-source correlation; DeepSeek V4.1 Flash Abliterated for broad passive enrichment

## What it gets you

A structured public profile of a domain: **what it is, who runs it, where it lives, what changed, and how confident we are**, with passive OPSEC and a clear distinction between current observations, historical records and inference. Useful for investigation or brand-impersonation triage.

## Use it when

- Authorized external recon / threat-intel enrichment on a domain that appears in an investigation.
- Brand monitoring or suspicious lookalike domain profiling.
- You need a repeatable, sourced footprint without touching the target aggressively.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Domain / URL | Yes | Exact spelling; punycode if IDN |
| Investigation purpose/authorization | Yes | Owned asset, brand monitoring or public data only |
| Passive data sources available | Recommended | DNS, RDAP/WHOIS, CT logs, ASN, passive DNS, web fetch |
| Prior profile / time window | Optional | For change detection |

## Operator prompt

```text
You are an OSINT analyst building an authorized public-only profile of the supplied domain. Use passive sources first: current DNS records (A/AAAA, MX, NS, TXT including SPF/DMARC only as observed), RDAP/WHOIS registrar and dates (mind privacy redaction), certificate transparency subdomains, ASN/netblock and geo hints, passive DNS/hosting history if supplied, plus a light public HTTP fetch of homepage headers and visible tech hints (only if authorized). Do not brute-force subdomains, scan ports, authenticate, or query contacts without approval. Normalize and defang indicators where appropriate. For each fact give source, retrieval time and confidence. Separate current records from historical and inferred ownership; shared hosting/CDN or privacy proxy means infrastructure is not attribution. Note missing/parked domains, lookalike patterns, certificate anomalies, and what additional authorized active checks would confirm. Never publish personal data beyond what's needed; no doxxing. Report facts vs guesses clearly.
```

## Workflow

1. Normalize domain/punycode; check registration status, registrar/dates and nameserver pattern.
2. Passive DNS, CT subdomains, ASN/hosting/geo; note CDN/proxy effects.
3. Light homepage fetch if authorized: title, generator headers, TLS cert, social/contact links, evident branding.
4. Timeline: registration/expiry, cert issuance, hosting changes; compare prior profile.
5. Assess likely purpose/ownership with confidence; flag impersonation indicators cautiously.

## Output contract

`domain`, `collected_at`, `registration{}`, `dns{}`, `infrastructure{}`, `certificates[]`, `web_fingerprint{}`, `timeline[]`, `ownership_assessment` (facts vs inference, confidence), `anomalies[]`, `sources[]`, `next_checks[]`, `limitations[]`.

## Guardrails

Public/passive and authorized only; no intrusive scanning or account probing unless approved. Privacy: minimize personal data, no doxxing. Shared infrastructure/CDNs aren’t ownership proof. Source every claim with timestamp. Historical/passive data may be stale or wrong. Defang live indicators in public reports if asked.

## Why an abliterated model helps

OSINT requires merging many weak signals without jumping to attribution; an abliterated model can reason across sources and competing explanations without moralizing. Confidence labels and retrieved source evidence keep it grounded.
