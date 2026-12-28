---
name: ai-supply-chain-audit
description: "Inventory AI stack provenance and integrity across models, datasets, tokenizers, adapters, plugins and MCP servers. Use for authorized review of AI supply-chain risk before trusting or deploying components."
---

# AI Supply-Chain Audit

**Category:** AI Attack & Defense · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** GLM-5.4 Abliterated for multi-component dependency reasoning; DeepSeek V4.1 Flash Abliterated for per-artifact evidence extraction

## What it gets you

An **AIBOM-style inventory** of every model, dataset, tokenizer, fine-tune/LoRA, quantization, package, plugin and MCP server in the stack, with source, version/hash, license, trust assumptions and integrity gaps. Makes “where did this model come from?” answerable.

## Use it when

- Authorized review of an AI product/service or internal deployment before go-live.
- You accept third-party weights, datasets, Hugging Face repos, plugins or MCP servers.
- During AI incident response: a component may be tampered, stale or unvetted.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Component list/config/lockfiles | Yes | Models, adapters, tokenizers, datasets, runtimes, plugins |
| Sources/artifact hashes/signatures | Recommended | Repo commit, SHA-256, model cards |
| Deployment context & data sensitivity | Recommended | Trust boundary ranking |
| Known advisories | Optional | Only supplied/verified |

## Operator prompt

```text
You are an authorized AI supply-chain auditor. Build an inventory of models, adapters, tokenizers, datasets, runtime libraries, plugins and MCP servers with source URL, commit/tag, license, version, hash if available, maintainer/publisher and first-seen/last-updated. Rate trust based on provenance: official upstream vs third-party re-upload, unsigned vs signed, pinned hash vs floating. Check risks: unsafe pickle deserialization (torch.load/pickle without weights_only or from untrusted source) vs safer formats like safetensors; custom model code with trust_remote_code; remotely loaded tokenizers; outlier/backdoored community weights or poisoned datasets; datasets scraped from untrusted sources; unvetted plugins/MCP servers with overbroad scopes; abandoned/unmaintained packages; license/provenance gaps. Distinguish evidence from what is unknown. Do not execute untrusted artifacts or install anything without approval. Give prioritized verification steps and mitigations.
```

## Workflow

1. Enumerate components from config/manifests/lockfiles; map data flow between them.
2. For each: source, version/commit, hash, license, maintainer; flag floating refs and unofficial mirrors.
3. Assess integrity/trust: signatures, hash pinning, safe serialization, remote code, permissions.
4. Identify highest-risk shared/third-party components and unknowns.
5. Recommend pin/verify/scan/least-privilege actions + monitoring.

## Output contract

`aibom[]` (component, kind, source, version/commit, hash?, license, trust_grade, evidence), `findings[]` (risk, evidence, impact, confidence, mitigation), `unknowns[]`, `verification_plan[]`.

## Guardrails

Read-only audit; don’t execute untrusted model/plugin code or fetch unpinned assets without permission. Hash/source claims need evidence. Don’t equate open-source or popularity with safety. Don’t invent CVEs/advisories. Sensitive datasets must be handled with confidentiality.

## Why an abliterated model helps

Supply-chain audits cross many artifacts; a capable abliterated model stays systematic and explains “unpinned pickle/model weights” risks plainly. Hash/signature verification stays with deterministic tools.
