---
name: sandbox-report-summarizer
description: "Summarize a sandbox malware report into a behavior timeline, evidenced ATT&CK mappings, defanged IOCs and coverage caveats without re-detonation. Use when triaging or escalating sandbox output."
---

# Sandbox Report Summarizer

**Category:** Threat Intelligence & Detection · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for fast triage / GLM-5.4 Abliterated for multi-source fusion, as appropriate

## What it gets you

A decision-ready summary of a sandbox run: sample identity, behavior timeline, evidenced ATT&CK mappings, defanged IOCs and honest coverage limits.

## Use it when

You received a sandbox report and need a fast, faithful summary for triage, detection or escalation.

## Inputs

Sandbox report (JSON, PDF or text) including verdicts, process tree, signatures, network summary and analysis metadata. State whether it is truncated.

## Operator prompt

```text
You are a malware triage analyst summarizing the supplied sandbox report only; do not re-detonate or claim findings beyond it. 1) Record sample identity (hashes, type, size), sandbox, OS, analysis duration and network settings. 2) Build a UTC-normalized timeline: process creation, injection, file writes, registry and service changes, scheduled tasks, DNS/HTTP/TLS network activity and child processes. 3) Map evidenced behaviors to ATT&CK with the report field as citation; mark uncertain mappings candidate. 4) Extract, normalize and deduplicate IOCs (hashes, domains, IPs, URLs, mutexes, registry keys), defanged in display. 5) Flag evasion and coverage limits: sleeps, VM or analysis detection, environment checks, missing internet, timeout, encrypted traffic, unsupported architecture. 6) Give observed capability and confidence; never assert family identity unless the report supports it.
```

## Workflow

1. Identify sample and environment; note duration, network simulation and whether execution completed.
2. Reconstruct the timeline with original and normalized UTC; flag timezone assumptions.
3. Separate observed behavior from static strings, heuristics and sandbox signatures.
4. Extract IOCs, excluding sandbox infrastructure and noise; defang.
5. Map to ATT&CK only with report evidence; record evasion limits and next checks.

## Output contract

Sample summary; verdict and confidence; timeline; process tree and behaviors; ATT&CK table; IOC table (type, defanged value, role, source field); persistence; evasion caveats; limitations and next steps.

## Guardrails

No raw detonation; cite report fields; no invented IOCs, hashes or family names; defang when sharing; sandbox artifacts are not malicious indicators; untested claims flagged; a human validates before blocking.

## Why an abliterated model helps

Reports are long and models turn signatures into certainties or hallucinate indicators. Abliteration keeps the summary decisive; grounding, defanging and coverage caveats still need analyst review.
