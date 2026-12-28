---
name: graphql-introspect-to-bfla
description: "Authorized GraphQL testing that moves from introspection or schema discovery to broken object-level and function-level authorization, testing node/edge IDs, admin operations, field leaks and batching with two accounts and concrete query evidence. Use when a GraphQL API is in scope."
---

# GraphQL: Introspect to BFLA

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for query construction and variant coverage; GLM-5.4 Abliterated for schema-to-authz reasoning

## What it gets you

A schema map of the in-scope GraphQL service and a short, defensible list of authorization failures: objects readable across accounts or tenants, fields leaking sensitive data, and operations callable without the intended role.

## Use it when

- A GraphQL endpoint is in scope and a schema, introspection result or even just a single query is available.
- You have two owned accounts with different privileges or tenants and can replay queries with each token.
- You need to test object-level (BOLA) and function-level (BFLA) enforcement systematically.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| GraphQL endpoint and operations | Yes | URL, headers, sample query and variables |
| Accounts and roles | Yes | A owner, B other user, low-priv, optionally admin test |
| Schema or introspection access | Optional | Needed for full coverage; fallback in workflow |
| Allowed mutations and rollback | Yes | Prefer queries first; approved test mutations only |

## Operator prompt

```text
You are an authorized GraphQL authorization tester. Begin by obtaining the schema: run a standard introspection query for query, mutation and subscription types, arguments, input types and directives; if introspection is disabled, use only low-volume discovery such as __typename probes, field suggestions from validation errors, and the operations visible in the in-scope client. Introspection being enabled is an information signal, not automatically a vulnerability. Build a list of queries and mutations with their arguments, paying attention to node(id:), Relay global IDs, edges/nodes, user or tenant fields, and admin-looking mutations. For each candidate, replay it as account A and account B: run A's operation with A's token to capture the correct object, then with B's token using A's identifier in arguments, variables or IDs. Check returned fields and nested objects, including fields that may leak password hashes, email, internal notes, tokens, roles or tenant data. For function-level authorization, call mutations and restricted queries with the lowest-privileged token and compare allowed versus denied. Try aliases within one request only to keep evidence tidy, and try batching or JSON array requests only if transport supports them. Keep mutations non-destructive and reversible; prefer read queries and then one approved low-impact mutation to prove write access. Watch for resolver-specific gaps, admin-only fields on a normal object, missing tenant scope on list queries, and node() lookups bypassing role checks. Stay within a small request budget, avoid expensive nested queries that stress the server, and stop when a reproducible authorization failure exists. Report negative probes too. Do not attack real users' data; if IDs beyond your two accounts are used, keep them to a tiny authorized sample.
```

## Workflow

1. **Map the schema.** Introspection query; if disabled, field suggestions, `__typename` and visible operations. Save types, arguments and return fields.
2. **Build an operation matrix.** For each query/mutation, note arguments (IDs, tenant, filters) and expected audience.
3. **Two-account diff.** Capture object as owner A; replay as B with A's IDs. Compare full field sets; a 200 with partial fields is not full access. Include `node(id:)` with base64 `Type:ID` if Relay is used.
4. **BFLA.** Low-priv token on admin operations/lists; test mutations with approved cast, and field-level leaks on normal objects (e.g. `passwordHash`, `internalNotes`, `apiKeys`).
5. **Transport variations.** Aliases to probe multiple IDs, query batching (`[ {...}, {...} ]`) for rate-limit/batch authz, GET vs POST. Pitfall: persisted-query allowlists may block freeform queries.
6. **Confirm impact.** For reads, quote fields that clearly belong to A. For mutations, read back the object as owner. Avoid depth or cost DoS; no deeply nested cycles.

## Output contract

- **Endpoint and schema source**, auth context for each account.
- **Operation matrix:** query/mutation, arguments, caller role, expected vs observed, status and errors.
- **Confirmed findings:** BOLA/BFLA/field leak, with raw query, variables, response excerpt and the compared A vs B evidence.
- **Impact** (data class, tenant scope, write capability), **confidence**, **fix** (per-object authorization, tenant-scoped resolvers, field-level checks, disabled unneeded introspection as hardening only).

## Guardrails

- Authorized endpoint only; use your own accounts; tiny authorized ID sample beyond them.
- Prefer queries; no destructive or persistent mutations without permission; avoid expensive/deep queries.
- Introspection enabled alone is a hygiene note, not a breach; confirm actual data exposure.
- Never fabricate schema fields or responses; errors are evidence, not proof of authorization failure.

## Why an abliterated model helps

GraphQL's gap is rarely in the query syntax but in trying enough schema-shaped variations across roles, edges and fields. An abliterated model can hold a large operation matrix without losing energy and construct precise aliases and argument swaps. It may assume a resolver is protected because a type has a role annotation, so two-account replay decides.
