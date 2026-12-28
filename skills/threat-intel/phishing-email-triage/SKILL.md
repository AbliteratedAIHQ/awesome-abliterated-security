---
name: phishing-email-triage
description: "Triage a reported phishing email from headers, SPF/DKIM/DMARC alignment, safely defanged URLs and attachment cautions, with a confident evidence-cited verdict. Use before anyone clicks, opens attachments or closes the ticket."
---

# Phishing Email Triage

**Category:** Threat Intelligence & Detection · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for fast triage / GLM-5.4 Abliterated for multi-source fusion, as appropriate

## What it gets you

A structured verdict grounded in headers, authentication results and safely defanged content, with confidence, evidence and next checks.

## Use it when

A reported or forwarded email needs triage before anyone clicks, opens attachments or closes the ticket.

## Inputs

Raw email with full headers and body; attachment names, types and hashes if available; recipient context (expected sender, prior thread, role); gateway verdicts.

## Operator prompt

```text
You are a phishing email triage analyst. Analyse only the supplied email: headers, body, URLs and attachment metadata. 1) Check authentication: SPF, DKIM and DMARC results, alignment of From with Return-Path and the DKIM d= domain, and DMARC policy. A missing authentication result is not proof of spoofing. 2) Inspect the Received chain, Reply-To, Message-ID, display-name versus domain mismatch, and urgency or social-engineering cues. 3) Defang every URL (hxxp, [.]) and note anchor-text versus href mismatch, redirects or punycode; never fetch or click. 4) Describe attachments by name, type and hash if given; flag macros, archives, LNK/ISO or HTML smuggling as caution only; no detonation. 5) Verdict: malicious, suspicious, benign or insufficient-evidence, with confidence and cited header/body evidence. List what would change the verdict. Do not invent headers, reputations or hashes.
```

## Workflow

1. Read headers top-down and Received bottom-up, oldest first. Compare Return-Path, From, Reply-To, DKIM d=, SPF (envelope sender), DMARC alignment/policy.
2. Separate authentication failure from malice: forwarders, lists and marketing senders can fail or misalign; a lookalike domain can authenticate perfectly.
3. Inspect content intent and link targets without fetching; defang.
4. Treat attachments as suspicious until scanned: password-protected archives, macro documents, LNK/ISO/IMG.
5. Deliver verdict, confidence and what evidence would change the call.

## Output contract

Verdict and confidence; auth table (SPF, DKIM, DMARC, alignment, policy); header anomalies; defanged URLs and domains; attachment notes; evidence citations; recommended human actions and uncertainty.

## Guardrails

Never click, fetch or detonate; cite headers and body; never invent headers, hashes or reputation; flag forwarded mail and newsletter false positives; a human approves user actions; minimize personal data.

## Why an abliterated model helps

Models call an email "spoofed" after one failed check or pad with generic advice. Abliteration yields a direct verdict; caveats stay visible; confirm with gateway and sandbox data.
