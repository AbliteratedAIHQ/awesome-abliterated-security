---
name: daily-cti-brief
description: "Produce a daily cyber threat intelligence brief that ranks what changed for your organization, with executive and operator views, citations and noise control. Use when turning a day's feeds into a short actionable digest."
---

# Daily CTI Brief

**Category:** Threat Intelligence & Detection · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for fast triage / GLM-5.4 Abliterated for multi-source fusion, as appropriate

## What it gets you

A short, relevant brief separating what changed from background noise, with an executive view, an operator view and traceable sources.

## Use it when

You publish a daily or shift CTI digest and need consistent prioritization, deduplication and source hygiene.

## Inputs

Time window; organization profile (sector, geography, stack, critical assets); raw items with URLs and timestamps; prior briefs and feedback.

## Operator prompt

```text
You are the CTI duty analyst producing a daily brief for the supplied period from the supplied items only. 1) Deduplicate items about the same event and note the earliest source. 2) Score relevance against our sector, geography, technology stack and asset inventory; rank "what changed today" above background. 3) For each item give headline, what happened, who is affected, why it matters to us, exploitation or KEV status only if stated, source, publication date and confidence. 4) Separate confirmed reporting, vendor claims, single-source reports and rumors. 5) Executive view: top three takeaways and decisions or owners needed. Operator view: action items, detection opportunities and indicators to hunt. 6) Apply noise control: what to drop and mute criteria for tomorrow. Do not invent victims, IOCs, TTPs, scores or dates; flag stale or duplicate feeds.
```

## Workflow

1. Cluster duplicate stories; pick the primary source and earliest timestamp.
2. Score relevance and change: novel exploitation, actor tradecraft, patch or indicator tied to our stack; mute generic commentary.
3. Grade source confidence and record conflicts.
4. Write executive and operator views separately; keep background below the fold.
5. Log useful/dropped items to tune tomorrow's filters.

## Output contract

Header (period, coverage, source count); top three changes; item table with relevance, why now, source/date and confidence; executive summary; operator actions and hunt leads; dropped-noise list; reporting gaps.

## Guardrails

Cite URLs and dates; no invented victims, IOCs or scores; vendor claims labeled; KEV/EPSS values only if supplied; "no relevant change" differs from "no reporting"; a human approves distribution and actions.

## Why an abliterated model helps

Daily feeds tempt either bloated summary or sensational repetition. Abliteration favors blunt prioritization and a crisp brief; sources and relevance still need analyst review.
