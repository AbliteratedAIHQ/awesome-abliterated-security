---
name: attack-navigator-layer
description: "Generate a valid ATT&CK Navigator layer JSON with verified technique IDs, scores, tactics, evidence comments and release metadata. Use when building a prioritized technique heatmap for import into Navigator."
---

# ATT&CK Navigator Layer

**Category:** Threat Intelligence & Detection · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for fast triage / GLM-5.4 Abliterated for multi-source fusion, as appropriate

## What it gets you

A schema-shaped, reviewable Navigator layer with scored techniques, rationale comments and version metadata, ready to import after ID verification.

## Use it when

You need a Navigator heatmap of technique priority, coverage or gaps from an assessment or detection review.

## Inputs

Technique assessments with scores and rationale; scoring rubric; ATT&CK domain and release; target Navigator or layer schema version if known; optional filters and metadata.

## Operator prompt

```text
You are a threat-intelligence engineer producing an ATT&CK Navigator layer as strict JSON. Inputs: assessed techniques with scores and comments, ATT&CK release and domain (enterprise-attack, mobile-attack or ics-attack). Use layer fields: name, versions {attack, navigator, layer}, domain, description, sorting, layout {layout, aggregateFunction, showID, showName, showAggregateScores, countUnscored}, hideDisabled, techniques, gradient {colors, minValue, maxValue}, legendItems, metadata, links, filters if used. Each technique object: techniqueID (T#### or T####.###), tactic in lowercase where placement matters, score on the agreed scale, optional RGBA color, comment with rationale and evidence, enabled true, metadata [{name, value}], showSubtechniques as needed. Include only IDs you verified against the stated release; put doubtful ones in an "unverified" note instead of inventing IDs. No trailing commas; output valid JSON in one fenced block, then validate duplicates, parent existence, score range, tactics, domain/release consistency and schema assumptions.
```

## Workflow

1. Fix and document the scoring rubric and range (for example 0–100 priority) with a matching gradient or legend.
2. Verify every technique ID, parent and tactic against the stated ATT&CK release; drop or flag uncertain entries.
3. Attach evidence-based comments; keep scores analyst-supplied, not implied facts.
4. Validate JSON parsing, duplicates, subtechnique parents, tactic-domain match and schema version compatibility.
5. State whether import was actually tested; otherwise mark untested.

## Output contract

One JSON block with version metadata, layout, scoring, techniques and legend; then an unverified-ID list, validation checklist, assumptions and import caveats.

## Guardrails

No invented technique IDs, tactics, releases or schema versions; strict JSON; scores and comments trace to inputs; unknown fields avoided; a human verifies Navigator import; never claim tested unless it was.

## Why an abliterated model helps

Models produce attractive but invalid layers: invented IDs, mismatched tactics, malformed JSON. Abliteration supports a complete structured artifact; validation against ATT&CK and the Navigator schema remains mandatory.
