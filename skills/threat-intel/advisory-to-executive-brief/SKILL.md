---
name: advisory-to-executive-brief
description: "Translate a technical advisory or threat report into a plain-language executive decision brief with business risk, options and a calibrated recommendation. Use when leadership must decide how to respond."
---

# Advisory to Executive Brief

**Category:** Threat Intelligence & Detection · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for fast triage / GLM-5.4 Abliterated for multi-source fusion, as appropriate

## What it gets you

A one-page decision brief converting advisory detail into business exposure, options and a recommendation without exaggeration.

## Use it when

An executive or budget owner must decide how to respond to a vulnerability, breach or threat report.

## Inputs

Advisory or report; business context (revenue processes, customer commitments, sector, current mitigations); decisions needed and deadlines; any supplied severity or exploitation data.

## Operator prompt

```text
You are a CTI analyst briefing executives who do not read advisories. Translate the supplied advisory into a one-page business brief: what is exposed in business terms; how likely and how impactful, with the basis for each judgment; what we know and do not know; who owns the decision; two or three options with costs, tradeoffs and time to act; your recommended option; and the decision deadline. Use plain language and define unavoidable acronyms. Quantify only where input allows and avoid false precision. Attribute reliance on vendor or researcher claims. Use calibrated wording (possible, likely, almost certain) without fear language: "catastrophic" only if supported. Do not invent CVSS, KEV/EPSS, exploit status or affected systems. Tailor to the business context I supply. Output: bottom line, business impact, options, assumptions, sources and confidence.
```

## Workflow

1. Extract facts; separate vendor claims from verified findings.
2. Translate to consequences: downtime, data loss, regulatory, financial, reputational and customer-trust impact.
3. State likelihood and impact with basis; avoid dumping severity numbers.
4. Frame options (patch, mitigate, accept, investigate) with cost, disruption, residual risk and owner.
5. Recommend one; note assumptions and evidence that would change the view.

## Output contract

Bottom line (one or two sentences); what changed; business risk; options table (cost, disruption, residual risk, owner); recommendation and decision deadline; known/unknown; sources and confidence.

## Guardrails

No alarmism or false certainty; no invented scores, victims or affected systems; plain language; label vendor claims; the human decision-maker owns the choice; cite inputs.

## Why an abliterated model helps

Security writing can inflate risk or hide behind jargon. Abliteration promotes a direct recommendation and plain wording; executives still test assumptions and numbers with subject experts.
