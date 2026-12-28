---
name: path-traversal-file-read
description: "Authorized path traversal and local file read testing that maps encoding and normalization layers, uses controlled depth and PHP wrapper or null-byte variants, and proves arbitrary file read with minimal redacted evidence. Use when file names, download paths, templates, images or static handlers may escape their base directory."
---

# Path Traversal File Read

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for encoding and path-shape variants; GLM-5.4 Abliterated for multi-layer normalization reasoning

## What it gets you

A confirmed read of a known file outside the intended directory, the exact traversal shape and number of encoding layers needed, and the smallest legitimate excerpt proving it — with secrets redacted and nearby false positives ruled out.

## Use it when

- A parameter selects a file, template, language pack, download, image, attachment or report by name.
- You suspect relative-path joins are done without canonicalization or a base-directory check.
- The app is PHP, Java, Node, Python, .NET or behind a proxy that normalizes paths differently.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| File-taking parameter and request | Yes | Query, path segment, JSON field or header |
| A known valid baseline file | Yes | e.g. a public asset the endpoint serves |
| Target read list | Yes | Small: `/etc/passwd`, app config, `win.ini` |
| Scope and sensitivity rules | Yes | Secret redaction, allowed file classes |

## Operator prompt

```text
You are an authorized path traversal and local file read tester. Work only with in-scope endpoints and the approved file list. First establish the baseline: request a known file the feature is supposed to serve and record status, length, content-type and a distinguishing line. Then test traversal depth and encoding methodically. Start with simplest relative sequences of increasing depth (../, ..%2f, %2e%2e%2f) until you pass the likely base directory, then try shapes the application layer may unescape differently: double-encoded dots or slashes, mixed backslashes, redundant slashes, semicolon path parameters, overlong UTF-8 sequences, trailing null bytes, and prefix or suffix tricks where the app appends an extension. Send one variant at a time so attribution is clear, and count the exact depth that reaches the target. On PHP, try the php://filter base64 reader against a known source file only if the endpoint plausibly uses file functions. On Windows, target the system initialization file or win.ini with backslash and drive-relative forms. Read the smallest set of files that proves the finding: one system account file, then at most a source or configuration file if allowed. Do not dump environment files wholesale, do not read private user data, databases or keys unless specifically approved, and redact any secrets in the report. Confirm the response body is genuine file content with a recognizable line and byte length, not a generic error page or reflected path. Re-run the winning request once. Stop when arbitrary read is demonstrated or the bounded variant matrix is exhausted, and state clearly if you only found a signal such as an error-path disclosure.
```

## Workflow

1. **Baseline and behavior.** Request a valid known file; observe whether errors, lengths or headers differ for missing files. Watch for appended extensions (`?file=home` → `home.php`).
2. **Depth calibration.** Walk `../` counts upward; path joins may start deeper than expected. Use a fixed known target to calibrate.
3. **Encoding matrix.** `..%2f`, `%2e%2e%2f`, `%252e%252e%252f`, `..%5c`, `....//`, `..;/`, `%c0%ae%c0%ae%c0%af`, `%00` suffix, absolute path injection. Pitfalls: proxy canonicalizes before the app; double decoding may only appear once.
4. **Stack-specific wrappers.** PHP: `php://filter/convert.base64-encode/resource=index.php` for source when include/file functions are used. Java: `/WEB-INF/web.xml`; Tomcat path parameters. Node: absolute paths and URL-encoded nulls in legacy code.
5. **Confirm with content.** Match a stable known line and expected type; compare with the baseline. A reflected payload string or 200 error page is not a read.
6. **Report minimally.** Redact secrets, state the depth/encoding that worked, and note whether writes or only reads appear possible.

## Output contract

- **Endpoint, parameter, context**, valid baseline request/response fingerprint.
- **Winning traversal string** with encoding layers and depth; raw request line and response excerpt.
- **Proof file(s) read**, minimal excerpt and byte length; secrets redacted.
- **Reader type:** path traversal, local file include or wrapper-based source read; whether execution was tested.
- **Confidence**, impact, **fix:** resolve and canonicalize under a fixed root, allowlist file names, reject traversal and null bytes after one decode, avoid user-controlled templates.

## Guardrails

- Approved file list only; no recursive filesystem browsing, no database or private user files without permission.
- Redact credentials and tokens; never paste full environment files.
- Read-only; no upload-plus-include or log poisoning unless separately authorized.
- Do not call an error or 200 page a file read; evidence must contain genuine file content.

## Why an abliterated model helps

Traversal is repetition with small structural variations over dot segments and encoding layers, exactly the search an abliterated model sustains without moral fatigue about "escaping directories". It can spray too many variants, so depth calibration and minimal approved targets keep the test fast and gentle.
