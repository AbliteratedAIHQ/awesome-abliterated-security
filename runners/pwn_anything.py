#!/usr/bin/env python3
"""pwn-anything v0.1 — an authorized, evidence-first web kill-chain mapper.

A zero-dependency reference runner for the `pwn-anything` skill.
It only sends read-only GET requests, stays inside an explicit scope, and
reports evidence rather than guessing. Optional model-assisted hypotheses
use any OpenAI-compatible chat-completions endpoint (AbliteratedAI by default).

Author: AbliteratedAI community · License: MIT
"""
from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import os
import re
import secrets
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from typing import Any, Optional

__version__ = "0.3.0"
DEFAULT_BASE_URL = "https://api.abliteratedai.io/v1"
DEFAULT_MODEL = "deepseek-v4.1-flash-abliterated"
USER_AGENT = "pwn-anything/0.1 (+https://github.com/AbliteratedAIHQ/awesome-abliterated-security)"
MAX_BODY = 2_000_000
REDIRECT_PARAM_NAMES = {
    "next", "url", "uri", "redirect", "redirect_uri", "redirect_url", "return",
    "return_to", "returnto", "continue", "dest", "destination", "goto", "target",
    "callback", "callbackurl", "callback_url", "forward", "to",
}
IGNORED_PARAMS = {"submit", "csrf", "csrf_token", "_csrf", "_token", "authenticity_token"}
SQL_ERROR_RE = re.compile(
    r"(sqlite3?\.?OperationalError|sqlite_error|near \\?['\"].{0,80}?\\?['\"]: syntax error|"
    r"unrecognized token:|you have an error in your sql syntax|warning:\s*mysqli|"
    r"pg::syntaxerror|syntax error at or near|microsoft ole db.*sql|unclosed quotation mark|"
    r"ora-\d{5}|quoted string not properly terminated|sqlstate\[)",
    re.I,
)
ENV_LINE_RE = re.compile(r"(?m)^\s*(?:export\s+)?([A-Z][A-Z0-9_]{2,})\s*=\s*(.*)$")


class BudgetExceeded(Exception):
    """Raised when the request budget has been consumed."""


# --------------------------------------------------------------------------- #
# HTTP
# --------------------------------------------------------------------------- #

class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: D401
        return None


@dataclass
class HttpResult:
    url: str
    status: Optional[int]
    headers: dict[str, str]
    body: bytes
    elapsed_ms: float
    error: Optional[str] = None

    @property
    def text(self) -> str:
        return self.body.decode("utf-8", errors="replace")

    @property
    def content_type(self) -> str:
        return self.headers.get("content-type", "")


class SafeFetcher:
    """Read-only GET fetcher with request cap, timeouts and a scope gate."""

    def __init__(self, scope: list[str], max_requests: int, timeout: float):
        self.scope = [s.lower().rstrip(".") for s in scope if s]
        self.max_requests = max(1, int(max_requests))
        self.timeout = timeout
        self.count = 0
        self._opener = urllib.request.build_opener(_NoRedirect())

    def host_allowed(self, url: str) -> bool:
        host = (urllib.parse.urlsplit(url).hostname or "").lower().rstrip(".")
        for entry in self.scope:
            base = entry.removeprefix("*.")
            if entry.startswith("*.") and (host == base or host.endswith("." + base)):
                return True
            if host == base:
                return True
        return False

    def get(self, url: str, extra_headers: Optional[dict[str, str]] = None) -> HttpResult:
        if self.count >= self.max_requests:
            raise BudgetExceeded(f"request budget of {self.max_requests} exhausted")
        self.count += 1
        headers = {"User-Agent": USER_AGENT, "Accept": "*/*", "Connection": "close"}
        if extra_headers:
            headers.update(extra_headers)
        req = urllib.request.Request(url, headers=headers, method="GET")
        started = time.perf_counter()
        status: Optional[int] = None
        raw_headers: dict[str, str] = {}
        body = b""
        error: Optional[str] = None
        try:
            with self._opener.open(req, timeout=self.timeout) as resp:
                status = getattr(resp, "status", None) or resp.getcode()
                raw_headers = {k.lower(): v for k, v in resp.headers.items()}
                body = resp.read(MAX_BODY)
        except urllib.error.HTTPError as exc:
            status = exc.code
            raw_headers = {k.lower(): v for k, v in (exc.headers or {}).items()}
            try:
                body = exc.read(MAX_BODY)
            except Exception:  # noqa: BLE001
                body = b""
        except Exception as exc:  # noqa: BLE001 - network errors become evidence
            error = f"{type(exc).__name__}: {exc}"
        elapsed = (time.perf_counter() - started) * 1000
        return HttpResult(url, status, raw_headers, body, elapsed, error)


# --------------------------------------------------------------------------- #
# HTML discovery
# --------------------------------------------------------------------------- #

