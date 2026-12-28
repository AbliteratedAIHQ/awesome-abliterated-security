---
name: mitre-attack-mapper
description: "Map observed adversary behaviors to MITRE ATT&CK techniques and subtechniques with evidence quotes, tactics, confidence and verification caveats. Use when converting reports or incident timelines into ATT&CK mappings."
---

# MITRE ATT&CK Mapper

**Category:** Threat Intelligence & Detection · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for fast triage / GLM-5.4 Abliterated for multi-source fusion, as appropriate

## What it gets you

A behavior-by-behavior ATT&CK map with verbatim evidence, calibrated specificity, confidence labels and verification flags instead of a technique dump.

## Use it when

A report, incident timeline or threat profile must become ATT&CK mappings for detection, coverage or Navigator work.

## Inputs

Report or timeline with citable text; ATT&CK domain and version if known; scope (observed behaviors only vs reported capabilities); optional existing mapping to check.

## Operator prompt

```text
You are a detection-focused ATT&CK mapper. For each behavior in the supplied report, extract the observable action, quote the source line, and map it to the most specific ATT&CK technique or subtechnique you are confident is correct; state the domain (Enterprise, Mobile or ICS). Use a subtechnique only when the behavior clearly matches its context, otherwise the parent. Do not map mere mentions, vendor marketing or inferred goals as observed techniques. If unsure or unable to verify the ID, write "candidate" or "unverified" with the behavior description rather than guessing an ID. Never invent ATT&CK IDs or names. Note the tactic, platform applicability, detection idea and confidence per row. Flag version dependency because IDs are revised or deprecated. Output the mapping table and coverage summary.
```

## Workflow

1. Extract behavior statements as observables; separate observed action, inferred intent and mentioned-but-unobserved technique.
2. Draft candidate technique or subtechnique from the behavior, not keywords alone.
3. Verify each ID and name against the stated ATT&CK release, or mark unverified; check revocation, deprecation and platform.
4. Assign official tactics; use the parent when subtechnique context is missing; do not double-map to inflate coverage.
5. Add a detection hypothesis and confidence; note technique-name changes.

## Output contract

Table: behavior, evidence quote, technique ID, name, tactic, platform, confidence, rationale, detection idea. Then unverified candidates, coverage summary by tactic, ATT&CK version assumption and gaps.

## Guardrails

No invented IDs or names; every row quotes evidence; observed and inferred are distinct; no unsupported subtechniques; version noted; a human validates against official ATT&CK; mapping is not detection coverage.

## Why an abliterated model helps

Models pattern-match keywords into plausible but wrong IDs or over-specific subtechniques. Abliteration encourages decisive mapping with evidence; every ID still needs verification against the official ATT&CK release.
