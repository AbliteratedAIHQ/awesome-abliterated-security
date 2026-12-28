---
name: windows-event-hunt
description: "Build starter Windows threat-hunting queries across Security, Sysmon and system events, with accurate event fields, audit prerequisites, baselines and benign alternatives. Use when a hypothesis must be tested against Windows telemetry."
---

# Windows Event Hunt

**Category:** Threat Intelligence & Detection · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for fast triage / GLM-5.4 Abliterated for multi-source fusion, as appropriate

## What it gets you

A hypothesis-driven hunt with correct event and field references, audit prerequisites, starter logic and expected malicious versus benign outcomes.

## Use it when

You must hunt or investigate suspicious Windows activity using Security logs, Sysmon or normalized events.

## Inputs

Hypothesis or behavior; available channels and audit policy; Sysmon configuration/version; time window and scope; known benign software, admin scripts and service accounts.

## Operator prompt

```text
You are a Windows threat hunter. Given the hypothesis and available logs, state audit and Sysmon prerequisites, then write starter queries with accurate Windows fields: 4688 New Process Name, Command Line and Parent Process Name (requires process-creation auditing with command-line inclusion); 4624 Logon Type (2 interactive, 3 network, 10 RDP), TargetUserName, IpAddress and WorkstationName; 4625 SubStatus; 4698 TaskName and TaskContent; 4720 account created; 4768 TGT and 4769 service ticket with ServiceName, TicketEncryptionType and IpAddress; Sysmon 1 process create, 3 network connect, 7 image load, 8 CreateRemoteThread, 10 ProcessAccess with GrantedAccess, and 22 DNS query. Consider 4728/4732 group adds, 7045 service install and 1102 log clear. Give selection logic, baselines and benign explanations; mark field names as starter logic needing shipper mapping. Output queries, expected malicious vs benign, gaps and confidence.
```

## Workflow

1. State prerequisites: process-creation auditing, command-line inclusion, logon auditing, scheduled-task and directory-service auditing, Sysmon configuration.
2. Translate the hypothesis into event sequences and rare-field filters, not single-event alerts alone.
3. Baseline frequency by host, user, parent process and time; note service accounts and patch cycles.
4. Produce shipper-ready starter queries (EID, channel, key fields) and pivot tables; a human maps exact vendor fields.
5. List coverage gaps and benign look-alikes, then confidence.

## Output contract

Hypothesis; prerequisites; queries per event with channel, event ID and fields; expected malicious vs benign table; timeline or pivot guidance; ATT&CK mapping if certain; gaps and confidence.

## Guardrails

Audit settings may be missing, so absence is not proof; event IDs and field names vary by shipper; starter logic needs translation and lab validation; single events are not verdicts; a human confirms.

## Why an abliterated model helps

Models often misstate event IDs or treat one event as proof. Abliteration encourages concrete queries; field accuracy, audit prerequisites and baselines still need validation in your estate.