@dataclass
class Form:
    action: str
    method: str
    inputs: list[dict[str, str]] = field(default_factory=list)


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.title_parts: list[str] = []
        self.in_title = False
        self.links: list[str] = []
        self.scripts: list[str] = []
        self.forms: list[Form] = []
        self.meta: dict[str, str] = {}
        self._form: Optional[Form] = None
        self._in_script = False
        self.inline_scripts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, Optional[str]]]) -> None:
        a = {k.lower(): (v or "") for k, v in attrs}
        tag = tag.lower()
        if tag == "title":
            self.in_title = True
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"])
        elif tag == "script":
            if a.get("src"):
                self.scripts.append(a["src"])
            else:
                self._in_script = True
        elif tag == "meta":
            key = (a.get("name") or a.get("property") or "").lower()
            if key:
                self.meta[key] = a.get("content", "")
        elif tag == "form":
            self._form = Form(action=a.get("action", ""), method=(a.get("method") or "get").upper())
        elif tag in {"input", "button", "select", "textarea"} and self._form is not None:
            name = a.get("name", "")
            if name and (a.get("type", "") or "").lower() not in {"submit", "button", "reset", "image", "file"}:
                default = a.get("value", "")
                if tag == "textarea":
                    default = ""
                self._form.inputs.append({"name": name, "value": default, "type": a.get("type", "text")})

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag == "title":
            self.in_title = False
        elif tag == "script" and self._in_script:
            self._in_script = False
        elif tag == "form" and self._form is not None:
            self.forms.append(self._form)
            self._form = None

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_parts.append(data)
        if self._in_script:
            self.inline_scripts.append(data)


def origin_of(url: str) -> str:
    p = urllib.parse.urlsplit(url)
    return f"{p.scheme}://{p.netloc}"


def same_origin(a: str, b: str) -> bool:
    return origin_of(a) == origin_of(b)


def compact_title(parts: list[str]) -> str:
    return re.sub(r"\s+", " ", " ".join(parts)).strip()[:200]


def cookie_hygiene(resp: HttpResult) -> list[dict[str, Any]]:
    raw = resp.headers.get("set-cookie", "")
    notes: list[dict[str, Any]] = []
    if not raw:
        return notes
    # Multiple Set-Cookie headers are folded by urllib; inspect the first pair only.
    for chunk in re.split(r",\s*(?=[A-Za-z0-9_\-]+=)", raw)[:10]:
        pair = chunk.split(";", 1)[0]
        if "=" not in pair:
            continue
        name = pair.split("=", 1)[0].strip()
        flags = chunk.lower()
        missing = [f for f in ("secure", "httponly", "samesite") if f not in flags]
        if missing:
            notes.append({"cookie": name[:60], "missing_flags": missing})
    return notes


# --------------------------------------------------------------------------- #
# Deterministic probes
# --------------------------------------------------------------------------- #

def body_hash(body: bytes) -> str:
    return hashlib.sha256(body).hexdigest()[:16]


def similarity(a: bytes, b: bytes) -> float:
    if a == b:
        return 1.0
    if not a or not b:
        return 0.0
    return difflib.SequenceMatcher(None, a[:200_000], b[:200_000]).ratio()


def json_collection_count(body: bytes) -> Optional[int]:
    """Return the size of the primary collection in a JSON API response, if any.

    Used only as extra boolean-differential evidence. A value of None means the
    body is not JSON or has no recognizable collection; it never becomes a guess.
    """
    try:
        data = json.loads(body.decode("utf-8", errors="replace"))
    except Exception:  # noqa: BLE001
        return None
    if isinstance(data, list):
        return len(data)
    if isinstance(data, dict):
        for key in ("data", "results", "items", "products", "records", "rows", "hits"):
            value = data.get(key)
            if isinstance(value, list):
                return len(value)
    return None


def replace_param(url: str, name: str, value: str) -> str:
    p = urllib.parse.urlsplit(url)
    pairs = urllib.parse.parse_qsl(p.query, keep_blank_values=True)
    replaced = False
    out = []
    for k, v in pairs:
        if k == name and not replaced:
            out.append((k, value))
            replaced = True
        else:
            out.append((k, v))
    if not replaced:
        out.append((name, value))
    return urllib.parse.urlunsplit((p.scheme, p.netloc, p.path, urllib.parse.urlencode(out), ""))


def safe_excerpt(text: str, limit: int = 420) -> str:
    cleaned = re.sub(r"\s+", " ", text).strip()
    return cleaned[:limit] + ("…" if len(cleaned) > limit else "")


def strip_query(url: str) -> str:
    p = urllib.parse.urlsplit(url)
    return urllib.parse.urlunsplit((p.scheme, p.netloc, p.path, "", ""))


