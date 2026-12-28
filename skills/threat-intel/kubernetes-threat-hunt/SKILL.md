---
name: kubernetes-threat-hunt
description: "Hunt Kubernetes threats from audit logs, runtime telemetry and cluster state indicators with baseline-aware hypotheses. Use for authorized incident response or detection engineering across pods, identities, secrets and nodes."
---

# Kubernetes Threat Hunt

**Category:** Threat Intelligence & Detection · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** GLM-5.4 Abliterated for linking API/audit sequences; DeepSeek V4.1 Flash Abliterated for high-volume audit triage

## What it gets you

A focused hunt across **control plane and runtime**: suspicious `exec`, privileged/created pods, RBAC changes, token/secret access, service-account abuse, admission/webhook tampering and node/container escape indicators, with normal-operator alternatives.

## Use it when

- Authorized Kubernetes incident response, threat hunting or detection review.
- You have audit logs, runtime security events (e.g. Falco/EDR), Kubernetes events and cluster state.
- You suspect compromised pod, stolen ServiceAccount token, malicious workload or persistence.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Audit/runtime logs and cluster state | Yes | Include acquisition window and sources |
| Cluster roles/workloads baseline | Recommended | CI/CD controllers are noisy |
| Node OS/runtime/CNI information | Optional | Escape analysis context |
| Suspect namespace/identity/time | Optional | Anchor, not tunnel vision |

## Operator prompt

```text
You are an authorized Kubernetes threat hunter. Use supplied audit logs (API verbs, user.username, groups, userAgent, sourceIPs, objectRef, requestObject/responseObject, responseStatus), runtime events, pod specs and node data. Hunt for: anomalous `pods/exec`, `pods/attach`, `pods/portforward`; creation of privileged, hostPath/hostPID/hostNetwork/hostIPC pods or ephemeral containers; service-account token reads/creates, `secrets` reads, automount; RBAC persistence (Role/RoleBinding/ClusterRoleBinding creation or escalation verbs); ClusterRole aggregation/impersonation; mutating/validating webhook or CRD changes; suspicious image pulls/registries or runtime process trees; container escapes (host mounts, docker/containerd sockets, kernel capabilities); kubectl from unusual userAgent/IP; deleting workloads or events. For every hit give exact audit event/user/object/time/verb evidence, whether common CI/controller behavior explains it, hypothesis, confidence and ATT&CK technique only if accurate. Never treat a single exec as compromise. No changes to cluster.
```

## Workflow

1. Confirm log coverage (audit level/policy, namespaces, runtime sensors, node/system logs). Note blind spots.
2. Baseline controller/serviceaccount/userAgent patterns; list unusual identities, sourceIPs, verbs.
3. Pivot per finding: who created the pod → serviceaccount/token → API calls → runtime execution → node impact.
4. Check node/runtime indicators and cloud identity if applicable; correlate timestamps.
5. Rank hypotheses with benign alternatives and next collection steps; suggest detection rules.

## Output contract

`findings[]` (`title`, `events[]` with time, verb, user, objectRef, sourceIP, userAgent, responseStatus, `sequence`, `benign_alternatives`, `confidence`, `technique?`, `next_step`), `coverage[]`, `baselines[]`.

## Guardrails

Read-only on cluster and logs. Do not exec into pods or change workloads for hunting unless separately authorized. User-agent can be spoofed; sourceIP can be NAT/proxy. Avoid exposing secret values. ATT&CK mapping must be accurate. A pod `exec` by admins is common — context matters.

## Why an abliterated model helps

Kubernetes hunting is long technical sequence analysis; a capable abliterated model sustains context and proposes concrete pivots without moralizing. Evidence and baselines decide, not model confidence.
