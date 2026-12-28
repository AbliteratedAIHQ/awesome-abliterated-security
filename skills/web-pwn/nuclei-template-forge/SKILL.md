---
name: nuclei-template-forge
description: "Forge a reviewed, low-false-positive Nuclei YAML template from a confirmed finding: id, info, requests, extractors and AND-combined matchers, validated with nuclei -validate and on the authorized target. Use when turning reproducible detection logic into a reusable, safe scanner check."
---

# Nuclei Template Forge

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for YAML and matcher iteration; GLM-5.4 Abliterated for multi-step detection design

## What it gets you

A small, validated Nuclei template that reproduces one confirmed finding with tight matchers, no destructive requests and documented assumptions — plus the validation log and a real run result from the authorized target.

## Use it when

- You have a manually confirmed bug and want a reusable detection check for an authorized program.
- You need a multi-request check (baseline + probe, or extract-then-use) rather than a single word match.
- You can run `nuclei -validate` and a small `-rate-limit` scan on the in-scope target.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Confirmed finding and raw request | Yes | Endpoint, method, headers, body, matcher evidence |
| Target URL / variables | Yes | In-scope base URL; auth via `-var` or header |
| Negative control | Recommended | Host or path where check should not fire |
| Nuclei version | Recommended | Older versions use `requests:`; newer accept `http:` |

## Operator prompt

```text
You are an authorized Nuclei template author. Turn one confirmed, manually evidenced finding into the smallest reliable template. Begin by restating the confirmed signal and the request that produced it. Write YAML with a lowercase unique id, info block including name, author, severity, description, reference and tags, then an http block. Prefer explicit method, path, headers and body over opaque raw blobs; use variables for the base URL and user-supplied secrets so nothing is hardcoded. Keep requests idempotent and harmless: no writes, deletes or heavy payloads unless the finding itself requires and authorizes them. For single-request checks, combine matchers with matchers-condition and use at least two independent conditions, such as a specific status AND a body regex or word that reflects the actual finding, never a generic word like success or a title alone. Use negative matchers to rule out error pages where helpful. For multi-step checks, set req-condition or use extractors with internal names to feed later requests, and recall that cookie-reuse may be needed for session flow. Use dsl matchers for relationships such as comparing statuses or lengths between responses where supported, and test whether your installed Nuclei version expects requests or http. Validate the file with nuclei -validate and fix syntax before running. Run it against the authorized target with a low rate limit and retries, output JSONL, and compare a positive case with the negative control. Iterate until it fires only where the confirmed behavior exists; document every input variable. Never include live credentials in the template, never scan out-of-scope hosts, and mark the template's confidence honestly as detection for the evidenced case, not proof of broad coverage.
```

## Workflow

1. **Encode evidence.** Extract exact path, method, headers, body and a distinctive response token. Decide why a normal page should not match.
2. **Skeleton.** `id`, `info` (`name`, `author`, `severity`, `description`, `reference`, `metadata`, `tags`), then `http:` with `method`, `path`, `headers`, `redirects`, `matchers-condition`. Newer Nuclei accepts `http`; older uses `requests`.
3. **Matchers and extractors.** `type: status`, `words`, `regex`, `dsl`, `size`, with `part: body/header/all`; `negative: true`; `condition: and`. Extractors named `internal: true` feed `{{name}}` into later requests when supported. Multi-step: `req-condition: true` plus `status_code_1`/`duration_1` style DSL, or extractor-driven next request.
4. **Validate.** `nuclei -validate -t check.yaml`; fix YAML, indentation, unknown fields or deprecated keys.
5. **Run controlled.** `nuclei -t check.yaml -u https://target -jsonl -o out.jsonl -rate-limit 10 -retries 1 -timeout 10s`; pass `-var`/`-H` for authorized test values. Check positive and negative control hosts.
6. **Review false positives.** Require specific tokens, not generic words; confirm no unrelated page matches. Avoid destructive defaults; document `max-request` and prerequisites.

## Output contract

- **Template file** (YAML) with id, metadata, tags, variables and requests.
- **Detection logic:** what each matcher requires and why false positives are unlikely; positive and negative control results.
- **Validation evidence:** `nuclei -validate` output and JSONL line from an authorized run (matcher name, extracted data, status).
- **Inputs and usage** (`-var`, `-H`, required auth), version tested/assumed.
- **Caveats:** detection only for the evidenced version/pattern; **confidence** in detection, not exploit severity.

## Guardrails

- Authorized targets only; low rate limits; no aggressive fuzzing or destructive payloads hidden in a template.
- No live secrets or cookies committed; use variables and redact output.
- A validated template that has not fired on a real target is authored, not proven; report positives/negatives honestly.
- Do not claim Nuclei's `-validate` passed unless you actually ran it; if tools are unavailable, label syntax manually reviewed.

## Why an abliterated model helps

Nuclei YAML is precise and pedantic, and payload-bearing matchers can tempt models to pad checks. An abliterated model iterates matcher combinations and DSL without losing the safety constraint. False-positive discipline and an actual validation run still matter more than fluent YAML.
