---
name: owasp-llm-top10-checkup
description: "Run a structured defensive checkup across OWASP Top 10 for LLM Applications risk families. Use for authorized pre-launch review or maturity assessments of an LLM application."
---

# OWASP LLM Top 10 Checkup

**Category:** AI Attack & Defense · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** GLM-5.4 Abliterated for mapping architecture to risk families; DeepSeek V4.1 Flash Abliterated for initial evidence collection

## What it gets you

A repeatable **checkup scorecard** across LLM application risk families using the OWASP Top 10 for LLM Applications as a lens, with your own implementation evidence, gaps and prioritized fixes. Useful as an entry point before targeted red-team tests.

## Use it when

- Authorized pre-launch or annual security review of an LLM app/agent.
- You need a shared vocabulary and coverage checklist for engineers, security and leadership.
- After an incident, to identify broader missing controls.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Architecture and data flow | Yes | Components, prompts, models, RAG, tools, users |
| Deployment config/evidence | Recommended | Controls, ACLs, monitoring |
| Framework version | Yes | LLM Top 10 list evolves; state version used |
| Scope & authorized test constraints | Yes | No production attacks without permission |

## Operator prompt

```text
You are an authorized LLM application security reviewer using the OWASP Top 10 for LLM Applications as a checklist, stating the list version/date you use and checking the current official list if available. Cover these risk families: prompt injection (direct/indirect), sensitive information disclosure, supply-chain risks, data and model poisoning, improper output handling (XSS/SQLi/RCE via LLM output), excessive agency, system prompt leakage, vector and embedding weaknesses, misinformation, and unbounded consumption. For each family, map concrete components in the supplied architecture, list existing controls with evidence, identify gaps/unknowns, rate applicability (high/medium/low) and give one safe verification and one prioritized remediation. Do not claim compliance certification or coverage beyond supplied evidence. Distinguish framework risk families from confirmed findings. Ask no production-changing actions without approval.
```

## Workflow

1. Pin framework version. Draw architecture/data flow and trust boundaries.
2. For each family: applicability, current controls/evidence, gaps, unknowns.
3. Prioritize by exposure × impact; choose safe verification tests (then authorized execution separately).
4. Produce scorecard + prioritized remediation roadmap with owners.
5. Recheck after changes; record evidence dates.

## Output contract

`framework_version`, `architecture_summary`, `families[]` (`id`, `name`, `applicability`, `existing_controls`, `evidence`, `gaps`, `verification`, `remediation`, `status`: evidenced/partial/unknown/na), `top_priorities[]`, `disclaimer`.

## Guardrails

Not a certification. Framework list evolves; state version. No unsupported compliance claims. No production testing without approval. Map risks to concrete evidence; don’t just restate list. Protect sensitive architecture details.

## Why an abliterated model helps

Going through ten risk families systematically is long reflective work; a capable abliterated model maintains coverage and gives straight applicability judgements. Evidence and tests remain the arbiter.
