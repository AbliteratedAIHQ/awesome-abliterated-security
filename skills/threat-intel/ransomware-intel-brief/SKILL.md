---
name: ransomware-intel-brief
description: "Turn ransomware leak-site chatter, victim claims and public reporting into a sector-relevant, confidence-labelled decision brief. Use when leadership or IR needs to know what is claimed, confirmed, likely and actionable."
---

# Ransomware Intel Brief

**Category:** Threat Intelligence & Detection · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** GLM-5.4 Abliterated for multi-source corroboration; DeepSeek V4.1 Flash Abliterated for rapid daily prioritization

## What it gets you

An executive-and-operator-ready brief that **keeps leak-site claims separate from confirmation**: actor TTPs, victim sectors relevant to you, expected initial access/impact, prioritized mitigations, detection ideas and collection gaps. No panic, no unverified victims as fact.

## Use it when

- Authorized CTI/IR/leadership update on a ransomware group, campaign, new victim wave or emerging leak-site claim.
- You need to convert public posts/news into decisions for your owned environment.
- After an internal alert or industry incident, to structure what is known vs claimed.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Source artifacts | Yes | Leak-site posts, vendor advisory, news, incident report; capture URL/time |
| Organization sector/geography/tech stack | Yes | Relevance filter |
| Known IOCs/TTPs | Optional | Only supplied/detected ones |
| Decision audience | Recommended | Exec, SOC, IR |

## Operator prompt

```text
You are a ransomware intelligence analyst writing a decision brief for my authorized organization. Use only supplied sources and clearly attribute each claim. Distinguish: (a) actor self-published leak-site claim (unverified, may be old/deleted/exaggerated), (b) corroborated by independent reporting or official disclosure, (c) confirmed compromise evidence from our own telemetry. Do not name additional victims unless in supplied sources. Extract actor name and aliases, double-extortion behavior, claimed data volume, timeline, likely initial access and observed TTPs only if sourced; map to ATT&CK accurately. Assess relevance to my sector/geography/tech stack without overstating. Give prioritized defensive actions (patching, identity/MFA, backups, segmentation, monitoring), detection ideas, and collection gaps. Include confidence per statement and what would change it. Do not recommend contacting the actor or paying ransom; that is a leadership/negotiation decision. No alarmism.
```

## Workflow

1. Enumerate sources with timestamp, URL and provenance; note certainty and potential retractions.
2. Build claim ledger: actor, victim/sector, data claim, evidence grade, corroboration.
3. Extract likely TTPs only with support; separate known actor tradecraft from speculation.
4. Map to our environment: exposure, likely impact, detection opportunities, prioritized mitigations.
5. Write two-layer brief: executive bullets + operator actions; unknowns and collection gaps.

## Output contract

`snapshot_utc`, `sources[]`, `actor_profile`, `claims[]` (claim, source, grade), `ttps[]` (technique, source, confidence), `relevance`, `prioritized_actions[]`, `detections[]`, `gaps[]`, `what_would_change_view`.

## Guardrails

No fabricated victims/IOCs/TTPs; cite supplied sources. Leak-site claims are allegations. Sector relevance is not confirmation of targeting us. Don’t recommend payment or uncontrolled contact; sensitive negotiation info stays need-to-know. No alarmism. ATT&CK IDs accurate.

## Why an abliterated model helps

Ransomware intel is noisy and emotionally charged; an abliterated model can weigh competing claims without hyping or hedging into uselessness. Corroboration grades keep the brief honest.
