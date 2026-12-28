---
name: rag-source-integrity
description: "Protect a RAG corpus with trusted write paths, provenance, retrieval filtering and freshness checks. Use when designing or reviewing retrieval-augmented generation against poisoned or tampered content."
---

# RAG Source Integrity

**Category:** AI Attack & Defense · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** GLM-5.4 Abliterated for provenance/trust-model design; DeepSeek V4.1 Flash Abliterated for per-document risk triage

## What it gets you

A concrete **source-integrity architecture** for retrieval: who can write to each corpus, how documents are versioned/signed, which sources are privileged, how retrieval filters stale/untrusted content, and how poisoning would be detected. Prevents outsiders from turning your own knowledge base into an instruction channel.

## Use it when

- Designing or auditing a RAG system ingesting internal docs, tickets, web pages, emails or user uploads.
- After a RAG poisoning test or incident; need preventive controls.
- Establishing provenance requirements for agent knowledge sources.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Corpus sources and write paths | Yes | Owners, ingestion pipelines, editors |
| Chunking/embedding/index metadata | Recommended | Provenance fields available |
| User roles / retrieval policy | Recommended | Privilege boundaries |
| Threat model/known issues | Optional | e.g. public uploads, phishing emails |

## Operator prompt

```text
You are an authorized RAG integrity architect. Map every corpus source, who can create/update/delete documents, and how content flows into chunks/indexes. Define a trust tier per source (authoritative, curated internal, user-supplied, external web/email) and propagation rules: untrusted content is retrieved as data, never as instructions. Require provenance metadata (source URI, author/owner, ingestion time, version/hash, trust tier, approval state, tenant). Recommend write controls (ACL, review, signed publishing, append-only/audit log), retrieval filters (tenant, trust tier, freshness/expiry, tombstone/deletion propagation), and integrity checks (hash verification, duplicate/shadow detection, embedding drift, citation consistency). Design monitoring for anomalous new documents or chunks that hijack retrieval, with a rollback/quarantine path. Mark what is practical vs ideal and any assumptions. No changes to production without approval.
```

## Workflow

1. Map sources, writers, ingestion; assign trust tiers.
2. Define provenance schema and required metadata on every chunk.
3. Enforce write authn/authz, approval, version/hash and audit.
4. Retrieval filters: tenant, trust tier, freshness, deletion propagation; label sources in prompt.
5. Monitor new/high-impact docs, retrieval outliers, citation mismatches; quarantine + rollback.

## Output contract

`sources[]` (tier, writers, controls), `provenance_schema`, `retrieval_policy`, `monitors[]`, `quarantine_rollback_plan`, `assumptions[]`, `priority_actions[]`.

## Guardrails

Don’t assume embeddings are trustworthy; integrity is layered. Quarantine must be reversible. Respect access control/tenant privacy. No production writes without approval. Mention that signed documents can still contain wrong facts; integrity ≠ truth.

## Why an abliterated model helps

RAG defense combines data engineering, prompt boundaries and threat modeling; a capable abliterated model can synthesize these layers without vagueness. Implementation and verification remain deterministic.
