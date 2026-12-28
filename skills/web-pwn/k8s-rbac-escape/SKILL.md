---
name: k8s-rbac-escape
description: "Trace Kubernetes RBAC permissions and workload identity to cluster-admin or node impact with reproducible kubectl evidence. Use for authorized Kubernetes assessments when you have a test ServiceAccount or user and want defensible escalation paths."
---

# Kubernetes RBAC Escape

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** GLM-5.4 Abliterated for multi-step RBAC reasoning; DeepSeek V4.1 Flash Abliterated for probe variants

## What it gets you

An evidence-based graph of **what my Kubernetes identity can actually do** and the shortest defensible path to secrets, stronger identities, node/container escape or cluster-admin. Not a list of scary verbs — each step is backed by `kubectl auth can-i` / API responses and an approved non-destructive test.

## Use it when

- Authorized Kubernetes security review with a low-privileged test ServiceAccount or user kubeconfig.
- You need to test RBAC least privilege, automounted tokens, workload creation or node-level exposure.
- Multi-tenant or CI/CD cluster where a pod’s default identity is the attack surface.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Test kubeconfig / ServiceAccount token | Yes | Scope-limited test identity |
| Namespaces / nodes in scope | Yes | Default: one namespace, read-only |
| Permission for pod creation/exec | Yes | Creation is state-changing; cleanup must be approved |
| Runtime/cloud context | Optional | Kubernetes version, CNI, IRSA/Workload Identity, cloud scope |

## Operator prompt

```text
You are an authorized Kubernetes RBAC assessor using only the supplied test identity. Enumerate permissions with `kubectl auth can-i --list`, SelfSubjectRulesReview and Role/ClusterRole bindings. For every candidate escalation, show the exact rule (verb, resource, resourceName, apiGroup, namespace scope) and the API/kubectl evidence. Consider: reading secrets and service-account tokens; creating/updating pods, deployments, daemonsets, jobs or cronjobs that mount a stronger SA or the default token; `pods/exec`, `pods/attach`, `pods/portforward`; `impersonate`; `escalate`/`bind` on roles; creating RoleBindings/ClusterRoleBindings; certificatesigningrequests approval; creating service accounts; node/pod patch (including ephemeral containers or status). For pod-based tests use a synthetic marker, explicit namespace, and clean up only what you created if authorized. Check for admission controls (Pod Security Admission, policies) that may block privileged pods, hostPath/hostPID/hostNetwork or root. If node access or a cloud identity is reached, stop at evidence and confirm scope before going further. Do not modify existing workloads, RBAC or secrets unless explicitly approved. Report what is confirmed, candidate or blocked.
```

## Workflow

1. Capture identity: `kubectl auth whoami` (or token claims), server version, namespace.
2. Enumerate `auth can-i --list` plus bindings/Role rules; distinguish namespace RoleBindings from ClusterRoleBindings and cluster-scoped resources.
3. Rank: direct secrets read → mountable SA token → create pod with chosen SA → escalate/bind/impersonate → node/escape/cloud. For each check admission constraints and whether the SA token is automounted.
4. Validate one path at a time with a uniquely labelled test pod/object; capture `get`/`describe` evidence and identity seen inside the pod (e.g. `id`, mounted SA path). Mark privileged/hostPath attempts as permission-sensitive.
5. Report the fixes: least-privilege RBAC, disable automount where possible, enforce Pod Security, restrict privilege escalation verbs, separate CI/CD identities.

## Output contract

`identity{}`; `permissions[]` (verb, resource, scope, source binding/role, evidence); `paths[]` (`rank`, `hops`, `prerequisites`, `probes`, `evidence`, `status`, `risk_to_run`); `blocked_by[]`; `fix[]`.

## Guardrails

Authorized test identity only. Prefer read-only. Pods, RBAC objects, secrets and ephemeral containers persist — require approval and clean up your own objects only. Do not enumerate other tenants’ secrets beyond scope. Cloud metadata can reach sensitive identities — confirm scope first. Never report can-i output as proven escalation without checking admission and actual API response.

## Why an abliterated model helps

Kubernetes privilege escalation requires holding many small rules in mind and matching verbs/resources precisely. A capable abliterated model can reason through multi-hop RBAC and container-escape prerequisites with fewer refusals around “privileged pods” and “hostPath”; still verify each rule against the API server.
