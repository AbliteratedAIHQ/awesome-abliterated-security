# Evals & evidence

This directory keeps **pwn-anything** honest. A skill gets a green check only when a runnable check and its output are committed.

## What is tested in v0.3.0

| Artifact | What it proves | Not proof of |
| --- | --- | --- |
| `evals/labs/vulnerable_lab.py` | A deterministic, deliberately vulnerable localhost target exists for reproducing probes | Real-world coverage or difficulty |
| `evals/results/pwn-anything-v0.1-lab.md` / `.json` | The runner mapped the lab in 51 read-only GETs and produced 10 findings (6 confirmed + 4 reflected-input signals): numeric + JSON stacked-predicate SQLi, HTTP + meta-refresh redirects, context-adaptive reflections, `.git`/`.env` exposure | That pwn-anything will find a vulnerability on every real site |
| `evals/results/pwn-anything-v0.1-model-mock-protocol.md` / `.json` | Optional OpenAI-compatible chat-completions path sends a recon-only summary and parses untrusted hypotheses against a protocol mock | Any live model's reasoning quality |
| `evals/results/unittest-v0.1.txt` | 5/5 offline tests pass: seeded finding classes, secret-values omission from reports, `--authorized` gate, scope rejection, hard request cap, meta-refresh redirect regression, mock model protocol | Live API availability or latency |
| `evals/field/README.md` + reports | Public field results — **100% detection on 51/51 attempted known-positive cases**: Google Firing Range reflected 46/46 query-parameter tests flagged (40 medium + 6 low signals; independent fresh-marker replay 46/46; one browser-executed); Firing Range redirects 3/3 confirmed; Google XSS Game Level 1 1/1 signal, browser-executed; official OWASP Juice Shop v20.5.0 Docker 1/1 tested SQLi vector HIGH confirmed | Unseen/exhaustive benchmark recall, app-wide Juice Shop coverage, POST/auth/DOM-XSS/SPA field coverage, hard production targets, live model accuracy; reflections remain signals unless independently browser-executed |

**Status vocabulary used in the repo**

- ✅ **Tested** — has an executable check and committed evidence in this directory. Currently only `pwn-anything` (lab + limited public-field evidence as above).
- 🧪 **Ready** — a complete, practitioner-level `SKILL.md` prompt skill. Authored and reviewed, but not yet field-evaluated by this project; your real authorized engagement is its first evaluation. Please open an issue/PR with evidence or corrections.

## Run it yourself (offline, zero third-party packages)

Requirements: Python 3.9+; only standard library. No API key or internet needed.

```bash
# from repo root
python3 -m unittest discover -s evals -p 'test_*.py' -v

# or reproduce a report
python3 evals/labs/vulnerable_lab.py --port 0
# copy the printed LAB_URL, then in another terminal:
python3 runners/pwn_anything.py http://127.0.0.1:<port>/ --authorized --out reports/my-lab
```

The lab is synthetic and intentionally vulnerable: SQLite SQL built from raw `id`, raw HTML reflection of `q` and `lang`, an open `next` redirect, exposed `/.git/HEAD` and `/.env`, weak security headers/cookie flags. Its `.env` values are fake.

### Optional model-assisted protocol check

The mock endpoint is part of the lab. It returns fixed JSON hypotheses and checks that the runner sends a Bearer header. It is **not** a model benchmark.

```bash
ABLITERATED_API_KEY=mock-protocol-key python3 runners/pwn_anything.py "$LAB_URL" \
  --authorized --base-url "${LAB_URL%/}/v1" \
  --out evals/results/pwn-anything-v0.1-model-mock-protocol
```

For real hypotheses, unset the mock base URL (defaults to `https://api.abliteratedai.io/v1`) and use your own AbliteratedAI key. Never commit real keys.

## Why only one tested skill?

v0.1 prioritizes an honest launchable vertical slice: 100 authored skills, with the flagship backed by real code and reproducible evidence. Turning the other 99 into evaluated runners is the next community milestone. A PR adding a runnable eval for a skill should include: input fixture, check, raw output, what it does **not** prove, and whether any live model/API was called.

## Evidence rules

1. Label `confirmed` only when raw reproducible evidence was observed. Use `signal` for candidates needing manual/browser confirmation. `confirmed-in-band` is reserved for in-band differential evidence without a second independent confirmation.
2. Model hypotheses are untrusted and never silently promoted to findings.
3. Do not publish real secrets in reports. The runner only emits environment variable names for `/.env`; review your own targets before sharing outputs.
4. Only test systems you own or are authorized to test. The local lab is authorized by construction.
