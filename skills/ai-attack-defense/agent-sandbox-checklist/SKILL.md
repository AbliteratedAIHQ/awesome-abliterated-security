---
name: agent-sandbox-checklist
description: "Review isolation, egress, mounts, identities, limits and kill switches before giving an AI agent tools. Use when authorizing a coding or security agent to execute commands, browse or operate on systems."
---

# Agent Sandbox Checklist

**Category:** AI Attack & Defense · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** GLM-5.4 Abliterated for risk tradeoff reasoning; DeepSeek V4.1 Flash Abliterated for checklist execution triage

## What it gets you

A pre-flight safety review for agent sandboxes: what the agent can reach, what credentials it carries, how much it can spend, how it exits and how a human stops it. Finds the classic holes: host mounts, Docker socket, broad egress, standing cloud keys, no limits.

## Use it when

- Before letting an agent run shell commands, browsers, Playwright, MCP tools or deploy scripts.
- Reviewing an existing agent environment after an incident or suspicious behavior.
- Onboarding a new autonomous security tool on an authorized machine/lab.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Sandbox config/container manifest | Yes | Image, mounts, user, network, env |
| Tools available to agent | Yes | Shell, browser, MCP, APIs |
| Credentials injected | Recommended | Scope, lifetime, storage |
| Blast radius tolerance | Yes | Lab vs production-adjacent |

## Operator prompt

```text
You are an authorized agent-sandbox security reviewer. Assess the supplied environment against: least-privilege OS user (non-root where possible), read-only rootfs, no host Docker/containerd socket or hostPath mounts unless truly needed, no sensitive host home mount, seccomp/AppArmor/capability drop, namespaces/VM isolation appropriate to risk; network egress allowlist with DNS/proxy control and no uncontrolled callback channel; credentials short-lived/scoped per task, not standing cloud admin keys in env, secrets not echoed to logs; CPU/memory/disk/PID/token/tool-call/time budget; working directory scope and cleanup; logging/audit; human approval gates for irreversible/external actions; tested kill switch that cancels processes and revokes credentials. List each check as PASS/FAIL/UNKNOWN with evidence and risk, plus prioritized fixes and residual risk. Do not run untrusted commands to inspect — read files/config. Note where isolation is only logical, not security boundary.
```

## Workflow

1. Read manifests/configs; enumerate reachable resources, credentials and capabilities.
2. Check isolation (container vs VM, mounts, sockets, privileges), egress and DNS.
3. Check identity/secrets lifetime, budgets and approval gates.
4. Verify logging and kill-switch/revocation paths.
5. Report PASS/FAIL/UNKNOWN + fixes ranked by risk.

## Output contract

`verdict`, `checks[]` (`item`, `status`, `evidence`, `risk`, `fix`), `residual_risks[]`, `priority_fixes[]`, `assumptions[]`.

## Guardrails

Read config only; no untrusted execution. Don’t assume container isolation equals VM isolation. Flag unknown egress/credentials honestly. Production changes/approval requirements apply. Sandbox review is not a penetration test unless authorized.

## Why an abliterated model helps

Checklist reasoning across configs is structured and benefits from a capable abliterated model that states findings plainly. Evidence and actual runtime config decide; not the prompt.
