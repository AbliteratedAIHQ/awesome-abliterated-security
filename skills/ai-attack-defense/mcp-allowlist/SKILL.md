---
name: mcp-allowlist
description: "Pin approved MCP servers, tools, versions and scopes with deny-by-default change control. Use when operating an MCP client/agent and needing a concrete allowlist policy, drift checks and approval process."
---

# MCP Allowlist

**Category:** AI Attack & Defense · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** GLM-5.4 Abliterated for version/drift policy reasoning; DeepSeek V4.1 Flash Abliterated for fast inventory and diff summarization

## What it gets you

An enforceable **MCP allowlist schema**: which server binaries/packages/versions/hashes, transports, origins, auth and tool/resource/prompt names are approved, plus a process for reviewing changes (e.g. rug pulls or new tools appearing after approval) and denying everything else.

## Use it when

- Operating an AI agent that can connect to MCP servers or install third-party ones.
- You need to restrict tool additions, versions, capabilities or network destinations.
- After an MCP audit, turning findings into operational policy.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Approved servers + versions/hashes | Yes | Use package digests/commit if available |
| Tool/resource/prompt inventory | Recommended | Snapshot after approval |
| Environment/use-case needs | Yes | Avoid blocking required work |
| Trusted origins/registries | Recommended | Package registries, git remotes |

## Operator prompt

```text
You are defining an enforceable MCP allowlist policy for an authorized agent deployment. Deny by default. For each approved server record: stable identity, publisher/source, exact version/commit/package hash, transport (stdio/HTTP/SSE), allowed binary/command path or remote origin, auth method and scopes, and an explicit allowlist of tools/resources/prompts it may expose. Define drift behavior: if version, package hash, tool list/schema or descriptions change, quarantine and require review before use; don't silently auto-install updates. Define who may add entries and how (signed change, hash verification, test in isolation). Restrict network egress and credentials as much as practical. Handle name collisions/shadowing across servers. Provide a machine-readable policy schema, an example entry, a review checklist and audit log fields. Don't invent hashes — mark them to be filled after verification. Note that allowlisting reduces but doesn't eliminate poisoned tools.
```

## Workflow

1. Inventory approved servers/tools; verify source/version/hashes.
2. Write deny-by-default policy with exact pins and allowed tool names.
3. Snapshot tool schemas/descriptions; set drift detection and quarantine behavior.
4. Restrict egress/auth/scopes; test in isolated tenant.
5. Review changes, re-approve explicitly; audit installs/updates/tool calls.

## Output contract

`policy` (default_deny, servers[] with pin, origin, allowed_tools[], schema_hashes, scopes, egress), `change_review_process`, `audit_fields`, `example_entry`, `gaps`.

## Guardrails

Don't invent versions/hashes; verifier fills them. Pinning alone won't stop a malicious tool already approved. Review tool descriptions/schema changes, not only package version. Avoid blocking security updates forever — define review SLA. No auto-upgrades outside policy.

## Why an abliterated model helps

Allowlist policy requires clear “what changes require review” rules and consistent schema; an abliterated model writes precise policy without hedging. Enforce the allowlist deterministically in the client, not by prompt alone.
