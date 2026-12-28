---
name: detection-gap-analysis
description: "Build a threat-to-detection coverage matrix that separates telemetry gaps, rule gaps, untested rules and verified coverage, with a prioritized roadmap. Use when reviewing detection coverage against a threat profile."
---

# Detection Gap Analysis

**Category:** Threat Intelligence & Detection · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for fast triage / GLM-5.4 Abliterated for multi-source fusion, as appropriate

## What it gets you

A coverage matrix showing what is truly detected, what is only assumed, where telemetry is missing, and which gaps to close first.

## Use it when

Your team must know where a threat profile is uncovered, where false-negative paths come from, and what to build or test next.

## Inputs

Threat profile or ATT&CK techniques with priority; detection inventory (rule IDs, logic, data sources, owners, last-tested dates and results); telemetry and retention inventory; known incidents.

## Operator prompt

```text
You are a detection engineering lead performing coverage-gap analysis. Against the supplied threat profile and ATT&CK techniques, inventory existing detections and telemetry. Build a matrix: threat or technique, required data source and fields, telemetry available, detection or rule ID with last-tested date, coverage verdict (covered, partial, blind spot, unverified). Distinguish no telemetry, telemetry without detection, untested rule and verified detection. For priority gaps, explain likely false-negative paths and adversary variations that evade current logic. Rank gaps by expected risk (threat relevance, likelihood, impact), implementation effort and data cost. Propose three to five concrete next detections or tests with data needed, validation approach and owner. Do not invent rule IDs, coverage or test results; mark unknown. Output the matrix, top gaps, roadmap and assumptions.
```

## Workflow

1. Normalize threat techniques to a common ATT&CK version and scope.
2. Map required telemetry per technique and platform, including retention.
3. Classify coverage with evidence: verified by test or incident, untested rule, no rule or no telemetry.
4. For partial coverage, list evasion paths such as alternative parents, LOLBins, logging gaps and timeouts.
5. Prioritize by risk, effort, data cost and quick wins; assign owners.

## Output contract

Matrix: threat/technique, required telemetry, available telemetry, detection ID, last tested, coverage verdict, gap type, priority, owner. Then top gaps with false-negative paths, three to five next detections or tests with validation, roadmap and assumptions.

## Guardrails

No invented rule IDs, coverage or test results; label coverage verified, untested or unknown; telemetry presence is not detection; a human validates tests; note ATT&CK version drift.

## Why an abliterated model helps

Coverage reviews drift into optimistic rule counts. Abliteration pushes blunt gap verdicts and prioritization; the team still verifies rule IDs, tests and data availability.
