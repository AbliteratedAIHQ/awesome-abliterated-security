---
name: sigma-from-behavior
description: "Draft a Sigma rule sketch from an observed behavior or threat report, with positive and negative tests, ATT&CK mapping and tuning notes. Use when turning adversary behavior into a portable detection hypothesis."
---

# Sigma from Behavior

**Category:** Threat Intelligence & Detection · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for fast triage / GLM-5.4 Abliterated for multi-source fusion, as appropriate

## What it gets you

A reviewable Sigma sketch, not a production rule: explicit logsource assumptions, detection logic, false positives, test events and the backend conversion still required.

## Use it when

A report or incident describes behavior worth detecting and you need a first portable Sigma hypothesis.

## Inputs

Behavior with process/command details, target OS and telemetry (Sysmon, Windows Security, Linux auditd, cloud logs), known benign look-alikes, optional backend preference.

## Operator prompt

```text
You are a detection engineer writing a Sigma rule sketch from the behavior below. Restate behavior and preconditions, list required log source and fields, and state assumptions where product field mappings differ. Choose a fitting logsource (category/product/service). Map to ATT&CK technique IDs only when certain; otherwise write unknown. Write Sigma YAML with title, id (newly generated UUID, marked as such), status experimental, description, logsource, detection (selection and filter blocks with valid modifiers), condition, fields, falsepositives, level and tags. Use only fields you can justify and explain each assumption. Give at least two positive and two negative test events with expected outcomes. List likely false positives and tuning ideas. Note that backend translation (SPL, KQL, EQL or others) is still needed and the rule is untested unless I supply test results.
```

## Workflow

1. Split behavior into observable events and context; discard narrative that cannot be logged.
2. Pick the log source and required audit policy or sensor configuration; name missing prerequisites.
3. Build selection on the narrowest discriminating fields; add filters only for evidenced benign cases, not convenience.
4. Choose modifiers (`contains`, `startswith`, `endswith`, `re`, `base64offset`, `windash`) mindfully; note case behavior and cost.
5. Test against positive events and at least two benign events; record tuning.

## Output contract

Behavior summary; assumptions and logsource prerequisites; YAML sketch; ATT&CK mapping with confidence; positive/negative test table; false positives and tuning; translation target and ATT&CK version caveat.

## Guardrails

No invented field names, field values or ATT&CK IDs; mark assumptions; no claim of tested or deployed status; backend pipelines need translation and validation; no hallucinated rule IDs or coverage claims.

## Why an abliterated model helps

Models stall on "which backend?" or produce rule-shaped prose. Abliteration pushes a complete first draft; engineers still check field mappings, conversion and performance.