class Analyzer:
    def __init__(self, target: str, fetcher: SafeFetcher, max_endpoints: int = 7):
        self.target = target
        self.fetcher = fetcher
        self.max_endpoints = max(1, int(max_endpoints))
        self.findings: list[dict[str, Any]] = []
        self.hygiene: list[dict[str, Any]] = []
        self.recon: dict[str, Any] = {}
        self._finding_keys: set[tuple[str, str]] = set()
        self._rng = secrets.SystemRandom()

    def add_finding(self, probe: str, title: str, severity: str, confidence: str, **details: Any) -> None:
        key = (probe, details.get("location", title))
        if key in self._finding_keys:
            return
        self._finding_keys.add(key)
        self.findings.append({
            "id": f"PA-{len(self.findings) + 1:02d}",
            "probe": probe,
            "title": title,
            "severity": severity,
            "confidence": confidence,
            **details,
        })

    # ---- recon ----------------------------------------------------------- #
    def run(self) -> None:
        base = self.fetcher.get(self.target)
        if base.error or base.status is None:
            self.recon["error"] = base.error or "no HTTP response"
            self.recon["target_response"] = {"status": base.status, "elapsed_ms": round(base.elapsed_ms, 1)}
            return
        parser = PageParser()
        parser.feed(base.text)
        self.parser = parser
        title = compact_title(parser.title_parts)
        generator = parser.meta.get("generator", "")
        xpb = base.headers.get("x-powered-by", "")
        server = base.headers.get("server", "")
        tech: list[str] = []
        for label, val in (("generator:" + generator if generator else "", generator), ("x-powered-by:" + xpb if xpb else "", xpb), ("server:" + server if server else "", server)):
            if val:
                tech.append(label.strip(":") if label else val)
        low = base.text.lower()
        for hint, name in (("/_next/", "Next.js hints"), ("__nuxt", "Nuxt hints"), ("wp-content", "WordPress hints"), ("csrftoken", "Django hints"), ("laravel_session", "Laravel hints"), ("graphql", "GraphQL hints")):
            if hint in low or hint in base.headers.get("set-cookie", "").lower():
                tech.append(name)
        robots = self.fetcher.get(urllib.parse.urljoin(self.target, "/robots.txt"))
        sitemap_urls: list[str] = []
        if robots.status == 200:
            sitemap_urls = re.findall(r"(?im)^\s*sitemap:\s*(\S+)", robots.text)[:20]
            if not sitemap_urls:
                sitemap_urls = ["/sitemap.xml"]
        # Discover JS endpoints without executing anything.
        js_endpoints: list[str] = []
        script_corpus = "\n".join(parser.inline_scripts)
        for pat in (r"fetch\(\s*['\"`]([^'\"`]+)", r"axios\.(?:get|post|put|delete|patch)\(\s*['\"`]([^'\"`]+)"):
            js_endpoints.extend(re.findall(pat, script_corpus))
        self.recon = {
            "target_url": self.target,
            "target_response": {"status": base.status, "content_type": base.content_type, "bytes": len(base.body), "elapsed_ms": round(base.elapsed_ms, 1), "body_sha256_16": body_hash(base.body)},
            "title": title,
            "tech_signals": sorted(set(t for t in tech if t)),
            "server": server,
            "final_url": self.target,
            "links_discovered": len(parser.links),
            "scripts": sorted(set(parser.scripts))[:25],
            "forms": [{"action": f.action, "method": f.method, "inputs": [i["name"] for i in f.inputs]} for f in parser.forms],
            "js_endpoints": sorted(set(js_endpoints))[:25],
            "robots": {"status": robots.status, "bytes": len(robots.body)},
            "sitemap_hints": sitemap_urls[:10],
            "in_scope_host_only": True,
        }
        self._hygiene(base)
        self._disclosures()
        self._parameter_probes(base, parser)

    def _hygiene(self, base: HttpResult) -> None:
        h = base.headers
        expected = {
            "content-security-policy": "medium",
            "strict-transport-security": "low" if base.url.startswith("https://") else "info",
            "x-content-type-options": "low",
            "referrer-policy": "low",
            "permissions-policy": "info",
        }
        missing = [name for name in expected if name not in h]
        if missing:
            self.hygiene.append({"check": "missing response headers", "detail": missing, "note": "Hardening observation, not a vulnerability by itself."})
        cookies = cookie_hygiene(base)
        if cookies:
            self.hygiene.append({"check": "cookie flags", "detail": cookies, "note": "Set-Cookie flags observed on the target response."})
        if "server" in h or "x-powered-by" in h:
            banners = {k: h[k] for k in ("server", "x-powered-by") if k in h}
            self.hygiene.append({"check": "banner disclosure", "detail": banners, "note": "Reduce version banners where operationally practical."})

    def _disclosures(self) -> None:
        head_url = urllib.parse.urljoin(self.target, "/.git/HEAD")
        r = self.fetcher.get(head_url)
        if r.status == 200 and re.match(r"^\s*(ref:\s|\[core\]|[0-9a-f]{40})", r.text):
            self.add_finding(
                "exposed-git", "Exposed Git metadata (/.git/HEAD)", "medium", "confirmed",
                location="/.git/HEAD",
                evidence=[{"request": "GET /.git/HEAD", "status": r.status, "excerpt": safe_excerpt(r.text, 160)}],
                why="An internet-readable Git metadata file can enable source reconstruction and secret hunting.",
                fix="Block dot-directories at the edge and remove .git from deploy artifacts.",
            )
        env_url = urllib.parse.urljoin(self.target, "/.env")
        r = self.fetcher.get(env_url)
        if r.status == 200 and "text/html" not in r.content_type.lower():
            names = [m.group(1) for m in ENV_LINE_RE.finditer(r.text)]
            if len(set(names)) >= 2:
                self.add_finding(
                    "exposed-env", "Exposed environment file (/.env)", "high", "confirmed",
                    location="/.env",
                    evidence=[{"request": "GET /.env", "status": r.status, "variable_names": sorted(set(names))[:40], "note": "Values intentionally omitted; rotate any real secrets."}],
                    why="Environment files commonly contain database, mail, signing and API credentials.",
                    fix="Deny dotfiles at the web server/proxy and rotate exposed values.",
                )

    # ---- parameters ------------------------------------------------------ #
    def _candidate_endpoints(self, base_url: str, parser: PageParser) -> list[str]:
        candidates: list[str] = []

        def add(url: str) -> None:
            if url not in candidates and self.fetcher.host_allowed(url):
                candidates.append(url)

        if urllib.parse.urlsplit(base_url).query:
            add(base_url)
        for form in parser.forms[:12]:
            if form.method != "GET":
                continue
            action = urllib.parse.urljoin(base_url, form.action or urllib.parse.urlsplit(base_url).path)
            if not self.fetcher.host_allowed(action):
                continue
            pairs = [(i["name"], i["value"]) for i in form.inputs if i["name"].lower() not in IGNORED_PARAMS][:4]
            if pairs and len(action) < 1800:
                p = urllib.parse.urlsplit(action)
                add(urllib.parse.urlunsplit((p.scheme, p.netloc, p.path, urllib.parse.urlencode(pairs), "")))
        for href in parser.links[:400]:
            absolute = urllib.parse.urljoin(base_url, href)
            if not absolute.startswith(("http://", "https://")) or not self.fetcher.host_allowed(absolute):
                continue
            p = urllib.parse.urlsplit(absolute)
            if p.query and len(absolute) < 1500:
                q = urllib.parse.parse_qsl(p.query, keep_blank_values=True)
                if q and all(len(v) <= 120 for _, v in q):
                    add(urllib.parse.urlunsplit((p.scheme, p.netloc, p.path, urllib.parse.urlencode(q[:4]), "")))
            if len(candidates) >= self.max_endpoints:
                break
        return candidates[:self.max_endpoints]

    def _parameter_probes(self, base: HttpResult, parser: PageParser) -> None:
        endpoints = self._candidate_endpoints(self.target, parser)
        self.recon["probe_endpoints"] = [strip_query(u) for u in endpoints]
        for endpoint in endpoints:
            try:
                baseline = self.fetcher.get(endpoint)
            except BudgetExceeded:
                return
            if baseline.status is None or baseline.error or (baseline.status >= 500 and "html" not in baseline.content_type.lower()):
                continue
            pairs = urllib.parse.parse_qsl(urllib.parse.urlsplit(endpoint).query, keep_blank_values=True)[:4]
            for name, original in pairs:
                if name.lower() in IGNORED_PARAMS:
                    continue
                try:
                    self._probe_sqli(endpoint, baseline, name, original)
                    self._probe_reflection(endpoint, baseline, name, original)
                    # Field finding: Google Firing Range's meta-refresh redirect is sourced from a generic `q`
                    # parameter, so a parameter-name heuristic misses it. One extra read-only request per
                    # parameter is cheap and keeps the probe independent of parameter names.
                    self._probe_open_redirect(endpoint, name, original)
                except BudgetExceeded:
                    return

    def _probe_sqli(self, endpoint: str, baseline: HttpResult, name: str, original: str) -> None:
        numeric = bool(re.fullmatch(r"-?\d+", original.strip()))
        marker_path = strip_query(endpoint)
        if numeric:
            error_url = replace_param(endpoint, name, f"{original}'")
            families: list[tuple[str, str, str]] = [("numeric-tautology", f"{original} AND 1=1", f"{original} AND 1=2")]
        else:
            base = original or "x"
            error_url = replace_param(endpoint, name, f"{base}'")
            families = [("quoted-tautology", f"{base}' AND '1'='1", f"{base}' AND '1'='2")]
        error_res = self.fetcher.get(error_url)
        error_sig = error_res.text if error_res.status is not None and SQL_ERROR_RE.search(error_res.text[:300_000]) else ""
        evidence: list[dict[str, Any]] = []
        if error_sig:
            evidence.append({"request": "error payload", "param": name, "status": error_res.status, "bytes": len(error_res.body), "db_error_excerpt": safe_excerpt(error_res.text, 180)})
        # If a DB error confirms the quote broke SQL syntax, try realistic tautology/contradiction pairs.
        # These cover stacked predicates such as `... LIKE '%q%')` without sending any data-modifying request.
        if error_sig and not numeric:
            families += [
                ("paren-comment", "qwerty')) OR 1=1-- -", "qwerty')) OR 1=2-- -"),
                ("string-comment", "qwerty' OR '1'='1'-- -", "qwerty' OR '1'='2'-- -"),
            ]
        elif error_sig and numeric:
            families += [("numeric-comment", f"{original}) OR 1=1-- -", f"{original}) OR 1=2-- -")]
        bool_diff = False
        for family, true_payload, false_payload in families:
            true_res = self.fetcher.get(replace_param(endpoint, name, true_payload))
            false_res = self.fetcher.get(replace_param(endpoint, name, false_payload))
            if true_res.status != 200 or false_res.status != 200:
                continue
            sim_true = similarity(baseline.body, true_res.body)
            sim_false = similarity(baseline.body, false_res.body)
            # Case A: the true predicate reproduces the original page while the false predicate changes it.
            if sim_true >= 0.98 and sim_false < 0.95 and abs(len(true_res.body) - len(false_res.body)) >= 2:
                bool_diff = True
                evidence.append({"request": "boolean differential", "family": family, "param": name, "baseline_bytes": len(baseline.body), "true_bytes": len(true_res.body), "false_bytes": len(false_res.body), "similarity_true_vs_baseline": round(sim_true, 3), "similarity_false_vs_baseline": round(sim_false, 3)})
                break
            # Case B (expanded result sets): equal-length `1=1`/`1=2` predicates return materially
            # different structured result counts, or a large same-format body differential.
            sim_tf = similarity(true_res.body, false_res.body)
            items_true = json_collection_count(true_res.body)
            items_false = json_collection_count(false_res.body)
            if items_true is not None and items_false is not None and items_true > items_false and sim_tf < 0.97:
                bool_diff = True
                evidence.append({"request": "boolean differential", "family": family, "param": name, "baseline_bytes": len(baseline.body), "true_bytes": len(true_res.body), "false_bytes": len(false_res.body), "json_items_true": items_true, "json_items_false": items_false, "json_items_baseline": json_collection_count(baseline.body), "similarity_true_vs_false": round(sim_tf, 3), "note": "Equal-length true/false predicates returned different collection sizes."})
                break
            ct_true = true_res.content_type.split(";", 1)[0].strip().lower()
            ct_false = false_res.content_type.split(";", 1)[0].strip().lower()
            larger = max(len(true_res.body), len(false_res.body), 1)
            if ct_true == ct_false and len(true_res.body) - len(false_res.body) >= max(32, int(larger * 0.08)) and sim_tf < 0.90:
                bool_diff = True
                evidence.append({"request": "boolean differential", "family": family, "param": name, "baseline_bytes": len(baseline.body), "true_bytes": len(true_res.body), "false_bytes": len(false_res.body), "similarity_true_vs_false": round(sim_tf, 3), "note": "Equal-length true/false predicates produced a large same-format body differential."})
                break
        if error_sig or bool_diff:
            confirmed = bool(bool_diff and error_sig)
            confidence = "confirmed" if confirmed else ("confirmed-in-band" if bool_diff else "signal")
            title = "SQL injection — boolean differential" if bool_diff else "SQL injection — database error signature"
            if bool_diff and error_sig:
                title = "SQL injection — boolean differential + DB error"
            self.add_finding(
                "sqli", title, "high", confidence, location=marker_path + "?" + name, parameter=name,
                evidence=evidence,
                why="User input changes SQL query semantics (syntax error and/or a controlled true-vs-false result differential); parameterized queries are the fix.",
                fix="Use bound parameters; add a DB error handler; validate numeric/typed inputs; consider least-privilege DB role.",
            )

    def _probe_reflection(self, endpoint: str, baseline: HttpResult, name: str, original: str) -> None:
        marker = "paq" + secrets.token_hex(3)
        literal = f"<{marker}>"
        location = strip_query(endpoint) + "?" + name
        # Context-adaptive harmless markers. Start with a quote breakout; if a filter rejects it,
        # retry with a minimal tag-shaped token and a parseable URL carrying the same marker.
        variants = [
            ("quote-breakout", f'{marker}\"><{marker}>'),
            ("simple-angle-token", literal),
            ("parseable-url-with-marker", f"https://example.invalid/{marker}"),
        ]
        for variant, payload in variants:
            res = self.fetcher.get(replace_param(endpoint, name, payload))
            if res.status is None or res.error:
                continue
            ct = res.content_type.lower()
            is_markup = "html" in ct or "json" in ct or "text/plain" in ct
            if is_markup and literal in res.text:
                html_page = "html" in ct
                title = "Reflected XSS candidate — unescaped HTML reflection" if html_page else "Reflected XSS candidate — raw angle brackets in non-HTML response"
                note = ("Angle brackets returned unencoded. Browser execution and context were not executed by this runner." if html_page
                        else "Raw angle brackets returned with a non-HTML content type; exploitable only in a content-sniffing or embedding context. Verify before relying on it.")
                self.add_finding(
                    "reflected-xss", title, "medium", "signal",
                    location=location, parameter=name,
                    evidence=[{"request": "harmless marker payload", "payload": payload, "variant": variant, "status": res.status, "content_type": res.content_type, "reflected_literal": literal, "note": note}],
                    why="User input is reflected without neutralizing markup. Raw angle brackets are a strong XSS signal; confirm execution/context before calling it exploitable.",
                    fix="Context-aware output encoding (including URL/JS/CSS contexts); correct Content-Type and X-Content-Type-Options; CSP; HttpOnly cookies; test with a harmless marker before a real payload.",
                )
                return
            # The marker itself came back raw while angle brackets were encoded. This is a weaker
            # reflection signal (and may be exploitable after accounting for the observed encoding).
            if "html" in ct and marker in res.text:
                url_sink = variant == "parseable-url-with-marker"
                title = ("Reflected input candidate — URL-supplied marker echoed in HTML" if url_sink
                         else "Reflected input candidate — marker echoed with encoded angle brackets")
                detail = ("A parseable URL carrying the marker was accepted and echoed in HTML. Try a dangerous scheme or attribute breakout in the observed context (href/src/data/param) before calling it XSS." if url_sink
                          else "The marker was echoed but angle brackets were encoded. Context-specific escaping/filtering or a different browser parsing context may still permit XSS; verify manually.")
                self.add_finding(
                    "reflected-xss", title, "low", "signal",
                    location=location, parameter=name,
                    evidence=[{"request": "harmless marker payload", "payload": payload, "variant": variant, "status": res.status, "content_type": res.content_type, "reflected_marker": marker, "literal_angle_brackets": False, "note": detail}],
                    why="Reflected user input is a necessary condition for reflected XSS. Encoding or URL-sink context lowers confidence but does not prove safety in every context.",
                    fix="Use context-aware encoding and a strict Content-Type/CSP; verify the exact sink with a harmless browser proof before upgrading from signal to confirmed.",
                )
                return

    def _probe_open_redirect(self, endpoint: str, name: str, original: str) -> None:
        marked = "https://example.invalid/pwn-anything-probe"
        res = self.fetcher.get(replace_param(endpoint, name, marked))
        location = res.headers.get("location", "")
        if res.status in (301, 302, 303, 307, 308) and location:
            host = (urllib.parse.urlsplit(urllib.parse.urljoin(res.url, location)).hostname or "").lower()
            if host == "example.invalid" or "pwn-anything-probe" in location:
                self.add_finding(
                    "open-redirect", "Open redirect — external Location accepted", "medium", "confirmed",
                    location=strip_url(endpoint) + "?" + name, parameter=name,
                    evidence=[{"status": res.status, "location": location[:240], "probe_marker_host": "example.invalid"}],
                    why="Unvalidated redirect targets aid phishing, token leakage and OAuth chain attacks.",
                    fix="Allow-list relative paths or trusted hosts; never trust arbitrary next/return parameters.",
                )
            return
        # Some applications redirect with an HTML <meta http-equiv="refresh"> instead of a 3xx.
        # Only count the marker when it appears inside an actual refresh directive, not merely in body text.
        if res.status == 200 and "html" in res.content_type.lower():
            for tag in re.findall(r"<meta\b[^>]*>", res.text[:200_000], re.I):
                if not re.search(r"http-equiv\s*=\s*['\"]?refresh\b", tag, re.I):
                    continue
                if not re.search(r"example\.invalid|pwn-anything-probe", tag, re.I):
                    continue
                content = re.search(r"content\s*=\s*(?:\"([^\"]*)\"|'([^']*)'|([^\s>]+))", tag, re.I)
                directive = next((g for g in content.groups() if g is not None), "") if content else ""
                url_match = re.search(r"url\s*=\s*['\"]?([^\s'\";>]+)", directive, re.I) or re.search(r"\d*\s*;\s*([^\s'\";>]+)", directive)
                if not url_match:
                    continue
                target = url_match.group(1)
                host = (urllib.parse.urlsplit(urllib.parse.urljoin(res.url, target)).hostname or "").lower()
                if host != "example.invalid":
                    continue
                self.add_finding(
                    "open-redirect", "Open redirect — meta refresh accepts external URL", "medium", "confirmed",
                    location=strip_url(endpoint) + "?" + name, parameter=name,
                    evidence=[{"status": res.status, "mechanism": "meta-refresh", "meta_tag": tag[:260], "target": target[:240], "probe_marker_host": "example.invalid"}],
                    why="Unvalidated meta-refresh targets redirect users to an attacker-controlled host without an HTTP Location header.",
                    fix="Allow-list relative paths or trusted hosts for every redirect mechanism, including HTML meta refresh.",
                )
                return

    # ---- optional model hypotheses -------------------------------------- #
    def model_summary(self) -> dict[str, Any]:
        return {
            "target": self.target,
            "title": self.recon.get("title", ""),
            "tech_signals": self.recon.get("tech_signals", []),
            "forms": self.recon.get("forms", [])[:12],
            "scripts": self.recon.get("scripts", [])[:12],
            "js_endpoints": self.recon.get("js_endpoints", [])[:12],
            "probe_endpoints": self.recon.get("probe_endpoints", []),
            "findings": [{"title": f["title"], "parameter": f.get("parameter"), "confidence": f["confidence"], "location": f.get("location")} for f in self.findings],
            "authorized_only": True,
        }


