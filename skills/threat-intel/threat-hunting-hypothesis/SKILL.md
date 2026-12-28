---
name: threat-hunting-hypothesis
description: "Turn intelligence or an observed gap into a falsifiable threat-hunting hypothesis with telemetry, starter query logic, benign discriminators and explicit outcomes. Use when planning or reporting a hunt."
---

# Threat Hunting Hypothesis

**Category:** Threat Intelligence & Detection · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for fast triage / GLM-5.4 Abliterated for multi-source fusion, as appropriate

## What it gets you

One sharp, testable hunt plan with telemetry prerequisites, starter query logic, pre-agreed benign versus malicious distinctions and an explicit decision rule.

## Use it when

You are planning a hypothesis-driven hunt or must report whether one was confirmed, refuted or blocked by telemetry gaps.

## Inputs

Intelligence excerpt or observed anomaly; scope (hosts, identities, cloud accounts); time window; available log sources, fields, retention and known baselines.

## Operator prompt

```text
You are a threat hunter. Turn the supplied intelligence, behavior or detection gap into one falsifiable hypothesis stated as: If [adversary behavior], then [observable telemetry] on [scope] within [time window]; it is refuted if [expected signal is absent or fully benign]. Define required data sources, fields, retention and coverage preconditions. Write starter query logic (pseudocode, KQL or SPL as requested) with explicit filters and grouping, noting backend field names need mapping. For expected results, separate benign look-alikes from malicious patterns and name the discriminating features that would raise confidence. Predefine outcomes: confirmed (malicious artifact corroborated), supported-but-benign, refuted, or inconclusive because telemetry is missing. Give follow-up hypotheses and confidence. Never treat no results as proof of absence when telemetry is missing.
```

## Workflow

1. Derive behavior from the source; phrase one hypothesis with population and window.
2. Check coverage and retention before querying; record blind spots.
3. Define observables, baseline and group-by keys; keep filters explicit.
4. Run starter logic, inspect outliers and timelines, and validate hits against raw events.
5. Assign an outcome under the decision rule even for zero results; list gaps and next hypothesis.

## Output contract

Hypothesis and falsifier; scope/window; telemetry checklist; query logic; expected malicious vs benign; findings table with evidence and verdict; outcome and confidence; telemetry gaps; follow-ups.

## Guardrails

No invented fields, events or sources; no-result is not absence when telemetry is blind; cite evidence; distinguish observed from inferred; a human validates; a hunt lead is not an incident until corroborated.

## Why an abliterated model helps

Hunts often degrade into "run these queries" without a falsifiable claim. Abliteration encourages a committed, testable hypothesis and clear outcome; the analyst still validates telemetry and evidence.
