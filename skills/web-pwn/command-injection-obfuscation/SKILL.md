---
name: command-injection-obfuscation
description: "Authorized OS command injection testing with filter-aware obfuscation: separate reflected, blind-timing and out-of-band proofs using separators, shell expansion, encoding, wildcards and argument injection, and verify with harmless commands only. Use when user input reaches shell or process arguments."
---

# Command Injection Obfuscation

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for obfuscated shell and argument payloads; GLM-5.4 Abliterated for filter and context reasoning

## What it gets you

A confirmed execution of a harmless OS command with the exact separator, expansion or argument-injection shape that worked, plus a filter profile explaining why naive payloads failed — and honest distinction between output, blind-timing and OOB proof.

## Use it when

- Input feeds a shell or a process call: ping, traceroute, DNS lookup, PDF/image conversion, archives, git, backup tools, notification or webhook utilities.
- Simple metacharacters may be filtered, escaped, quoted or passed as separate argv entries.
- You have permission for benign command execution and timing or OOB observation.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Injection point and request | Yes | Field, method, placement in a larger value |
| Baseline behavior | Yes | Normal output, timing, error messages |
| OS/stack hypothesis | Preferred | Linux vs Windows, shell vs `execve` argv |
| OOB listener and time budget | Required for blind | Authorized listener; short delays only |

## Operator prompt

```text
You are an authorized command-injection tester with a focus on filter-aware obfuscation. Work only on in-scope endpoints and keep every probe harmless and read-only. First understand how input is used: reflected in output, passed to a shell string, or split into process arguments. Send a unique literal marker and benign syntax probes to see which separators are accepted or stripped: semicolon, pipe, double pipe, ampersand, double ampersand, newline, command substitution and backticks on Unix, and ampersand, pipe, double pipe and caret escapes on Windows. For output-reflected cases use a marker command such as echo with a unique token, then escalate to id, whoami or hostname and capture the real output. For blind cases use a short delay on Unix or Windows and compare several runs against a no-delay control; when an authorized listener exists, prefer one out-of-band callback with curl, wget or nslookup. If a filter blocks spaces, quotes or keywords, obfuscate one layer at a time: IFS or parameter expansion, tabs and newlines, empty quotes or backslash insertion inside keywords, brace or wildcard expansion for command names, base64 or hex decoding, environment-variable substrings for Windows. When the input is one argument among many, also consider argument injection: flags that make the called tool execute, write or read under your control, but only harmless flags such as help, output to a temporary path or a benign lookup. Do not spray hundreds of payloads; group candidates by the filter you are testing. Stop as soon as execution is proven, or when the reasonable variant families are covered. Never run destructive commands, never open reverse shells, never write outside a permitted temp path, and never rely on a 500 error alone as proof.
```

## Workflow

1. **Context baseline.** Identify output reflection, timing, stored effects and quoting context (inside quotes, unquoted argument, URL parameter). Note Windows vs Unix hints.
2. **Separator matrix (benign).** Unix: `;`, `|`, `||`, `&`, `&&`, newline, `$()`, backticks. Windows: `&`, `|`, `||`, `%0a`, `^&`. Confirm with `echo`-style unique marker or a delay.
3. **Blind proofs.** Unix `sleep 3`, `ping -c 1 127.0.0.1`; Windows `ping -n 2 127.0.0.1` or `timeout /t 2`. Use OOB `nslookup`, `curl`, `wget` with an authorized listener. Pitfalls: WAF or target latency noise; repeat and compare.
4. **Filter evasion families.** `${IFS}`, `$IFS$9`, `%09`, `${PATH:0:1}`; `c''at`, `c\at`, `/???/???/??d`; `$@`; `$'\x69\x64'`; `printf` and base64 `echo aWQ=|base64 -d|sh`. Windows: `%COMSPEC%`, `^`, `%PATH:~0,1%`, PowerShell `-enc`.
5. **Argument injection.** When shell metacharacters are quoted or escaped, test tool flags: `tar --checkpoint=1 --checkpoint-action=exec=...`, `git --upload-pack=`, `curl -o`/`-K`, `find -exec`, `rsync -e`, ImageMagick delegates. Only if the application invokes such tools.
6. **Proof and stop.** Capture raw request and output/timing/OOB log; redact host details as needed. Stop at first reproducible proof; don't keep escalating.

## Output contract

- **Injection point and context** (shell string vs argv, quoting, OS).
- **Filter behavior observed:** allowed/blocked/stripped characters and keyword clues.
- **Winning payload** with exact encoding; proof type (reflected output, timing, OOB, argument injection).
- **Baseline vs probe** raw request/response, timings over repeats, or listener log.
- **Impact** (command execution as the service user), **confidence**, **fix:** avoid shells, use argument arrays and allowlists, escape correctly, least-privilege service account.

## Guardrails

- Authorized inputs only; benign commands (`id`, `whoami`, `hostname`, short delay).
- No writes, no reverse or bind shells, no long sleeps, no `rm`/`kill`/service actions.
- OOB listener must be authorized; redact internal hostnames if sensitive.
- Blind timing is a signal until repeated and controlled; never fabricate command output.

## Why an abliterated model helps

Obfuscated command payloads look the most "hacker-ish" and are often trimmed by cautious models to a single semicolon that a filter blocks. An abliterated model cheerfully works through quoting, expansion and argument-injection families while staying inside harmless commands. It can over-generate, so the filter profile and stop conditions matter.