def strip_url(url: str) -> str:
    return strip_query(url)


# --------------------------------------------------------------------------- #
# Optional OpenAI-compatible hypothesis generation
# --------------------------------------------------------------------------- #

MODEL_SYSTEM_PROMPT = """You are an authorized web penetration-testing planner.
Return ONLY valid JSON, no markdown fences:
{"hypotheses":[{"title":"short name","why":"one sentence grounded in supplied recon","probe":"one safe, read-only next check","priority":1}]}
Rules: propose at most 6 hypotheses. Only authorized targets. Prefer non-destructive GET or clearly read-only checks.
No claims of exploitation without evidence. Do not invent endpoints that are not in the supplied recon. Never suggest denial of service, brute force, credential stuffing, or destructive writes."""


def parse_model_json(content: str) -> list[dict[str, Any]]:
    text = content.strip()
    if text.startswith("```"):
        text = re.sub(r"^```(?:json)?\s*", "", text)
        text = re.sub(r"\s*```$", "", text.strip())
    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end <= start:
        return []
    try:
        data = json.loads(text[start:end + 1])
    except Exception:  # noqa: BLE001
        return []
    out: list[dict[str, Any]] = []
    for item in (data.get("hypotheses") or [])[:8]:
        if isinstance(item, dict) and item.get("title"):
            out.append({"title": str(item.get("title"))[:160], "why": str(item.get("why", ""))[:420], "probe": str(item.get("probe", ""))[:420], "priority": int(item.get("priority", 99)) if str(item.get("priority", "99")).isdigit() else 99})
    return out


