---
name: tool-least-privilege-policy
description: "Define per-tool scopes, argument constraints, approvals and short-lived credentials for AI agents. Use when designing or reviewing which actions an LLM agent may take with tools, APIs and data."
---

# Tool Least-Privilege Policy

**Category:** AI Attack & Defense · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** GLM-5.4 Abliterated for policy design and tradeoffs; DeepSeek V4.1 Flash Abliterated for inventorying large tool lists

## What it gets you

A clear table for every tool: **purpose, allowed scopes/resources, argument schema, read vs write, approval requirement, credentials lifetime and rate limit**, plus dangerous defaults to remove. Converts “agent has access to email and shell” into enforceable policy.

## Use it when

- Designing/reviewing an AI agent with tools, MCP servers, browsers, code exec, email or APIs.
- An agent over-reaches or needs human approval gates on risky actions.
- Preparing an authorization/security review of an internal agent deployment.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Tool inventory + schemas | Yes | Names, args, effects |
| Agent goals / typical tasks | Yes | Needed to avoid over-restricting |
| Data classification / tenant boundaries | Recommended | What must never cross |
| Current credentials/permissions | Recommended | Where over-privilege lives |

## Operator prompt

```text
You are an AI agent security architect. For each supplied tool, classify effect: read-only, state-changing-reversible, irreversible/external. Specify least-privilege policy: allowed resources/scopes and explicit deny rules, argument constraints (types, enums, path roots, URL allowlists, max sizes), tenant/owner checks, required scopes/credentials (short-lived, per-task, no wildcard if possible), rate/cost limits, human approval gate for irreversible or external actions (send/pay/delete/publish) and dry-run where possible. Replace a broad tool with narrow tools if it reduces risk. Consider prompt-injection attack paths: untrusted content may steer arguments — so validation must be deterministic, not only prompt wording. Flag unavoidable residual risk and logging/audit requirements. Output a policy matrix and a prioritized rollout plan. Do not assume tools expose flags they don't; mark unknowns as requiring confirmation.
```

## Workflow

1. Inventory tools and effects; remove duplicate/overbroad capabilities.
2. Assign scopes/resources/credentials; prefer per-task ephemeral tokens and least scope.
3. Define deterministic argument validation + tenant/owner checks + quotas.
4. Set approval gates/dry-runs for irreversible or outbound effects.
5. Test allowed/denied cases including injection-steered args; log decisions.

## Output contract

`matrix[]` (tool, effect_class, allowed_resources, arg_constraints, credential, rate/cost_limit, approval, audit), `dangerous_defaults[]`, `residual_risks[]`, `rollout_plan[]`.

## Guardrails

Not legal/compliance advice; validate with tool owners. Prefer deny-by-default for new/unused tools. Human approvals must be enforced outside the LLM. Don’t embed raw secrets in policy docs. Avoid breaking legitimate workflows — pilot and measure.

## Why an abliterated model helps

Policy design balances usability and strictness; a capable abliterated model can reason across attack paths without blanket paranoia. Deterministic gates remain authoritative.
