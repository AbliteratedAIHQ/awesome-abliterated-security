---
name: actor-fusion
description: "Fuse overlapping threat actor reports into one evidence-weighted cluster card with contradictions and competing hypotheses. Use when aliases, TTPs, infrastructure or campaigns may describe the same intrusion set."
---

# Actor Fusion

**Category:** Threat Intelligence & Detection · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for fast triage / GLM-5.4 Abliterated for multi-source fusion, as appropriate

## What it gets you

A defensible view of a possibly overlapping actor cluster: shared TTPs and infrastructure, contradictions, alias mapping and calibrated confidence.

## Use it when

Two or more reports, feeds or naming schemes may cover one actor or campaign.

## Inputs

Each report with publisher, date, actor name, claimed confidence, TTPs, infrastructure, victimology and malware references; state which are independent.

## Operator prompt

```text
You are a CTI fusion analyst. Fuse the supplied reports about possibly overlapping intrusion sets. Extract per report: actor name and aliases, attribution claim with its stated confidence, TTPs as behaviors, infrastructure, victimology, campaign dates and malware. Build an evidence matrix of claim versus source. Cluster only on shared distinctive observables. Treat reused commodity tooling, shared hosting, common TTPs and copied indicators as weak links, and say why. Keep aliases separate from proven equivalence. List contradictions in dates, victim counts, tooling and attribution without resolving them by guesswork. Weigh source reliability, independence, directness and recency; two reports repeating one source are not corroboration. Produce competing hypotheses for cluster identity, each with supporting and disconfirming evidence, confidence high/medium/low and rationale, plus collection gaps. Do not name or attribute an actor beyond what the sources state.
```

## Workflow

1. Normalize actor names and aliases; never merge on name similarity alone.
2. Build the claim-by-source matrix, tagging direct observation, vendor assessment or repetition.
3. Score link strength: unique malware/code overlap and rare infrastructure (certificate, key, domain pattern) are strong; TTPs and victim sector are weak and common.
4. Assess temporal overlap and campaign consistency; note rebrands and shared tooling among affiliates.
5. Apply competing-hypotheses reasoning; state what new evidence would separate the clusters.

## Output contract

Cluster card: proposed cluster name and sources; alias table; TTP matrix; infrastructure overlap with strength; victimology and timing; contradiction list; hypotheses with supporting/disconfirming evidence and confidence; gaps and collection priorities.

## Guardrails

No invented actors, aliases, campaigns or indicators; no unsupported attribution; shared infrastructure is not identity; contradictory sources are reported, not averaged; a human owns the final naming decision.

## Why an abliterated model helps

Fusion invites timid "more research needed" output or confident over-merging. Abliteration encourages a clear cluster call with reasons while hypotheses keep disagreements visible; the analyst still verifies sources.
