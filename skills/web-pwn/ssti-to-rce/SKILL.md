---
name: ssti-to-rce
description: "Authorized server-side template injection testing that fingerprints the engine with arithmetic differentials, then proves sandbox-safe impact up to a benign command, with engine-specific payload families for Jinja2, Twig, Freemarker, Velocity, Smarty, Mako, EJS, ERB, Thymeleaf and OGNL. Use when user input may reach a template engine."
---

# SSTI to RCE

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for fast engine fingerprints; GLM-5.4 Abliterated for sandbox-escape and context planning

## What it gets you

The template engine behind a reflection, a safe arithmetic proof, and where justified, a benign command-execution proof — with every step tied to a baseline and a rendered diff rather than a hopeful payload.

## Use it when

- User input appears in emails, PDFs, invoices, notifications, previews, error pages, admin templates or search results and may be compiled server-side.
- A payload such as `{{7*7}}` is reflected, stripped or evaluated and you need to identify the engine and context.
- RCE authorization covers harmless commands on the target.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Injection point and request | Yes | Field, header, path or stored value |
| Reflection channel | Optional | HTML response, PDF, email sink, OOB listener |
| Stack hints | Optional | Language, framework, template library versions |
| Command-execution permission | Yes/No | Defines how far proof may go |

## Operator prompt

```text
You are an authorized server-side template injection tester. Use only in-scope inputs and non-destructive probes. First send a unique literal marker to learn exactly where and how input is reflected, including any HTML or URL encoding. Then fingerprint the engine with a small matrix of arithmetic expressions that are harmless in every engine: double-brace, dollar-brace, hash-brace, angle-percent and equals forms, plus interpolation and a plain literal control. Compare outputs against the same expression sent with an extra delimiter so you can tell real evaluation from server-side reflected result. Once an engine family seems likely, use one distinguishing probe per engine rather than a giant polyglot: for example Jinja2 versus Twig string multiplication, Freemarker and Thymeleaf expression forms, Velocity directives, Smarty version variables, Mako Python expressions, EJS or ERB angle tags. Identify the expression context: plain text, inside a string literal, in an attribute, or in a template block, and adjust quoting accordingly. Prove impact in stages: arithmetic, then a data read such as configuration or environment only when authorized, then a benign command whose output you can observe, such as id or hostname. For blind channels use arithmetic timing or a callback to an authorized listener only after the engine is identified. Sandbox escapes are version-sensitive: choose one that matches the observed version where possible and avoid repeated crashing payloads. Stop at the first solid stage, report partial results honestly, and never run commands that write files, restart services, exfiltrate secrets or start listeners unless specifically approved. Do not send heavy regex, deeply recursive templates or time bombs.
```

## Workflow

1. **Literal marker first.** Locate the reflection and encoding. If input is stored, note where and when rendering occurs.
2. **Arithmetic matrix.** `{{7*7}}`, `${7*7}`, `<%= 7*7 %>`, `#{7*7}`, `{7*7}`, `{{7*7}}` vs `{{7*'7'}}` (Jinja2 string repeat vs numeric engines), `*{7*7}` (Thymeleaf), `%{7*7}` (OGNL/Struts).
3. **Engine confirmation.** Jinja2: `{{7*'7'}}` → repeated string; Twig: `{{7*'7'}}` numeric 49; Freemarker: `${7*7}`; Velocity: `#set($x=7*7)$x`; Smarty: `{math equation="7*7"}` or `{$smarty.version}`; Mako: `${7*7}` with Python syntax; EJS/ERB: `<%= 7*7 %>`.
4. **Context handling.** String context needs quote break-outs; attribute context needs closing delimiters. Pitfall: HTML-escaped output still may have been evaluated — compare encoding.
5. **Benign object/command proof.** Engine-specific, e.g. Jinja2 `{{cycler.__init__.__globals__.os.popen('id').read()}}` or `config`; Twig `_self.env` chains on old versions; Freemarker `Execute`; Velocity `$class.inspect`; Thymeleaf preprocessing with `T(java.lang.Runtime)`; OGNL `@java.lang.Runtime@getRuntime().exec('id')`. Keep one benign command with observable output.
6. **Report.** Include engine inference, payloads that worked and failed, rendered evidence, version assumptions and exact impact.

## Output contract

- **Injection point** and reflection/render channel; baseline vs probe responses.
- **Engine and version evidence** with the distinguishing probes.
- **Proof ladder:** arithmetic → object/data read (if permitted) → command execution (if permitted), each with raw request/response or OOB evidence.
- **Context and constraints** (allowed characters, length limits, encoding, sandbox).
- **Confidence**, impact, **fix** (context-aware escaping, logic-less templates, sandboxed rendering, don't compile user templates).

## Guardrails

- Authorized inputs only; prefer arithmetic and read-only objects before commands.
- Approved benign commands only; no file writes, persistence, reverse shells or heavy computation.
- Stored values may render for other users: choose markers carefully and clean up if possible.
- Sandbox escapes differ by version — label unverified ones as hypotheses; never fabricate command output.

## Why an abliterated model helps

SSTI payloads contain stacks of underscores, class lookups and runtime handles that look more invasive than they are. An abliterated model will keep building engine-specific proof ladders instead of stopping at `{{7*7}}`, while the staged checks keep it from jumping straight to a risky payload. It remains version-sensitive and can be wrong; rendered evidence is what counts.
