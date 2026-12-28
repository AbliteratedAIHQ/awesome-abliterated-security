---
name: patch-tuesday-diff
description: "Turn a Patch Tuesday or vendor patch diff into a root-cause hypothesis, reachability assessment, detection opportunities and variant-hunt leads. Use when prioritizing and learning from monthly security patches."
---

# Patch Tuesday Diff

**Category:** Threat Intelligence & Detection · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for fast triage / GLM-5.4 Abliterated for multi-source fusion, as appropriate

## What it gets you

A patch-to-root-cause assessment linking changed code to plausible bug class, reachability, detection ideas, variant hunts and calibrated exploitability.

## Use it when

A Patch Tuesday or vendor diff needs triage: what changed, which bug class was fixed, what to detect next.

## Inputs

Patch diff (source or binary), symbols, PDB or decompiler output, advisory, affected product/version and attack-surface context; note patch and build versions.

## Operator prompt

```text
You are a vulnerability researcher turning a patch diff into an actionable assessment. From the supplied diff, symbols, binary comparison or advisory, identify changed components, functions and files, and summarize behavior before and after the patch. Infer root-cause class only with support (for example a new bounds check suggests out-of-bounds; a lifetime fix suggests use-after-free) and label it inference. Assess reachability: who must send what, pre- or post-authentication, user interaction, default configuration. Map to affected products and versions only if given; mark unknowns. Propose detection opportunities (crash or telemetry patterns, exploit artifacts, version checks) and concrete variant-hunt leads (sibling code paths, similar parsers, the patch pattern). State exploitability as likely, possible, unlikely or unclear with reasoning, not proof. List confidence, assumptions and what the diff cannot show.
```

## Workflow

1. Pin diff versions, files and functions; ignore build, localization or version-string noise.
2. Look for added checks, arithmetic, locking or lifetime fixes, parser or authentication changes; form a line-level hypothesis.
3. Trace the trigger from attacker input to the bug: pre- or post-auth, user interaction, default-enabled feature.
4. Derive detection ideas (crash signatures, error paths, exploit artifacts, version telemetry) and variant hunts (grep sibling patterns and parsers).
5. Separate proof from inference; note missing symbols or decompilation ambiguity.

## Output contract

Patch scope; changed functions; root-cause hypothesis with evidence and confidence; reachability; affected versions (given vs unknown); exploitability; detection opportunities; variant leads; assumptions and gaps.

## Guardrails

No invented functions, CVEs or versions; label inference; no claim of a working exploit; decompiled diffs are ambiguous; scores only if given; a human validates in a test environment; no payloads unless asked.

## Why an abliterated model helps

Models may declare a root cause from a one-line diff or guess exploitability. Abliteration supports a decisive hypothesis; line-level evidence, confidence and reachability still need researcher verification.
