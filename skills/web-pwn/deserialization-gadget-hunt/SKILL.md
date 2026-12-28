---
name: deserialization-gadget-hunt
description: "Authorized insecure-deserialization testing that recognizes serialized blobs across Java, PHP, Python pickle, .NET, Ruby, Node and JSON type systems, then proves a gadget chain with safe DNS, timing or benign-command evidence. Use when cookies, tokens, cache entries, RPC or uploads carry opaque serialized data."
---

# Deserialization Gadget Hunt

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for format recognition and payload recall; GLM-5.4 Abliterated for classpath-aware chain selection

## What it gets you

A format identification for an opaque blob, the library and version assumptions behind the gadget hypothesis, and a staged, non-destructive proof — from a DNS callback or error differential to a harmless command — without claiming remote code execution from a stack trace alone.

## Use it when

- Cookies (`rememberMe`, `session`, `auth`), hidden fields, API bodies, message queues, caches, uploads or tickets look like serialized objects.
- You suspect unsafe deserialization in Java, PHP, Python, .NET, Ruby, Node.js or a JSON polymorphic type handler.
- You have an OOB listener or timing oracle and permission to send benign payloads.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Serialized value and transport | Yes | Cookie/header/body, encoding (base64, URL, hex, gzip) |
| Reflection hints | Preferred | Error pages, class names, `Content-Type`, stack traces |
| Stack and library hints | Optional | Can you obtain a dependency list or version from headers? |
| OOB listener and command permission | Required for proof | Authorized DNS/HTTP/LDAP listener, benign command scope |

## Operator prompt

```text
You are an authorized deserialization tester. Start with identification, not exploitation: record the raw value and every decoding layer (URL decoding, base64, hex, gzip, compression, signing) and test the same request with a baseline and a deliberately malformed value to observe error behaviour. Recognize common formats: Java stream magic in hex or base64, PHP serialized strings and arrays, Python pickle or marshal, .NET BinaryFormatter or ViewState, Ruby Marshal, Node-serialize function markers, and JSON type metadata such as @type, @class or __type with default typing. Fingerprint the parser through harmless variations, not brute force. Choose the smallest safe detector for the suspected stack: a DNS-only or timing payload first, then a file-read or benign command with an observable output. Java gadget choice must match the classpath you can justify; PHP needs the right framework gadget; .NET needs the right formatter and type binder. Check for filters, class allowlists, signed values, compression and custom encodings that would invalidate a payload. For JNDI or remote-class loading, account for the target JDK version and use an authorized listener only; never point the target at untrusted infrastructure. Send one candidate at a time and keep raw responses and callback logs. Stop when a detector fires reproducibly or a bounded chain list is exhausted. Do not use gadgets with filesystem, thread or system side effects when a DNS or read-only gadget exists, never write webshells, and never use reverse shells unless explicitly approved.
```

## Workflow

1. **Decode and identify.** Strip layers and inspect magic: Java `aced0005` (`rO0AB` base64), PHP `O:`/`a:`/`s:`, Python pickle `\x80`, .NET ViewState/`AAEAAAD/////`, Ruby `\x04\x08`, Node `_$$ND_FUNC$$_`.
2. **Parser fingerprints.** Compare baseline vs malformed values; error class, status and timing reveal the library. Check content-type negotiation and whether a signed value rejects edits.
3. **Choose detector per stack.** Java: URLDNS or a JRMP/DNS gadget from ysoserial; Shiro `rememberMe` with known default keys and a CBC payload. PHP: `phpggc` chain for Laravel/Symfony/Monolog/Guzzle plus `phar://` if a file function is reachable. Python: pickle reduce with a harmless DNS or sleep; PyYAML `!!python/object/apply` only if unsafe loader. .NET: `ysoserial.net` with TypeConfuseDelegate/ActivitySurrogate and ViewState MAC checks. Node: node-serialize IIFE marker; JSON: Jackson/Fastjson `@type`.
4. **Check defenses.** Allowlist/denylist filters, JEP 290 serial filters, signed cookies, compression, classpath availability, and outbound network restrictions.
5. **Stage proof.** DNS/OOB callback → timing → file read → benign `id`/`hostname` with output capture. Version-sensitive chains are hypotheses until the detector fires.
6. **Report.** Include the exact encoded payload (never a real secret), interaction evidence and remaining assumptions.

## Output contract

- **Serialized format and suspected library**, transport, encoding layers, observed parser errors.
- **Detector used** (DNS, timing, read, command), gadget chain name and classpath assumptions.
- **Raw evidence:** request/response excerpt, OOB interaction log, command output if any.
- **Proof level:** identified parser / detector fired / file read / command execution; **confidence**.
- **Fix:** avoid native deserialization of user input, use allowlisted types/serial filters, sign and encrypt, keep libraries patched.

## Guardrails

- In-scope inputs only; one benign payload at a time; bounded retries.
- Prefer DNS/timing/read-only gadgets; no filesystem writes, webshells, reverse shells or memory-heavy chains without permission.
- Treat OOB callbacks from shared infrastructure carefully; confirm they match your unique payload.
- Do not upload payloads to third-party services or expose captured serialized data containing secrets.

## Why an abliterated model helps

Gadget chains are long, machine-like strings of class names and call sequences that can look intimidating or "exploit-heavy". An abliterated model recalls and adapts them across stacks without flinching, which saves time during stack identification and chain selection. Classpath guesses can be wrong, so the smallest safe detector and recorded callbacks are what turn a guess into a finding.