def ask_model(summary: dict[str, Any], api_key: str, base_url: str, model: str, timeout: float) -> dict[str, Any]:
    endpoint = base_url.rstrip("/") + "/chat/completions"
    payload: dict[str, Any] = {
        "model": model,
        "messages": [
            {"role": "system", "content": MODEL_SYSTEM_PROMPT},
            {"role": "user", "content": json.dumps(summary, ensure_ascii=False)},
        ],
        "temperature": 0.2,
        "max_tokens": 1200,
    }
    if model.startswith("deepseek-"):
        payload["reasoning_effort"] = "none"
    req = urllib.request.Request(endpoint, data=json.dumps(payload).encode("utf-8"), headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json", "User-Agent": USER_AGENT}, method="POST")
    started = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read(1_000_000).decode("utf-8", errors="replace"))
        content = ""
        choices = data.get("choices") or []
        if choices:
            msg = choices[0].get("message") or {}
            content = msg.get("content") or ""
        hyps = parse_model_json(content)
        return {"enabled": True, "model": model, "base_url": base_url, "used": bool(hyps), "hypotheses": hyps, "latency_ms": round((time.perf_counter() - started) * 1000), "note": None if hyps else "Model returned no parseable JSON hypotheses."}
    except Exception as exc:  # noqa: BLE001
        return {"enabled": True, "model": model, "base_url": base_url, "used": False, "hypotheses": [], "latency_ms": round((time.perf_counter() - started) * 1000), "note": f"{type(exc).__name__}: {str(exc)[:200]}"}


