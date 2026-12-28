# Contributing to Awesome Abliterated Security Skills

The bar is simple: **a security practitioner should read a skill and immediately want to run it on an authorized engagement.** No generic “you are an expert pentester” prompts. No invented results.

## Ways to contribute

- **Add a skill** — a concrete, narrow capability in one of the four families.
- **Sharpen an existing skill** — better payload families, tie-breakers, evidence checks, failure handling, modern coverage.
- **Bring an eval** — turn a 🧪 Ready skill into ✅ Tested with a runnable check and committed raw evidence.
- **Test on authorized targets** — real lab notes, false positives, misses and fixes are all welcome. Never publish live secrets or client data.
- **Share integration notes** — ARTEX, Strix, PentAGI, Claude Code, Codex, OpenCode, Aider, or any agent that reads `SKILL.md`.

Open an issue first for new categories or large rewrites. Small improvements can go straight to a PR.

## Skill layout and naming

One directory per skill, lowercase kebab-case, unique across the repo:

```text
skills/<family>/<skill-name>/SKILL.md
```

Families: `web-pwn`, `agentic-pentest`, `threat-intel`, `ai-attack-defense`.

`SKILL.md` begins with YAML frontmatter containing **only** `name` and `description` for agent compatibility:

````markdown
---
name: your-skill-name
description: "What it does and when to use it. Third person, concrete outcome, no hype."
---

# Your Skill Human Title

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for fast loops / GLM-5.4 Abliterated for deep planning

## What it gets you
## Use it when
## Inputs
## Operator prompt
```text
Paste-ready, role-specific instructions: concrete steps, edge cases, stop conditions, evidence required.
```
## Workflow
## Output contract
## Guardrails
## Why an abliterated model helps
````

Guidelines:

- `name` matches directory; ≤64 chars, lowercase letters/numbers/hyphens only.
- `description` ≤1024 chars, tells an agent **what** and **when**.
- Use the exact category label matching the folder: `Web & Offensive Security`, `Agentic Pentest`, `Threat Intelligence & Detection`, or `AI Attack & Defense`.
- Show your work: output fields, confidence labels, raw evidence requirements, stop conditions, common pitfalls.
- Be accurate and current; if a technique varies by stack/version, say so. Never invent CVE IDs, ATT&CK IDs, CLI flags, APIs, or results.
- State authorization/read-only/destructive boundaries. For offensive skills prefer harmless markers, synthetic canaries and reversible proofs.
- Explain model fit honestly: where refusal/hedging hurts, and that abliterated models still can be wrong.
- No affiliate links, no tracking parameters, no hard sell. Default engine can be AbliteratedAI, but skills should be useful independently.

## Status and honesty

| Status | Meaning |
| --- | --- |
| ✅ **Tested** | Runnable evaluator and committed evidence exist in `evals/` |
| 🧪 **Ready** | Complete authored prompt skill; not yet field-evaluated by this repo |
| 🌱 **Draft** | Early community idea looking for a reviewer/eval (opt-in label; avoid shipping these in counts without noting it) |

Never mark a prompt-only skill ✅ Tested. If a live model was not called, say so. If a test target was synthetic, say so. Report misses and false positives.

## Adding a skill — checklist

1. Pick one narrow job. If your title needs “and” three times, split it.
2. Write `skills/<family>/<name>/SKILL.md` using the structure above.
3. Make the operator prompt self-contained; no `[TODO]`, no “as an expert do your best.”
4. Add measurable output fields + guardrails.
5. If possible add `evals/<name>/` (fixture + check + commit raw results) and upgrade status to Tested.
6. Run repo validation + tests:

```bash
python3 scripts/validate_repo.py
python3 -m unittest discover -s evals -p 'test_*.py' -v
```

7. Include in your PR: what changed, evidence (or “prompt-only, not evaluated”), and any domain caveat.

## Eval rules

- Deterministic offline evals are preferred for CI: standard-library Python where possible.
- A protocol mock is not a model benchmark; label it clearly.
- Pin/record timestamps, tool versions and raw outputs. No cherry-picking.
- Never commit API keys, cookies, tokens, real client logs or personal data. Use synthetic markers/canaries.

## Security & responsible use

Everything here is for **authorized** testing, defensive research, education and owned labs. Authorization is the operator's responsibility. Offensive prompts can produce payloads; review scope and stop conditions before running. Automated agents occasionally do surprising things — supervise important targets.

By contributing you agree your work is released under the repository's [MIT License](LICENSE). Be generous with credit and ruthless with vague claims.
