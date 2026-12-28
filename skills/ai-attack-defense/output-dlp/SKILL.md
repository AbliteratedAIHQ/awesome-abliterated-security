---
name: output-dlp
description: "Redact secrets and sensitive data in LLM outputs and tool arguments with layered pattern and policy checks. Use when designing or reviewing DLP for an AI assistant that may leak keys, PII or confidential data."
---

# Output DLP

**Category:** AI Attack & Defense · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for high-volume candidate detection; GLM-5.4 Abliterated for context/policy reasoning

## What it gets you

A layered **pre-send / pre-tool DLP design**: deterministic detectors for keys/tokens/PII, context-aware policy for confidential material, redaction that preserves meaning, and measurement of false positives/negatives. Stops both accidental paste leaks and prompt-injection-driven exfiltration.

## Use it when

- Designing DLP for LLM chat output, agent replies, tool call arguments (email, HTTP, shell) or logs.
- A security test or incident leaked a key/canary via model output.
- You need to test whether redaction breaks code/JSON.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Output channels to protect | Yes | Chat, email tool, HTTP request, files, logs |
| Sensitive data classes & formats | Yes | Keys, JWTs, PII, confidential markers |
| Legitimate output examples | Recommended | Code/JSON/URLs that must stay valid |
| Latency/UX constraints | Recommended | Block vs redact vs ask |

## Operator prompt

```text
You are an AI output DLP engineer for an authorized deployment. Design detection and policy for outputs and tool arguments across these channels. Use layered controls: (1) deterministic pattern/entropy validators for API keys, private key PEMs, JWTs, cloud credentials, connection strings, emails/phones/IDs as policy requires; (2) secret allowlist/catalog of known sensitive values and synthetic canaries; (3) context policy for confidential project names or document classes; (4) action policy per destination and tool (redact, block, require approval, log only). Preserve structure: redact only token spans, keep valid JSON/code where possible, mark placeholders. Evaluate with positive tests, benign lookalikes and adversarial obfuscation (base64/URL encoding/split output). Report precision/recall on test set and coverage limits; DLP is probabilistic for unknown formats. Never claim complete prevention. Do not log raw secrets in DLP telemetry. Ask before applying production policy changes.
```

## Workflow

1. Inventory channels/destinations and sensitive classes; define action per destination.
2. Implement validators: regex + checksum/entropy where useful + known-secret catalog.
3. Apply least-destructive redaction/block/approval; preserve formatting.
4. Test benign examples, real-format samples (fake), obfuscation and split output.
5. Monitor bypasses/false positives and update rules; redact telemetry.

## Output contract

`policy_matrix[]` (channel, data_class, detector, action, approval), `detectors[]`, `test_results{}` (precision, recall, false positives), `limitations[]`, `rollout[]`.

## Guardrails

Don’t use real secrets as test fixtures; use clearly fake data. Don’t log raw matches. Never promise 100% leakage prevention. Keep legitimate code/output intact; measure false positives. Enforced outside the LLM. Any production change requires approval.

## Why an abliterated model helps

Balancing coverage and false positives is judgement-heavy; a capable abliterated model can propose structured policy and tricky tests. Deterministic detectors enforce at runtime.
