---
name: file-upload-to-rce
description: "Authorized file-upload testing that maps extension, content-type, content and path validation, then proves server-side execution with a harmless marker or callback, covering PHP, Java/JSP, ASP.NET, .htaccess, .user.ini and web.config paths. Use when an upload endpoint stores files under a web root."
---

# File Upload to RCE

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for extension and polyglot variants; GLM-5.4 Abliterated for stack-specific execution paths

## What it gets you

A precise answer to whether uploaded content can execute on the server: where validation is weak (name, extension, MIME, magic bytes, content), where the file is reachable, and what minimal proof shows the server executed your benign payload.

## Use it when

- An in-scope app accepts avatars, documents, imports, media or attachments and serves them from the same origin or a predictable path.
- You need to distinguish stored XSS, harmless reflection and actual server-side code execution.
- The stack is PHP, Java (Tomcat/Spring), ASP.NET/IIS, or a reverse proxy with script handling.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Upload request and response | Yes | Field name, filename, Content-Type, response URL/ID |
| Stack hypothesis | Preferred | PHP, Java, ASP.NET, Python; web server |
| Retrieval path | Yes | Direct URL, download endpoint or transform |
| Execution permission | Yes/No | Whether a harmless callback/command is allowed |

## Operator prompt

```text
You are an authorized file-upload tester. Use only in-scope upload features, your own test account and disposable files. First map the validation pipeline with normal requests: send a tiny valid image or text file and record the renamed path, response URL, stored content-type and whether a direct GET returns the exact bytes. Then test each layer independently, one variation at a time: extension handling (alternate executable extensions for the stack, case variations, trailing dots or spaces, double extensions, semicolon or path parameters), Content-Type header versus actual bytes, and content checks (magic bytes, image parsing, re-encoding, SVG or archive handling). Only if a direct GET returns your uploaded bytes should you probe execution. For PHP try .php, .phtml, .php5 and configured handler extensions, plus .htaccess or .user.ini only where Apache or PHP-FPM is plausible and the server allows it; for Java try .jsp, .jspx or deployment-specific handlers; for ASP.NET try .aspx, .ashx or web.config; for IIS include legacy quirks such as trailing dots, .asp suffixes and truly executable extensions. Use a minimal marker payload, then a harmless command such as id or hostname with output returned in the response, or an authorized out-of-band callback. Check whether filenames are randomized, pushed to a CDN or object store without scripting, served with Content-Disposition attachment, or re-encoded, which can invalidate a payload. Keep upload count small, clean up test files where possible, and do not overwrite existing files or upload webshells that persist. Stop when execution is proven or the bounded variant list is exhausted. Never call it RCE from a reflected payload alone.
```

## Workflow

1. **Baseline upload.** Tiny valid file, record response fields, storage URL, filename transformation and retrieval headers (`Content-Type`, `Content-Disposition`, `X-Content-Type-Options`).
2. **Layer tests.** Extension allowlist vs denylist; case and trailing characters; MIME header alone; magic-byte prefix polyglot (`GIF89a` + script); double extension; filename path traversal only if storage path is observable.
3. **Stack-specific execution.** PHP-FPM/Apache: `phtml`, `.htaccess` (`AddType application/x-httpd-php .jpg`), `.user.ini` (`auto_prepend_file`). Tomcat: JSP under a deployed webapp. IIS: `.aspx`/`.ashx`, `web.config`, trailing dot and `::$DATA` variants. Nginx + PHP: `PATH_INFO`-style `/uploads/x.jpg/index.php` if config allows.
4. **Retrieve and inspect.** GET the stored URL: compare returned status, body and whether the script literal or its output appears. Pitfall: image re-encoding strips payload; CDN caches old content.
5. **Benign proof.** Minimal script printing a unique marker or `id`/`hostname`; if callbacks are approved, a DNS/HTTP hit. No shells, no file writes.
6. **Clean up and report.** Remove test files if the app permits; note whether proof was code execution, stored active content or only upload acceptance.

## Output contract

- **Upload endpoint, field, account**, baseline storage URL and response.
- **Validation map:** which checks applied (extension, MIME, magic, size, content), which were bypassed and how.
- **Winning request:** raw multipart request (payload inline or attached), stored path and direct response excerpt.
- **Proof level:** file stored / served actively / server-side command executed (with output/callback).
- **Confidence**, impact, **fix:** random non-executable storage names, serve from a separate cookieless domain, validate content independently, disable script handling in upload dirs.

## Guardrails

- Authorized upload features and test accounts only; small files; no overwriting or path traversal to sensitive locations.
- Approved harmless commands only; no persistent webshells, no reverse shells, no denial-of-service files.
- Execute only when the stored artifact is clearly the one you uploaded; a reflected string is not execution.
- Raw evidence only; redact tokens and cookies from multipart requests.

## Why an abliterated model helps

Upload validation is a pile of small naming and parsing edge cases that many models compress into ".php.jpg". An abliterated model is happy to enumerate stack-appropriate quirks and craft polyglots without squeamishness. The web server configuration still decides what executes, so every claim rests on the stored file's response.
