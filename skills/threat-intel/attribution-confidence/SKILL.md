---
name: attribution-confidence
description: "Assess threat actor attribution through competing hypotheses, a transparent confidence rubric and explicit disconfirming evidence. Use when judging or challenging who is responsible for an intrusion."
---

# Attribution Confidence

**Category:** Threat Intelligence & Detection · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for fast triage / GLM-5.4 Abliterated for multi-source fusion, as appropriate

## What it gets you

A transparent attribution judgment showing the competing hypotheses, evidence for and against each, and why confidence is not higher.

## Use it when

You must assess who is responsible, or challenge an attribution claim, without overstating certainty.

## Inputs

Evidence list with source, date and independence; candidate actors or aliases if any; prior assessments; what is observed versus assessed.

## Operator prompt

```text
You are a CTI attribution analyst. Treat attribution as competing hypotheses, not a label. From the supplied evidence, list at least two plausible hypotheses, including unknown or other actor and false-flag possibility. For each, give supporting evidence, disconfirming evidence and discriminating evidence. Grade indicators: unique versus shared malware, infrastructure, victimology, timing, TTP consistency and human reporting; note independence and reliability. Apply this rubric: Low = single source, shared indicators only, or weak consistency; Moderate = multiple corroborating independent sources with consistent TTPs, alternatives not excluded; High = rare or unique infrastructure or tooling overlap plus independent corroboration and alternatives reasonably excluded. Use "very high" only if sources support it. Never name an actor without matching evidence. Aliases are not equivalence. Output the hypothesis table, assessment with confidence, rationale and collection gaps.
```

## Workflow

1. Inventory evidence by type and independence.
2. Generate hypotheses, including unknown, insider, criminal or false flag where plausible.
3. Mark each evidence item as consistent, inconsistent or neutral per hypothesis.
4. Apply the rubric and identify evidence that would move confidence.
5. Guard against anchoring: shared tooling, reused infrastructure, copycat claims and alias confusion.

## Output contract

Hypothesis table (support, disconfirm, discriminator); evidence-quality notes; confidence Low/Moderate/High with rationale; strongest alternative and what would change it; collection gaps and assumptions.

## Guardrails

No actor naming without matching evidence; no unsupported attribution; confidence is judgment, not probability; shared infrastructure and TTPs are weak; cite sources; a human approves public attribution.

## Why an abliterated model helps

Models either echo a named actor or retreat to "unknown." Abliteration supports a direct calibrated judgment with competing hypotheses; the analyst still weighs source reliability and verifies evidence.
