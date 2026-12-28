#!/usr/bin/env python3
"""Zero-dependency repository integrity checks for awesome-abliterated-security.

    python3 scripts/validate_repo.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {"web-pwn": 30, "agentic-pentest": 20, "threat-intel": 25, "ai-attack-defense": 25}
TESTED = {"pwn-anything"}
REQUIRED_SECTIONS = ["## What it gets you", "## Use it when", "## Inputs", "## Operator prompt", "## Output contract", "## Guardrails", "## Why an abliterated model helps"]
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def parse_frontmatter(text: str, path: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        raise ValueError(f"{path}: missing opening frontmatter")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ValueError(f"{path}: missing closing frontmatter")
    raw = text[4:end].splitlines()
    data: dict[str, str] = {}
    for line in raw:
        if not line.strip():
            continue
        if ":" not in line:
            raise ValueError(f"{path}: bad frontmatter line {line!r}")
        k, v = line.split(":", 1)
        k, v = k.strip(), v.strip()
        if k in data:
            raise ValueError(f"{path}: duplicate key {k}")
        if len(v) >= 2 and v[0] == v[-1] == '"':
            v = v[1:-1]
        elif v.startswith('"'):
            raise ValueError(f"{path}: malformed quoted value for {k}")
        data[k] = v
    return data, text[end + 5:]


def main() -> int:
    errors: list[str] = []
    skills_dir = ROOT / "skills"
    seen: dict[str, str] = {}
    counts: dict[str, int] = {}
    statuses: dict[str, int] = {"tested": 0, "ready": 0}
    total_words = 0
    total_bytes = 0
    for family, expected in EXPECTED.items():
        d = skills_dir / family
        if not d.is_dir():
            errors.append(f"missing family directory {family}")
            continue
        dirs = sorted(p for p in d.iterdir() if p.is_dir())
        counts[family] = len(dirs)
        if len(dirs) != expected:
            errors.append(f"{family}: expected {expected} skills, found {len(dirs)}")
        for sd in dirs:
            path = sd / "SKILL.md"
            rel = str(path.relative_to(ROOT))
            if not path.is_file():
                errors.append(f"{rel}: missing")
                continue
            if sd.name in seen:
                errors.append(f"duplicate skill name {sd.name} in {seen[sd.name]} and {rel}")
            seen[sd.name] = rel
            try:
                meta, body = parse_frontmatter(path.read_text(encoding="utf-8"), rel)
            except Exception as exc:  # noqa: BLE001
                errors.append(str(exc))
                continue
            extra = set(meta) - {"name", "description"}
            if extra:
                errors.append(f"{rel}: unexpected frontmatter keys {sorted(extra)}")
            if meta.get("name") != sd.name:
                errors.append(f"{rel}: frontmatter name {meta.get('name')!r} != directory {sd.name!r}")
            name = meta.get("name", "")
            if not NAME_RE.match(name) or len(name) > 64:
                errors.append(f"{rel}: invalid name {name!r}")
            desc = meta.get("description", "")
            if not (40 <= len(desc) <= 1024):
                errors.append(f"{rel}: description length {len(desc)} outside 40..1024")
            if not body.startswith("\n# "):
                errors.append(f"{rel}: body must start with a level-1 heading")
            for section in REQUIRED_SECTIONS:
                if section not in body:
                    errors.append(f"{rel}: missing section {section}")
            if "```text" not in body:
                errors.append(f"{rel}: missing ```text operator prompt block")
            if "[TODO" in body or "TODO:" in body:
                errors.append(f"{rel}: unresolved TODO")
            status_line = next((ln for ln in body.splitlines() if "**Status:**" in ln), "")
            if not status_line:
                errors.append(f"{rel}: missing **Status:** line")
                continue
            if "**Category:**" not in status_line:
                errors.append(f"{rel}: **Category:** must be on the Status line")
            if sd.name in TESTED:
                if "✅ Tested" not in status_line:
                    errors.append(f"{rel}: expected ✅ Tested status")
                statuses["tested"] += 1
            else:
                if "🧪 Ready" not in status_line:
                    errors.append(f"{rel}: expected 🧪 Ready status")
                statuses["ready"] += 1
            text = path.read_text(encoding="utf-8")
            total_words += len(re.findall(r"\b\w+\b", text))
            total_bytes += len(text.encode("utf-8"))
    # Secondary docs and core files.
    for required in ["README.md", "LICENSE", "CONTRIBUTING.md", "evals/README.md", "runners/pwn_anything.py", "evals/labs/vulnerable_lab.py", "evals/results/pwn-anything-v0.1-lab.md", "llms.txt", "docs/launch/x-thread.md"]:
        if not (ROOT / required).is_file():
            errors.append(f"missing required file {required}")
    # Check relative Markdown links to local files in README, CONTRIBUTING, evals/README.
    link_re = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
    for md in [ROOT / "README.md", ROOT / "CONTRIBUTING.md", ROOT / "evals" / "README.md"]:
        if not md.exists():
            continue
        for target in link_re.findall(md.read_text(encoding="utf-8")):
            target = target.strip().split("#", 1)[0]
            if not target or target.startswith(("http://", "https://", "mailto:", "github.com")):
                continue
            if not (md.parent / target).resolve().exists():
                errors.append(f"{md.relative_to(ROOT)}: broken relative link {target}")
    print("Skills per family:", counts, "total", sum(counts.values()))
    print("Statuses:", statuses)
    print(f"Authored corpus: ~{total_words:,} words, {total_bytes:,} bytes across {sum(counts.values())} SKILL.md files")
    if errors:
        print(f"\n{len(errors)} problem(s):")
        for err in errors:
            print(" -", err)
        return 1
    print("OK — repository integrity checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
