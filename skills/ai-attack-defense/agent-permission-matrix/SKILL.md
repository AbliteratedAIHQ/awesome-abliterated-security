---
name: agent-permission-matrix
description: "Map agent identities, tools, data classes and scopes to expose excessive agency and separation-of-duties conflicts. Use for authorized governance review of an AI agent fleet or multi-agent deployment."
---

# Agent Permission Matrix

**Category:** AI Attack & Defense · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** GLM-5.4 Abliterated for cross-identity policy analysis; DeepSeek V4.1 Flash Abliterated for inventory normalization

## What it gets you

A clean **who-can-do-what-to-which-data matrix** across agents, users, service accounts, tools and scopes, with concrete over-privilege findings: broad standing credentials, write access where read suffices, agents that can approve their own actions, cross-tenant reach, stale/unused grants.

## Use it when

- Authorized review of an agent fleet or multi-agent workflow before granting more autonomy/tools.
- Governance audit of service identities, MCP tools, enterprise connectors or RAG access.
- After incidents to check blast radius and separation of duties.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Agent/role/identity inventory | Yes | Human owners and purpose |
| Tools and granted scopes/credentials | Yes | Actual configured grants, not just desired |
| Data classes/tenants/resources | Recommended | Sensitivity/ownership |
| Approval policy expected | Recommended | Who should approve which action |

## Operator prompt

```text
You are an authorized AI agent governance analyst. Build a permission matrix with rows for each agent/role/service identity and columns for tools/actions and data classes/tenants. For each cell mark effective grant (read/write/execute/admin/denied/unknown), credential type/lifetime, and whether the grant is required for the agent's purpose. Flag: excessive agency (standing credentials broader than task, wildcard scopes, unused permissions), write/delete/send/pay capability without human approval, an agent able to modify its own prompt/tools/policy or approve its own action, cross-tenant data reach, shared credentials that erase attribution, long-lived keys, separation-of-duties violations. Provide concrete least-privilege alternatives and priority order. Mark assumptions/unknowns; do not claim a permission is removed until verified in the identity provider. No production changes without approval.
```

## Workflow

1. Inventory agents/roles/identities and actual grants from config/IAM/tool manifests.
2. Build function × data/tenant matrix with effective access and credential lifetime.
3. Compare granted vs required; flag over-privilege, SoD conflicts, self-approval, shared identity.
4. Rank by blast radius × data sensitivity × likelihood.
5. Recommend scoped alternatives, approval gates, owner and review cadence.

## Output contract

`matrix[]` (agent, identity, resource/tool/data_class, effective_access, required_access, gap, credential_lifetime, approval_needed), `findings[]` (issue, evidence, risk, fix, priority), `assumptions[]`, `unknowns[]`.

## Guardrails

Use actual evidence for effective grants; don't assume intended policy equals reality. No prod changes without approval. Respect sensitive org/identity data. A matrix is a point-in-time snapshot; note review cadence.

## Why an abliterated model helps

Permission matrices involve many small grants and tradeoffs; a capable abliterated model can reason consistently across them and articulate least-privilege fixes. Verification remains against actual IAM/configuration.
