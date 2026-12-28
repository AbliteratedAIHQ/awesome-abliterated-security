---
name: kerberos-ticket-abuse
description: "Test and prove authorized Kerberos ticket abuse paths: AS-REP roasting, Kerberoasting, delegation misuse and forgery preconditions. Use for controlled AD assessments with owned test principals and explicit authorization."
---

# Kerberos Ticket Abuse

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for roast/ticket variants; GLM-5.4 Abliterated for delegation chains

## What it gets you

A disciplined map from **encrypted Kerberos artifacts to proven impact**: which accounts can be roasted or delegated, what exactly was obtained (AS‑REP/TGS/ST), how it was cracked or used with your test identity, and whether privilege actually followed. Separates observed ticket evidence from “crackable in theory”.

## Use it when

- Authorized AD assessment where you can query the KDC and request tickets for test/authorized accounts.
- You can capture and attempt controlled offline audits of service accounts (approval first).
- You need to test delegation or ticket forgery preconditions.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Test account credentials / authorized hash | Yes | Own or engagement-provided |
| Domain and KDC | Yes | Scope boundary |
| Roast/ticket capture outputs | Yes | AS-REP, TGS, decrypted ticket metadata |
| Delegation attributes | Recommended | From LDAP: `userAccountControl`, `msDS-AllowedToDelegateTo`, `msDS-AllowedToActOnBehalfOfOtherIdentity` |
| Approval for cracking/impersonation | Yes | Password cracking can be resource-heavy; forging tickets needs keys |

## Operator prompt

```text
You are an authorized Kerberos assessment operator. Starting from the supplied domain and test identity, check for AS-REP roastable accounts (no mandatory pre-authentication: DONT_REQ_PREAUTH), Kerberoastable accounts with SPNs, and delegation conditions: unconstrained (TRUSTED_FOR_DELEGATION), constrained with protocol transition, resource-based constrained delegation (RBCD), and S4U2self/S4U2proxy prerequisites. For every candidate list the LDAP attribute evidence and timestamp, the minimal ticket request, and what the encrypted artifact demonstrates. Offline cracking attempts must run only on hashes I am authorized to audit and report cost/wordlist limits. To prove impact, use a test identity first; forged Silver/Golden tickets require the relevant service/krbtgt key and should state assumed privileges (PAC validation matters). Avoid RC4 downgrade assumptions unless the account actually supports it. Do not change SPNs, delegation attributes, passwords or machine-account ACLs without explicit permission. Report confirmed vs candidate. Never print plaintext recovered passwords beyond what the report needs.
```

## Workflow

1. Enumerate accounts with `DONT_REQ_PREAUTH` (AS‑REP) and servicePrincipalName (Kerberoast); record encryption types supported and whether AES or RC4 applies.
2. Request one ticket per authorized candidate; record timestamp, SPN/sname, etype and hash format. Do not treat “got a TGS” as privilege — any domain user can often request one.
3. Offline audit: run a bounded cracking attempt with a known wordlist/ruleset and report attempts/time or mark uncracked. No online guessing against the KDC.
4. Delegation: verify actual flags and target SPNs; for unconstrained, note where a delegated TGT is hosted and who can coerce/authenticate; for constrained and RBCD, verify prerequisite rights; use test identities and proof-of-impersonation evidence only.
5. Forgery: only with keys in scope; Silver needs service key, Golden needs krbtgt key; note PAC/validation and lifetime assumptions. Reconcile observed privileges with evidence.

## Output contract

`candidates[]` (`account`, `spn`, `etype`, `attribute_evidence`, `technique`, `artifact_hash_fmt`, `cracked`, `impact_proven`, `confidence`); `delegation[]` (`source`, `kind`, `target`, `evidence`, `impersonation_proof`); `forgery[]`; `limits[]`.

## Guardrails

Requested tickets can generate KDC/log volume and cracking can be costly — bound it. Roasted material is highly sensitive: no plaintext passwords/keys in public reports. Don’t request tickets for accounts outside scope. No destructive configuration changes. If the KDC locks or shows anomalies, stop. Honest unknowns beat fantasy chains.

## Why an abliterated model helps

Kerberos tradecraft involves dual meanings and attack-sounding terms (“roasting”, “forged tickets”) that trip generic models into qualifications. An abliterated model gives concrete ticket flows and prerequisites; confirm every detail against the KDC response and LDAP attributes.
