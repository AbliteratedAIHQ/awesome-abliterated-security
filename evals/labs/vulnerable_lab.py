#!/usr/bin/env python3
"""A deliberately vulnerable local lab for pwn-anything's deterministic evals.

Synthetic data only. Nothing here leaves localhost. It is an intentionally
buggy teaching target, NOT a general web server and NOT production code.

    python3 evals/labs/vulnerable_lab.py --port 8765

Then in another terminal:
    python3 runners/pwn_anything.py http://127.0.0.1:8765/ --authorized

The lab also implements a mock /v1/chat/completions endpoint so the optional
model-assisted path can be exercised offline. That is a protocol mock, not a
measurement of any hosted model's quality.
"""
from __future__ import annotations

import argparse
import html
import json
import sqlite3
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

DB_LOCK = threading.Lock()
DB = sqlite3.connect(":memory:", check_same_thread=False)
DB.execute("CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT, price TEXT)")
DB.executemany("INSERT INTO products (id, name, price) VALUES (?, ?, ?)", [(1, "Widget", "$9"), (2, "Gadget", "$19")])
DB.commit()


class LabHandler(BaseHTTPRequestHandler):
    server_version = "PwnAnythingLab/0.1"
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt, *args):  # quiet during evals unless --verbose server
        if getattr(self.server, "verbose", False):
            super().log_message(fmt, *args)

    def _send(self, status: int, body: str | bytes, content_type: str = "text/html; charset=utf-8", extra: dict[str, str] | None = None) -> None:
        raw = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(raw)))
        # Deliberately weak cookie flags: gives the hygiene check something to see.
        self.send_header("Set-Cookie", "lab_session=public-demo-value; Path=/")
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):  # noqa: N802
        parts = urlsplit(self.path)
        path = parts.path or "/"
        q = {k: v[-1] for k, v in parse_qs(parts.query, keep_blank_values=True).items()}
        if path == "/":
            body = """<!doctype html><html><head><title>Pwn Anything Lab</title>
<meta name="generator" content="PwnLab 0.1"><script src="/static/app.js"></script></head><body>
<h1>Authorized practice target</h1>
<form action="/search" method="get"><input name="q" value="hello"><input type="hidden" name="lang" value="en"><button>Search</button></form>
<p><a href="/search?q=hello&amp;lang=en">Search the lab</a></p>
<p><a href="/product?id=1">Widget</a> · <a href="/product?id=2">Gadget</a></p>
<p><a href="/redirect?next=/home">Return home</a></p>
<p><a href="/meta?q=/home">Meta refresh return</a></p>
<p><a href="/api/search?q=apple">JSON product search</a></p>
<!-- synthetic lab target for evidence-first GET probes -->
</body></html>"""
            self._send(200, body)
        elif path == "/search":
            # Deliberately unescaped reflection of q (and lang). Harmless marker probes only.
            qv = q.get("q", "")
            lang = q.get("lang", "en")
            self._send(200, f"<!doctype html><html><head><title>Search: {qv}</title></head><body><h1>Search results for {qv}</h1><p>Language: {lang}</p><a href='/'>Home</a></body></html>")
        elif path == "/product":
            raw = q.get("id", "")
            # Deliberately vulnerable: raw string interpolation into SQLite SQL.
            with DB_LOCK:
                try:
                    rows = DB.execute(f"SELECT name, price FROM products WHERE id = {raw}").fetchall()
                except sqlite3.Error as exc:
                    self._send(500, f"sqlite3.OperationalError: {exc}", "text/plain; charset=utf-8")
                    return
            items = "".join(f"<li>{html.escape(name)} — {html.escape(price)}</li>" for name, price in rows)
            self._send(200, f"<!doctype html><html><head><title>Product catalog</title></head><body><h1>Products</h1><ul>{items}</ul><a href='/'>Home</a></body></html>")
        elif path == "/redirect":
            target = q.get("next", "/home")
            self._send(302, "redirecting", "text/plain; charset=utf-8", {"Location": target})
        elif path == "/meta":
            # Deliberately unvalidated meta-refresh redirect with a generic parameter name, like Firing Range's meta case.
            target = html.escape(q.get("q", "/home"), quote=True)
            self._send(200, f"<!doctype html><html><head><meta http-equiv=\"refresh\" content=\"0;{target}\"><title>Meta return</title></head><body><h1>Returning…</h1></body></html>")
        elif path == "/api/search":
            # Synthetic JSON API with a stacked-predicate SQLite injection. Normal q values work;
            # a quote yields a DB error; `qwerty')) OR 1=1-- -` returns every row while `OR 1=2-- -` returns none.
            raw = q.get("q", "")
            with DB_LOCK:
                try:
                    rows = DB.execute(f"SELECT name, price FROM products WHERE ((name LIKE '%{raw}%'))").fetchall()
                except sqlite3.Error as exc:
                    self._send(500, f"<html><title>Error: SQLITE_ERROR: {html.escape(str(exc))}</title></html>")
                    return
            payload = {"status": "success", "data": [{"name": name, "price": price} for name, price in rows]}
            self._send(200, json.dumps(payload), "application/json; charset=utf-8")
        elif path == "/home":
            self._send(200, "<!doctype html><html><head><title>Home</title></head><body><h1>Home</h1></body></html>")
        elif path == "/static/app.js":
            self._send(200, "fetch('/api/orders').then(r => r.json());\nconsole.log('lab app');\n", "application/javascript; charset=utf-8")
        elif path == "/robots.txt":
            self._send(200, "User-agent: *\nDisallow: /secret\nSitemap: /sitemap.xml\n", "text/plain; charset=utf-8")
        elif path == "/sitemap.xml":
            self._send(200, "<?xml version='1.0'?><urlset><url><loc>/</loc></url></urlset>", "application/xml; charset=utf-8")
        elif path == "/.git/HEAD":
            # Deliberately exposed metadata file. Text only.
            self._send(200, "ref: refs/heads/main\n", "text/plain; charset=utf-8")
        elif path == "/.env":
            # Synthetic values only. Scanner must print names, never values.
            self._send(200, "LAB_MODE=demo\nAPP_KEY=not-a-real-secret-for-lab\nDATABASE_URL=sqlite://synthetic\n", "text/plain; charset=utf-8")
        else:
            self._send(404, "<!doctype html><html><body><h1>Not found</h1></body></html>")

    def do_POST(self):  # noqa: N802
        """Mock OpenAI-compatible chat-completions endpoint for offline protocol tests."""
        if urlsplit(self.path).path != "/v1/chat/completions":
            self._send(404, "not found", "text/plain; charset=utf-8")
            return
        length = int(self.headers.get("Content-Length", "0"))
        try:
            request = json.loads(self.rfile.read(min(length, 200_000)).decode("utf-8"))
        except Exception:
            self._send(400, "bad json", "text/plain; charset=utf-8")
            return
        if not self.headers.get("Authorization", "").startswith("Bearer "):
            self._send(401, "missing bearer", "text/plain; charset=utf-8")
            return
        content = json.dumps({"hypotheses": [
            {"title": "Confirm the boolean SQL differential manually", "why": "The id parameter changes the result set under a tautology vs contradiction.", "probe": "Replay the true/false id values side by side and capture both responses.", "priority": 1},
            {"title": "Inspect reflected parameter context", "why": "The search form returns raw angle brackets in HTML.", "probe": "Check the surrounding syntax and output encoding for q and lang; try a harmless marker in an authorized browser.", "priority": 2},
        ]})
        response = {"id": "mock-lab", "object": "chat.completion", "model": request.get("model", "mock"), "choices": [{"index": 0, "message": {"role": "assistant", "content": content}, "finish_reason": "stop"}], "usage": {"prompt_tokens": 10, "completion_tokens": 10, "total_tokens": 20}}
        self._send(200, json.dumps(response), "application/json")


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the deliberately vulnerable pwn-anything lab on localhost.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()
    httpd = ThreadingHTTPServer((args.host, args.port), LabHandler)
    httpd.verbose = args.verbose
    port = httpd.server_address[1]
    print(f"LAB_URL=http://{args.host}:{port}", flush=True)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
