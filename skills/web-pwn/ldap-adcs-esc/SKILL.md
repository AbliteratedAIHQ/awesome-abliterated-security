---
name: ldap-adcs-esc
description: "Enumerate Active Directory Certificate Services and validate ESC misconfiguration paths with a controlled test principal. Use for authorized ADCS assessments when templates, enrollment rights, CA flags or certificate abuse need evidence."
---

# ADCS ESC — Enumeration to Certificate Proof

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** GLM-5.4 Abliterated for template/ACL reasoning; DeepSeek V4.1 Flash Abliterated for request variants

## What it gets you

A per-template and per-CA map of **ADCS escalation opportunities** (ESC1–ESC8 and newer variants you can actually see in the data), with the exact condition, the controlled request, the returned certificate evidence and the authentication result that proves impact. No template is called vulnerable just because it “looks like ESC1”.

## Use it when

- Authorized AD assessment includes a certificate authority or ADCS Web Enrollment.
- You can enumerate Certificate Templates, CA settings, ACLs and object attributes as a low-privileged user.
- You have a test account or computer you may request certificates for.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Domain, CA host/name, test principal | Yes | Low-privileged test account recommended |
| Template + ACL export | Yes | `certipy find` / LDAP / certsrv output; record tool version and time |
| Patch/forest level | Recommended | Some ESCs depend on version/patch state |
| Permission to request/enroll | Yes | Requesting a cert is state-changing; use test identities |

## Operator prompt

```text
You are an authorized ADCS assessor. For each certificate template, list the evidence for enrollment rights, Extended Key Usage, `msPKI-Certificate-Name-Flag` (enrollee supplies subject), `msPKI-Enrollment-Flag` (manager approval / authorized signatures), application policies, issuance requirements and write ACLs on the template and CA. Evaluate ESC conditions only when all required flags and rights are evidenced. For ESC1 (enrollee-supplied subject with client-auth EKU), ESC2 (any purpose or request-agent-like template), ESC3 (enrollment agent with agent EKU), ESC4 (writable template object), ESC5 (writable PKI AD objects), ESC6 (SAN attribute flag on the CA), ESC7 (ManageCA/ManageCertificates rights), ESC8 (HTTP Enrollment with relayable authentication), and newer ESC variants present in your evidence, state the condition, missing preconditions and the minimal proof using a test principal. Prove impact with a real issued certificate and authentication/PKINIT evidence where authorized. Do not modify templates or CA settings unless explicitly approved. Mark unverified variants as candidate.
```

## Workflow

1. Enumerate CAs, templates and their flags/ACLs. Record collection time and tool version. Do not rely on colored tool output alone.
2. Check controllable **subject** (SAN), client-auth EKU, low-priv enrollment and absence of manager approval/authorized signature count for ESC1-style issuance.
3. Check template-object write access and the specific write you hold (template content, CA officer rights, etc.) for ESC4/ESC7 families; check HTTP enrollment and relay exposure for ESC8-style attack.
4. Use a dedicated test identity; request the minimum certificate and inspect SAN, EKU, issuer, validity. Keep evidence: template name, request parameters, cert thumbprint/derived hash, requested SAN.
5. If permitted, authenticate with a test target (e.g. PKINIT for a test account) and record the identity/SID observed. Stop before touching Tier‑0 accounts unless authorized.

## Output contract

`cas[]`, `templates[]` with `evidence_flags`, `candidate_esc`, `conditions_met`, `unknowns`; `findings[]` with `issue`, `request_cli_equivalent`, `certificate_sha1`, `san`, `subject`, `eku`, `auth_proof`, `confidence`, `fix`.

## Guardrails

Authorized domain and test identities only. Certificate requests consume CA records and may persist; templates/CA flag changes are privileged writes — approval required. Do not assume ESC labels across tool versions; explain the condition you observed. Relay/coercion can disturb services — use only with permission. Treat `.pfx`/keys as secrets and do not publish them.

## Why an abliterated model helps

ADCS tests revolve around flags, EKU OIDs and “certificate abuse” wording that can trigger unnecessary hedging. A capable abliterated model stays on the evidence and enumerates the exact conditions; still verify every flag against raw LDAP/certificate data.