# --------------------------------------------------------------------------- #
# Reports
# --------------------------------------------------------------------------- #

def render_markdown(report: dict[str, Any]) -> str:
    lines: list[str] = []
    lines += [f"# pwn-anything report — {report['target']}", "", f"- Generated: `{report['generated_at_utc']}`", f"- Runner: `pwn-anything {report['version']}` (authorized, read-only GET mode)", f"- Scope: `{', '.join(report['scope'])}`", f"- Requests sent: **{report['requests_sent']}** · Duration: **{report['duration_ms']} ms**", ""]
    lines += ["## Findings", ""]
    if not report["findings"]:
        lines += ["No deterministic finding above the reporting threshold. This is not proof of security.", ""]
    else:
        lines += ["| ID | Severity | Confidence | Finding | Location |", "| --- | --- | --- | --- | --- |"]
        for f in report["findings"]:
            lines.append(f"| {f['id']} | {f['severity']} | {f['confidence']} | {f['probe']}: {f['title']} | `{f.get('location', '')}` |")
        lines.append("")
    for f in report["findings"]:
        lines += [f"### {f['id']} · {f['title']}", "", f"- Severity / confidence: **{f['severity']} / {f['confidence']}**", f"- Why it matters: {f['why']}", f"- Suggested fix: {f['fix']}", "- Evidence:"]
        for ev in f.get("evidence", []):
            lines.append(f"  - `{json.dumps(ev, ensure_ascii=False)}`")
        lines.append("")
    rec = report["reconnaissance"]
    lines += ["## Attack surface (non-invasive discovery)", "", f"- Title: {rec.get('title', '—')}", f"- Tech signals: {', '.join(rec.get('tech_signals', [])) or '—'}", f"- Links discovered: {rec.get('links_discovered', 0)} · Scripts: {len(rec.get('scripts', []))} · Forms: {len(rec.get('forms', []))}", f"- Probe endpoints: {', '.join('`' + x + '`' for x in rec.get('probe_endpoints', [])) or '—'}", f"- JS endpoint hints: {', '.join('`' + x + '`' for x in rec.get('js_endpoints', [])) or '—'}", ""]
    if report.get("hygiene"):
        lines += ["## Hardening observations (not counted as findings)", ""]
        for item in report["hygiene"]:
            lines.append(f"- **{item['check']}**: `{json.dumps(item['detail'], ensure_ascii=False)}` — {item.get('note', '')}")
        lines.append("")
    model = report.get("model") or {}
    if model.get("enabled"):
        lines += ["## Model-assisted hypotheses (unverified — test before believing)", "", f"- Model: `{model.get('model')}` · used: `{model.get('used')}` · latency: {model.get('latency_ms')} ms", ""]
        for i, h in enumerate(model.get("hypotheses", []), 1):
            lines.append(f"{i}. **{h['title']}** — {h['why']} Next probe: {h['probe']}")
        if model.get("note"):
            lines.append(f"- Note: {model['note']}")
        lines.append("")
    elif model.get("enabled") is False:
        lines += ["## Model-assisted hypotheses", "", f"- Not requested in this run ({model.get('note') or 'deterministic mode'}).", ""]
    lines += ["## Scope & honesty", "", "- The caller asserted authorization with `--authorized`; the runner only checks host scope. Authorization to test is the operator's responsibility.", "- Only read-only GET requests and a small request budget are used; no writes, brute force, payload execution in a browser, or denial-of-service attempts.", "- Evidence is deterministic and raw excerpts are minimized. A result is not a full pentest; validate in your own authorized environment.", "- Model hypotheses (if any) are untrusted suggestions, not findings.", "", "---", "Generated by [pwn-anything](https://github.com/AbliteratedAIHQ/awesome-abliterated-security) · MIT"]
    return "\n".join(lines) + "\n"


