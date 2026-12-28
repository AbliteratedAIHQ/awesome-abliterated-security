---
name: brand-impersonation-triage
description: "Assess lookalike domains for brand impersonation using DNS, certificate, registration and content evidence, with false-positive risks and a takedown evidence chain. Use when triaging suspicious domains, emails or certificates."
---

# Brand Impersonation Triage

**Category:** Threat Intelligence & Detection · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for fast triage / GLM-5.4 Abliterated for multi-source fusion, as appropriate

## What it gets you

A triage table of lookalike domains with evidence linking each to the brand, false-positive risk and a defensible monitor, block or takedown recommendation.

## Use it when

You are reviewing suspicious domains, certificates or emails for possible brand impersonation.

## Inputs

Official brand domains, names and logos; candidates; collected evidence (DNS, MX, certificates, RDAP, screenshots, page content) with timestamps and sources; enforcement options and registrar contacts.

## Operator prompt

```text
You are a brand-protection analyst triaging potential impersonation of our brand. Inputs: official domains and brand terms, plus candidate domains, DNS, certificates or screenshots. 1) Classify each candidate: typosquat, homoglyph or IDN (show punycode), TLD swap, combosquat, subdomain trick, hyphenation. 2) List only supplied evidence: DNS records, MX, ASN or hosting, RDAP/WHOIS creation date and registrant, CT-log certificates and SANs, passive DNS, page title, screenshot, asset hashes, login form. Mark facts not received as lookup needed. 3) Score impersonation likelihood from brand similarity, active suspicious content, mail capability, certificate use and domain age. 4) State false-positive risks: legitimate regional sites, resellers, parked typo domains, common words. 5) Recommend monitor, block or takedown with the evidence chain and next collection step. Cite each claim; never assert ownership without evidence.
```

## Workflow

1. Collate candidates across typosquatting, homoglyphs, TLD swaps, combosquats and subdomain deception.
2. Confirm current state from supplied evidence and record collection timestamps.
3. Build an evidence chain: brand mimicry plus credential capture or mail use plus infrastructure links; distinguish copycat from legitimate relationship.
4. Assess false positives: resellers, regional franchises, defensive registrations, parked domains.
5. Recommend monitor, blocklist, registrar abuse report or takedown; package evidence and the next step.

## Output contract

Candidate table: domain and punycode, class, DNS/MX, certificate, RDAP age, content evidence, score, false-positive risk, action. Then evidence chain per top candidate, lookup gaps, takedown evidence list and confidence.

## Guardrails

No invented lookups, certificates or WHOIS data; missing facts flagged; suspicion separated from ownership; false positives noted; no unauthorized contact or threats; a human approves takedown submissions.

## Why an abliterated model helps

Similar-looking names invite overconfident "malicious" labels. Abliteration gives a decisive score and recommendation; evidence lists and false-positive notes keep it defensible, and live lookups still need verification.
