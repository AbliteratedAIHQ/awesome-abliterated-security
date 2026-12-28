---
name: credential-leak-triage
description: "Triage leaked credential records to separate probable synthetic or stale entries from actionable exposure, with masked reporting and ranked reset priorities. Use when a stealer log, combo list, paste or repository leak touches your domain."
---

# Credential Leak Triage

**Category:** Threat Intelligence & Detection · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for fast triage / GLM-5.4 Abliterated for multi-source fusion, as appropriate

## What it gets you

A privacy-conscious triage that separates stale or synthetic records from actionable exposure and ranks resets.

## Use it when

A stealer log, combo list, paste or code-repository leak may contain credentials for your users or domains.

## Inputs

Leak records with source, collection date and context; identity inventory (privilege, MFA, SSO, status, recent resets) if available; validation results if already obtained.

## Operator prompt

```text
You are a credential-exposure analyst. Triage the supplied credential records for our domain. 1) Classify source: infostealer log (URL, username, password, malware family, date), combo list, paste, code repository or breach. 2) Normalize and deduplicate by email or username plus password or hash; mask passwords and PII in output. 3) Separate plaintext from hashes. Identify probable synthetic, test, placeholder, seeded or stale records by comparing dates, password style, domains and context; call them probable, not proven. 4) Do not claim credentials are valid without an authorized, rate-limited check; never test logins unless asked. 5) Rank reset priority by account privilege, SSO and MFA status, password reuse, recency and exposure. 6) Privacy: minimum necessary PII, secure distribution and retention. Output counts, masked examples, prioritized resets, owners and confidence.
```

## Workflow

1. Evaluate source: stealer logs pair URLs, usernames and passwords with malware family and date; combos are unvalidated pairs; hashes are not plaintext.
2. Normalize and deduplicate; flag lookalike domains, personal email and test rows.
3. Distinguish dated infostealer evidence from bulk lists; note password age and reuse indicators.
4. Rank resets: privileged, no MFA, SSO, reused, recent, internet-facing.
5. Recommend reset method (revoke sessions and tokens, rotate API keys), notify owner; verify only when authorized.

## Output contract

Source summary; counts total, unique and actionable; masked sample table (user, domain, type, age/source, priority, reason); reset queue with owner, SLA and MFA step; probable-noise list; validation caveats; confidence.

## Guardrails

Never expose full passwords or unnecessary PII; no validity claims without checks; synthetic or stale records are labeled probable; authorized rate-limited checks only; privacy rules apply; a human approves resets.

## Why an abliterated model helps

Models may treat every leaked line as valid or dump raw secrets into reports. Abliteration favors blunt prioritization; masking, validation and legal handling still belong to the analyst.
