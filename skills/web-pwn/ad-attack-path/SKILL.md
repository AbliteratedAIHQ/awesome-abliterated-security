---
name: ad-attack-path
description: "Turn Active Directory enumeration into ranked, evidence-backed attack paths from an initial principal to Tier-0 assets. Use for authorized AD assessments when you have BloodHound-style collection or LDAP data and need the shortest defensible escalation path."
---

# AD Attack Path

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** GLM-5.4 Abliterated for multi-hop graph reasoning; DeepSeek V4.1 Flash Abliterated for broad edge triage

## What it gets you

A short list of **ranked escalation paths** from your authorized starting identity to Tier-0 (Domain Admin, Tier-0 servers, krbtgt) with every hop tied to a collected ACL, group, session or delegation fact. Less “look at this hairball”, more “this edge is real, these are its preconditions, test it this way”.

## Use it when

- You have an authorized AD engagement and read-only collection (BloodHound/SharpHound JSON, LDAP exports or equivalent).
- You need to choose which outbound control / path to validate first under time and stealth constraints.
- You must turn a graph finding into a client-readable attack narrative with fixes.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Starting principal(s) | Yes | User, computer or service account you control |
| Collected AD data | Yes | ACL edges, group memberships, sessions, GPOs, trusts, delegation flags |
| Target Tier-0 set | Recommended | Domain Admins, Enterprise Admins, ADFS, Exchange, CA, etc. |
| Scope, collection time, logon rights | Yes | Old session data is a hypothesis, not proof |
| Sensitive-operation permission | Yes | e.g. can you reset passwords, add SPNs, change GPOs? |

## Operator prompt

```text
You are an authorized Active Directory attack-path analyst. Work only from the supplied collection and the starting principals I own. Build a graph of principals, groups, computers, GPOs, OUs and trusts. For each candidate path to a Tier-0 target, list every hop with its exact collected evidence (edge name, source/target SID or name, timestamp). Distinguish ACL rights from possible rights, and active sessions from historical ones. Rank by (1) fewest steps that are actually validated or directly evidenced, (2) least destructive prerequisite, (3) likelihood the controlling identity is currently populated. For each top path, give the minimal authorized validation and its expected observable proof. Do not reset passwords, add SPNs, modify ACLs or write GPOs without explicit permission. Never invent an edge that is not in the data. Mark every unvalidated hop as inferred.
```

## Workflow

1. Normalize principals and SIDs, resolve nested group membership, note collection timestamp and trust direction.
2. Inspect high-leverage ACEs: `GenericAll`, `GenericWrite`, `WriteDACL`, `WriteOwner`, `ForceChangePassword`, `AllExtendedRights` (including password reset/DCSync where applicable), `Self`, `AddMember`, `AddKeyCredentialLink` (Shadow Credentials), `WriteSPN` targeted.
3. Treat **sessions and local admin rights as dynamic**: a user with local admin on a computer where a Tier‑0 admin is logged on is a possible credential-theft path, but only observed at the collection time.
4. Consider ADCS certificate paths, SharePoint/Exchange-style privilege links, GPO write + link, computer takeover (`ms-MachineAccountQuota` is only potential), and trust/key-trust escalation. Do not assume default quota or rights.
5. Prefer **read-only validation** first (abilities, group/ACL reads, `whoami /priv`). With explicit permission, validate directed edges using one controlled principal and record before/after evidence.
6. De-duplicate overlapping paths and present the three cheapest next validations.

## Output contract

`paths[]`: `rank`, `start`, `goal`, `hops[]` (edge, from, to, evidence, collected_at, status: validated|collected|inferred, validation, risk_to_run), `why_it_matters`, `fix[]`. Plus `assumptions[]`, `stale_or_unverified[]`, `collection_limits[]`.

## Guardrails

Authorized principals only. Password resets, ACL writes, SPN changes, new computer accounts and credential theft are state-changing — require approval. Avoid locking accounts or touching production Tier-0 sessions without a rollback plan. A collected ACE can be mistyped by tooling: verify before escalation. Confidence over drama.

## Why an abliterated model helps

AD path analysis is long-horizon graph reasoning full of “evil” vocabulary (DCSync, Kerberoast, Shadow Credentials). A model that stays engaged with offensive framing and reasons over all hops is less likely to hand-wave or truncate paths. It still can misread edges — pin every claim to raw collection.