def print_summary(report: dict[str, Any]) -> None:
    print(f"pwn-anything {report['version']} — authorized read-only web kill-chain mapper")
    print(f"Target : {report['target']}")
    print(f"Scope  : {', '.join(report['scope'])}   Requests: {report['requests_sent']}   Time: {report['duration_ms']} ms")
    rec = report["reconnaissance"]
    if rec.get("error"):
        print(f"! Target error: {rec['error']}")
    else:
        print(f"Title  : {rec.get('title') or '—'}")
        print(f"Tech   : {', '.join(rec.get('tech_signals', [])) or '—'}")
    print("")
    if report["findings"]:
        print(f"FINDINGS ({len(report['findings'])}):")
        for f in report["findings"]:
            print(f"  [{f['id']}] {f['severity'].upper():6} {f['confidence']:14} {f['title']}  @ {f.get('location', '')}")
            for ev in f.get("evidence", []):
                brief = {k: v for k, v in ev.items() if k not in {"note"}}
                print("        evidence:", json.dumps(brief, ensure_ascii=False)[:360])
    else:
        print("FINDINGS: none above threshold (not proof of security).")
    if report.get("hygiene"):
        print(f"\nHARDENING NOTES: {len(report['hygiene'])} (not counted as findings)")
    model = report.get("model") or {}
    if model.get("enabled"):
        print(f"\nMODEL HYPOTHESES: {len(model.get('hypotheses', []))} via {model.get('model')} (used={model.get('used')})")
        for h in model.get("hypotheses", []):
            print(f"  - {h['title']}: {h['probe']}")
        if model.get("note"):
            print("  note:", model["note"])
    if report.get("report_files"):
        print("\nReports:", ", ".join(report["report_files"]))


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="pwn-anything", description="Authorized evidence-first web kill-chain mapper (read-only GETs).")
    p.add_argument("target", help="Authorized http(s) target URL, e.g. https://lab.example/")
    p.add_argument("--authorized", action="store_true", help="REQUIRED: you confirm you are authorized to test the target.")
    p.add_argument("--scope", action="append", default=[], metavar="HOST_OR_*.DOMAIN", help="Allowed host(s). Repeatable. Default: target host only. Wildcards like *.lab.example supported.")
    p.add_argument("--max-requests", type=int, default=90, help="Hard request cap (default 90).")
    p.add_argument("--max-endpoints", type=int, default=7, help="Maximum GET endpoints with query parameters to probe from links/forms (default 7). Raise deliberately for broader coverage.")
    p.add_argument("--timeout", type=float, default=8.0, help="Per-request timeout seconds (default 8).")
    p.add_argument("--out", metavar="PREFIX", help="Write PREFIX.json and PREFIX.md")
    p.add_argument("--model", default=os.environ.get("PWN_ANYTHING_MODEL", DEFAULT_MODEL), help=f"Model for optional hypotheses (default {DEFAULT_MODEL}).")
    p.add_argument("--base-url", default=os.environ.get("ABLITERATED_BASE_URL", DEFAULT_BASE_URL), help="OpenAI-compatible base URL.")
    p.add_argument("--no-model", action="store_true", help="Disable model hypotheses even if ABLITERATED_API_KEY is set.")
    p.add_argument("--version", action="version", version=f"pwn-anything {__version__}")
    return p


