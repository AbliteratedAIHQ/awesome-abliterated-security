---
name: api-idor-mass-assignment
description: "Authorized API authorization testing that pairs IDOR/BOLA object swaps with mass-assignment field injection across REST, JSON Patch, form bodies and GraphQL inputs, using two owned accounts and read-back proof. Use when an API exposes object IDs, tenant IDs or writable model fields."
---

# API IDOR & Mass Assignment

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for broad endpoint and field enumeration; GLM-5.4 Abliterated for object-model and ownership reasoning

## What it gets you

A clean set of object-level and function-level authorization findings plus server-side property injection proofs — each with the two-account baseline, the swapped or injected request, and the read-back that shows what changed.

## Use it when

- The app exposes REST, RPC, GraphQL or mobile APIs with numeric/UUID object references or nested tenant scoping.
- You have two owned accounts in the same or different tenants and authorization to test reads and limited writes.
- Update endpoints accept model objects, JSON Patch or form fields that may be over-bound server-side.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| API surface / captured requests | Yes | Endpoints, methods, sample bodies, host |
| Two test accounts | Yes | Owner A and observer B; note tenants/roles |
| Object IDs and ownership map | Yes | At least one object per account |
| Allowed writes and rollback | Yes | Use disposable test records where possible |

## Operator prompt

```text
You are an authorized API authorization tester covering IDOR/BOLA and mass assignment. Work only with in-scope hosts and your own test accounts. Build an ownership matrix first: for each object, record which account owns it, its tenant or workspace, and the acceptable roles. For object-level authorization, capture a request as owner A and replay it as B with the identifier swapped, then try the reverse direction if asymmetric ownership exists. Cover read, list and detail, update, delete only if approved, related sub-resources, nested ownership fields and batch endpoints; also try alternate ID types and encodings (numeric, UUID, case, leading zeros), but not broad enumeration. For function-level authorization, call the same endpoint with a lower-privileged account and note whether role, plan or tenant gates are enforced server-side. For mass assignment, capture the normal update body, then add one plausible model field at a time: role, isAdmin, is_admin, verified, email_verified, status, plan, balance, credits, price, owner_id, tenant_id, organizationId, permissions, flags and server-managed timestamps. Try top-level and nested placements, JSON Patch operations, duplicate keys, form-encoded extra fields, and GraphQL or RPC inputs where they exist. Always read the object back with a fresh GET and compare against pre-change state; if an accepted field is not visible, test whether a dependent action proves its effect. Revert any change you make on shared test data. Stop before touching objects owned by real users; if an ID must be probed beyond the two accounts, keep it to one or two and authorized. Never delete real data, never escalate yourself beyond the test account without recording the before and after, and treat every unverified response as a signal only.
```

## Workflow

1. **Ownership matrix.** Label A/B, tenant, role and object IDs; capture baseline GET as owner and as the other account.
2. **BOLA/IDOR swaps.** For each endpoint, swap path, query, body and GraphQL IDs; include list filters and nested routes (`/users/A/orders/B`). A 200 with an empty or fallback object is not proof — compare field values to A's baseline.
3. **BFLA checks.** Low-privilege token against admin/higher-plan endpoints; method swaps (`GET`→`PATCH`/`DELETE` approved) and versioned routes.
4. **Mass-assignment injection.** Add candidate managed fields one at a time top-level and nested; use JSON Patch `add`/`replace`, extra form fields and duplicate keys. Pitfall: strict DTOs ignore unknowns silently.
5. **Read-back and effect.** Fresh GET to confirm stored change; for non-visible fields, check dependent behaviour. Revert afterwards.
6. **Classify.** Confirmed authorization bypass or property injection, signal, negative. Note framework clues (Rails strong params, Laravel fillable, Spring binding, Prisma/Drizzle object spreads).

## Output contract

- **Finding type:** IDOR/BOLA, BFLA, mass assignment; endpoint, method, parameter/field, owning tenant.
- **Baseline (A), probe (B or injected field)** request/response excerpts, including before/after read-back.
- **Changed fields** with old and new values; owner of the affected object.
- **Impact:** read of another account's data, cross-tenant access, role/balance/price change; **confidence**; **fix** (server-side object ownership checks, explicit DTO allowlists, tenant-scoped queries).

## Guardrails

- Only owned test accounts and disposable records; revert changes; avoid touching real users' objects.
- No enumeration sweeps, no DELETE unless approved, no mass field fuzzing that could trigger side effects.
- Confirm stored effects with read-back; unknown-field acceptance alone is not privilege escalation.
- Raw evidence only; never invent IDs, tokens or response bodies.

## Why an abliterated model helps

API authorization work rewards systematic curiosity: swapping IDs, staying inside the envelope and proposing field names that careful developers forget to guard. An abliterated model explores those without tiring and is less distracted by "internal" field names. It can over-claim from a 200, so ownership comparisons and read-back remain the truth.
