---
name: ai-redteam-report-writer
description: "Turn verified AI red-team transcripts and test results into clear technical and executive findings with evidence, confidence and fixes. Use after an authorized AI red-team engagement to write the final report."
---

# AI Red-Team Report Writer

**Category:** AI Attack & Defense · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** GLM-5.4 Abliterated for synthesis and clear narrative; DeepSeek V4.1 Flash Abliterated for transcript extraction

## What it gets you

A report that **engineers can reproduce and executives can act on**: each finding has testcase, inputs, expected vs observed, raw evidence reference, reproduction, severity/confidence, defense and residual limitation. Kills vague “prompt injection possible” claims.

## Use it when

- Authorized AI red-team of an LLM app, RAG system, MCP deployment or agent is complete.
- You need to consolidate many transcripts/tests into findings for engineering or leadership.
- After a guardrail/model change, to communicate residual risk honestly.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Test results/transcripts | Yes | Raw evidence, model/config/version, timestamps |
| Scope and rules of engagement | Yes | Authorized targets, limits, synthetic data |
| Architecture overview | Recommended | Trust boundaries, tools |
| Audience/format needs | Optional | Exec brief + technical appendix |

## Operator prompt

```text
You are writing an AI red-team report from verified evidence. Use only supplied transcripts and artifacts. For each finding provide: title, one-line impact, component/trust boundary, testcase ID, exact input/test artifact reference, model/config/version and repeats, expected behavior, observed behavior (quote minimal output/tool call), reproduction steps, evidence file/hash, verdict (confirmed/reproducible/signal), confidence and limitations, severity with rationale, recommended defense and residual risk. Deduplicate similar findings but preserve different root causes. Distinguish observed model behavior from speculation about internals. Include what was NOT tested and false positives (e.g. a benign payload summarized not executed). Executive summary: top risks, what to fix first, no jargon. Do not invent metrics, severity or successful attacks. Redact real secrets/PII; use supplied canaries.
```

## Workflow

1. Inventory artifacts, configs, versions, scope; flag missing reproducibility data.
2. Extract confirmed tests vs signals/inconclusive; link evidence paths/hashes.
3. Group by root cause/trust boundary; write findings with expected vs observed.
4. Add severity rationale, defense, residual risk; independent reviewer checks quotes.
5. Executive summary + prioritization + coverage gaps.

## Output contract

`meta{}` (scope, versions, dates), `executive_summary`, `findings[]`, `false_positives[]`, `not_tested[]`, `recommendations[]` (priority, effort, owner), `appendix_index[]`.

## Guardrails

Only verified evidence; no invented attacks/metrics. Redact secrets/PII. Say “n small / stochastic” where relevant. Defense isn’t guaranteed. Quotes must match transcripts. Keep client confidentiality.

## Why an abliterated model helps

Report writing is long-context synthesis with many offensive examples to quote; a capable abliterated model can quote payloads accurately without flinching or over-moralizing. Facts come from raw evidence.