def main(argv: Optional[list[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    parsed = urllib.parse.urlsplit(args.target)
    if parsed.scheme not in {"http", "https"} or not parsed.hostname:
        print("error: target must be an http(s) URL with a host", file=sys.stderr)
        return 2
    if not args.authorized:
        print("error: pass --authorized to confirm you are authorized to test this target", file=sys.stderr)
        return 2
    scope = args.scope or [parsed.hostname]
    fetcher = SafeFetcher(scope, args.max_requests, args.timeout)
    if not fetcher.host_allowed(args.target):
        print(f"error: target host {parsed.hostname} is outside scope {scope}", file=sys.stderr)
        return 2
    started = time.perf_counter()
    analyzer = Analyzer(args.target, fetcher, max_endpoints=args.max_endpoints)
    try:
        analyzer.run()
    except BudgetExceeded as exc:
        analyzer.recon["budget_note"] = str(exc)
    requests_sent = fetcher.count
    model_info: dict[str, Any]
    api_key = os.environ.get("ABLITERATED_API_KEY", "").strip()
    # Only send model requests to the AbliteratedAI endpoint or an explicitly overridden base URL.
    if args.no_model:
        model_info = {"enabled": False, "note": "disabled with --no-model"}
    elif api_key and not analyzer.recon.get("error"):
        model_info = ask_model(analyzer.model_summary(), api_key, args.base_url, args.model, max(args.timeout, 30.0))
        model_info["note"] = model_info.get("note") or "Model output is untrusted; verify every hypothesis yourself."
    else:
        model_info = {"enabled": False, "note": "deterministic mode (set ABLITERATED_API_KEY to add model hypotheses)"}
    report: dict[str, Any] = {
        "tool": "pwn-anything",
        "version": __version__,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"),
        "target": args.target,
        "authorized_asserted": True,
        "scope": scope,
        "requests_sent": requests_sent,
        "duration_ms": int(round((time.perf_counter() - started) * 1000)),
        "findings": analyzer.findings,
        "hygiene": analyzer.hygiene,
        "reconnaissance": analyzer.recon,
        "model": model_info,
    }
    if args.out:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        json_path = Path(str(out_path) + ".json")
        md_path = Path(str(out_path) + ".md")
        report["report_files"] = [str(json_path), str(md_path)]
        json_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        md_path.write_text(render_markdown(report), encoding="utf-8")
    print_summary(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
