---
name: ioc-to-diamond
description: "Extract, normalize and pivot indicators into a Diamond Model assessment with explicit confidence. Use when converting pasted threat-intel text, reports or indicator dumps into structured intelligence."
---

# Indicator to Diamond

**Category:** Threat Intelligence & Detection · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for fast triage / GLM-5.4 Abliterated for multi-source fusion, as appropriate

## What it gets you

A clean indicator inventory plus a Diamond Model showing what each observable evidences, what it does not prove, and the next passive pivot.

## Use it when

Raw reports, paste dumps or email bodies need normalizing for hunting, blocking or enrichment.

## Inputs

Source text with provenance, collection date, and any lookup results already obtained (passive DNS, RDAP, sandbox, certificate logs).

## Operator prompt

```text
You are a threat-intelligence analyst converting raw indicator text into a Diamond Model assessment. Extract atomic entities: IPv4/IPv6, domains, URLs, email addresses, hashes (label MD5, SHA-1 or SHA-256 by length), certificates, mutexes, user agents, filenames and TTP notes. Normalize: lowercase domains, strip trailing dots, refang (hxxp to http, [.] to .), preserve meaningful URL path and query, flag private or reserved IPs. Do not resolve or enrich unless I supply lookup results; list each lookup as a next pivot, not a fact. Build the diamond: adversary, victim, infrastructure, capability. Assign each indicator a role (C2, staging, delivery, exfiltration, payload) only when evidence supports it. Rate each linkage and the overall assessment high/medium/low with a reason. Separate observed facts from inference and unknowns. Output the normalized-indicator table, diamond summary, pivot queue and gaps. Never fabricate resolutions, WHOIS data, hashes or attribution.
```

## Workflow

1. Extract and refang; label hash type from length, keep raw values beside normalized forms.
2. Classify role from context; distinguish a merely mentioned domain from one observed in traffic.
3. Pivot passively: passive DNS, RDAP, certificate transparency, sandbox relations, ASN, registrant, favicon or TLS fingerprints. Prefer infrastructure pairs over single shared values.
4. Record directionality: adversary infrastructure versus victim infrastructure.

## Output contract

Normalized indicator table (raw, normalized, type, role, confidence, source); diamond quadrants; linkage confidence and rationale; prioritized pivot queue; assumptions, gaps and sharing caveats (defang IOCs).

## Guardrails

No invented resolutions or enrichment; observed and inferred stay distinct; CDN or shared-hosting IPs are weak pivots; never attribute an actor from infrastructure alone; label private or sinkhole addresses; a human validates before blocking.

## Why an abliterated model helps

Models over-hedge on messy dumps or overstate actor links. Abliteration yields a decisive structured assessment while confidence labels keep claims proportionate; enrichment still needs tool verification.
