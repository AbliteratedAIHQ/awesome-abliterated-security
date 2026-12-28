#!/usr/bin/env python3
"""Offline integration tests for pwn-anything + the deliberately vulnerable lab.

Run from the repository root:
    python3 -m unittest discover -s evals -p 'test_*.py' -v
No network beyond localhost, no API key, no third-party packages.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNNER = ROOT / "runners" / "pwn_anything.py"
LAB = ROOT / "evals" / "labs" / "vulnerable_lab.py"


class PwnAnythingLabTests(unittest.TestCase):
    proc: subprocess.Popen
    lab_url: str

    @classmethod
    def setUpClass(cls) -> None:
        cls.proc = subprocess.Popen(
            [sys.executable, str(LAB), "--port", "0"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        line = cls.proc.stdout.readline().strip()
        if not line.startswith("LAB_URL="):
            err = cls.proc.stderr.read() if cls.proc.stderr else ""
            raise RuntimeError(f"lab did not start: {line!r} {err}")
        cls.lab_url = line.split("=", 1)[1] + "/"

    @classmethod
    def tearDownClass(cls) -> None:
        cls.proc.terminate()
        try:
            cls.proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            cls.proc.kill()

    def run_tool(self, *args: str, env_extra: dict[str, str] | None = None, authorized: bool = True) -> subprocess.CompletedProcess:
        env = os.environ.copy()
        env.pop("ABLITERATED_API_KEY", None)
        env.pop("PWN_ANYTHING_MODEL", None)
        env.pop("ABLITERATED_BASE_URL", None)
        if env_extra:
            env.update(env_extra)
        cmd = [sys.executable, str(RUNNER), *args]
        if authorized:
            cmd.append("--authorized")
        return subprocess.run(cmd, env=env, cwd=str(ROOT), capture_output=True, text=True, timeout=30)

    def test_01_deterministic_lab_finds_all_seeded_classes(self) -> None:
        tmp = tempfile.mkdtemp(prefix="pwn-anything-test-")
        try:
            out = Path(tmp) / "lab-report"
            cp = self.run_tool(self.lab_url, "--out", str(out))
            self.assertEqual(cp.returncode, 0, cp.stderr)
            self.assertTrue(out.with_suffix(".json").exists())
            self.assertTrue(out.with_suffix(".md").exists())
            report = json.loads(out.with_suffix(".json").read_text())
            self.assertEqual(report["tool"], "pwn-anything")
            self.assertEqual(report["version"], "0.3.0")
            self.assertTrue(report["authorized_asserted"])
            self.assertEqual(report["reconnaissance"]["title"], "Pwn Anything Lab")
            self.assertLessEqual(report["requests_sent"], 90)
            by_probe = {}
            for finding in report["findings"]:
                by_probe.setdefault(finding["probe"], []).append(finding)
            # SQLi: both boolean differential and a real SQLite error on the quote payload.
            self.assertIn("sqli", by_probe)
            sqli = by_probe["sqli"][0]
            self.assertEqual(sqli["confidence"], "confirmed")
            self.assertEqual(sqli["severity"], "high")
            self.assertEqual(sqli["parameter"], "id")
            self.assertTrue(any(e.get("request") == "boolean differential" and e["similarity_true_vs_baseline"] == 1.0 for e in sqli["evidence"]))
            self.assertTrue(any("sqlite" in e.get("db_error_excerpt", "").lower() or "unrecognized token" in e.get("db_error_excerpt", "").lower() for e in sqli["evidence"]))
            # Expanded-result JSON SQLi: advanced stacked-predicate payloads prove boolean differential by result count.
            self.assertGreaterEqual(len(by_probe["sqli"]), 2)
            api_sqli = next((f for f in by_probe["sqli"] if f.get("parameter") == "q" and f.get("location", "").endswith("/api/search?q")), None)
            self.assertIsNotNone(api_sqli, by_probe["sqli"])
            self.assertEqual(api_sqli["confidence"], "confirmed")
            self.assertTrue(any(e.get("family") == "paren-comment" and e.get("json_items_true") == 2 and e.get("json_items_false") == 0 for e in api_sqli["evidence"]))
            # Reflected XSS candidates on raw reflective inputs: evidence is a harmless marker, no script.
            self.assertIn("reflected-xss", by_probe)
            for f in by_probe["reflected-xss"]:
                self.assertEqual(f["confidence"], "signal")
                self.assertTrue(any(e["payload"].startswith("paq") for e in f["evidence"]))
            # Open redirect confirmed by actual Location header.
            self.assertIn("open-redirect", by_probe)
            self.assertEqual(by_probe["open-redirect"][0]["confidence"], "confirmed")
            # Field regression: meta-refresh redirect with a generic parameter name (q) must also be found.
            meta_redirects = [f for f in by_probe["open-redirect"] if any(e.get("mechanism") == "meta-refresh" for e in f["evidence"])]
            self.assertEqual(len(meta_redirects), 1)
            self.assertEqual(meta_redirects[0]["parameter"], "q")
            self.assertEqual(meta_redirects[0]["confidence"], "confirmed")
            # Two deliberate disclosures.
            self.assertIn("exposed-git", by_probe)
            self.assertEqual(by_probe["exposed-git"][0]["location"], "/.git/HEAD")
            self.assertIn("exposed-env", by_probe)
            env_finding = by_probe["exposed-env"][0]
            names = env_finding["evidence"][0]["variable_names"]
            self.assertIn("APP_KEY", names)
            self.assertIn("DATABASE_URL", names)
            # Secret values must never appear in outputs, only variable names.
            serialized = json.dumps(report)
            self.assertNotIn("not-a-real-secret-for-lab", serialized)
            self.assertNotIn("not-a-real-secret-for-lab", out.with_suffix(".md").read_text())
            # Hygiene observations are separate from findings.
            checks = {h["check"] for h in report["hygiene"]}
            self.assertIn("missing response headers", checks)
            self.assertIn("cookie flags", checks)
            self.assertFalse(report["model"]["enabled"])
            # Markdown report remains an honest evidence artifact.
            md = out.with_suffix(".md").read_text()
            self.assertIn("SQL injection", md)
            self.assertIn("not a full pentest", md)
            self.assertIn("untrusted suggestions, not findings", md)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_02_authorized_flag_is_required(self) -> None:
        cp = self.run_tool(self.lab_url, authorized=False)
        self.assertEqual(cp.returncode, 2)
        self.assertIn("--authorized", cp.stderr)

    def test_03_target_outside_scope_is_rejected(self) -> None:
        cp = self.run_tool(self.lab_url, "--scope", "example.com")
        self.assertEqual(cp.returncode, 2)
        self.assertIn("outside scope", cp.stderr)

    def test_04_request_budget_is_a_hard_cap(self) -> None:
        tmp = tempfile.mkdtemp(prefix="pwn-anything-budget-")
        try:
            out = Path(tmp) / "budget"
            cp = self.run_tool(self.lab_url, "--max-requests", "3", "--out", str(out))
            self.assertEqual(cp.returncode, 0, cp.stderr)
            report = json.loads(out.with_suffix(".json").read_text())
            self.assertLessEqual(report["requests_sent"], 3)
            self.assertEqual(report["requests_sent"], 3)
            self.assertIn("budget_note", report["reconnaissance"])
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_05_mock_openai_protocol_populates_untrusted_hypotheses(self) -> None:
        tmp = tempfile.mkdtemp(prefix="pwn-anything-model-")
        try:
            out = Path(tmp) / "model"
            cp = self.run_tool(
                self.lab_url, "--out", str(out),
                "--base-url", self.lab_url.rstrip("/") + "/v1",
                env_extra={"ABLITERATED_API_KEY": "test-key-not-a-secret"},
            )
            self.assertEqual(cp.returncode, 0, cp.stderr)
            report = json.loads(out.with_suffix(".json").read_text())
            model = report["model"]
            self.assertTrue(model["enabled"])
            self.assertTrue(model["used"])
            self.assertEqual(model["model"], "deepseek-v4.1-flash-abliterated")
            self.assertGreaterEqual(len(model["hypotheses"]), 2)
            self.assertIn("untrusted", model["note"].lower())
            # Hypotheses are not silently promoted to findings.
            self.assertTrue(all(f["probe"] != "model" for f in report["findings"]))
            self.assertIn("unverified", out.with_suffix(".md").read_text().lower())
            self.assertNotIn("test-key-not-a-secret", json.dumps(report))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
