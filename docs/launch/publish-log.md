# v0.1.0 publish log & verification

Recorded 2026-12-28 06:39 UTC. Facts below were verified from the public GitHub API, raw GitHub content, the GitHub release page/API and the logged-in X profile.

## GitHub

| Item | Verified value |
| --- | --- |
| Repository | **PUBLIC** — https://github.com/mrchen1225/awesome-abliterated-security |
| Default branch | `main` |
| Latest commit at recording | `ba1db63` (docs: add 1280×640 social preview and record upload) |
| Public raw README | HTTP 200, 29 KB, no unreplaced catalog markers |
| Public raw llms.txt | HTTP 200, 20 KB |
| License | MIT (detected by GitHub API) |
| Description / homepage | Set via GitHub UI; homepage carries `utm_source=github&utm_medium=referral&utm_campaign=awesome_abliterated_security&utm_content=repo_homepage` |
| Topics | 18: abliterated, agent-skills, ai-agents, ai-security, bug-bounty, cybersecurity, llm-security, mcp, mit-license, penetration-testing, pentesting, prompt-injection, red-team, security, security-automation, skills, threat-intelligence, uncensored-model |
| Social preview | Custom 1280×640 `assets/social-preview.png` uploaded; `og:image` meta points to repository-images and downloaded bytes MD5 matched local asset (`c42a26b02cb66656d881e701d16397cf`) at time of check |
| Tag | `v0.1.0` pushed (annotated tag `3e76564`, peeled commit `ba1db63`) |
| GitHub Release | **Published** 2026-12-28T06:28:54Z (not draft, not prerelease): https://github.com/mrchen1225/awesome-abliterated-security/releases/tag/v0.1.0 |

Upload path used: GitHub web UI for creating the empty public repo, pushing over authenticated SSH `git@github.com:mrchen1225/awesome-abliterated-security.git`; topics/homepage and release via the logged-in GitHub web UI. No GitHub personal access token was created or stored.

### Public content verification

- GitHub Contents API for `skills/web-pwn` listed 30 entries.
- Published `README.md` includes embedded `assets/banner.svg` and `assets/pwn-anything-demo.png` relative paths.
- GitHub repo shows MIT license, Contributing and README sections detected from files.
- GitHub default social preview was replaced with the custom image and verified byte-for-byte.
- GitHub API `size` field was still reporting 0 while raw files and git push were confirmed; treat that field as delayed/informational at this recording. Repository files are present.

## X / Twitter

Posted from the logged-in brand account **@abliteratedaiHQ** as a six-post thread. Root and replies were read back from the profile/status page after publication; first two posts showed one photo each.

| # | Post | URL | Media |
| ---: | --- | --- | --- |
| 1 | Hook: 100 Awesome Abliterated Security Skills; repo link | https://x.com/abliteratedaiHQ/status/2137437514982138257 | `assets/banner.png` |
| 2 | Flagship `pwn-anything` lab demo | https://x.com/abliteratedaiHQ/status/2137437518492844205 | `assets/pwn-anything-demo.png` |
| 3 | What's inside — selected skills | https://x.com/abliteratedaiHQ/status/2137437520988364836 | — |
| 4 | Why abliterated for authorized security work | https://x.com/abliteratedaiHQ/status/2137437524591301084 | — |
| 5 | Honest evals: tested vs ready | https://x.com/abliteratedaiHQ/status/2137437526671700141 | — |
| 6 | Invitation + repo link | https://x.com/abliteratedaiHQ/status/2137437530744385729 | — |

- Root created_at from the public status API: **2026-12-28T06:36:29Z**.
- Read-back confirmed the full six-post sequence; posts 1 and 2 each carry an image.
- X may count emoji/URLs differently; every post was accepted without truncation.
- No paid promotion, no bot replies, no engagement inflation. At recording the public status API showed GitHub stars 0, X likes 0, reposts 0, bookmarks 0, views 2 — honest baseline. Growth depends on real practitioner reaction and follow-up.

## Checks run locally (same final code)

```text
python3 scripts/validate_repo.py
→ total 100; 30/20/25/25; tested 1, ready 99; ~58,683 words; OK

python3 -m unittest discover -s evals -p 'test_*.py' -v
→ Ran 5 tests ... OK
```

Artifacts: `evals/results/unittest-v0.1.txt`, `evals/results/pwn-anything-v0.1-lab.md/.json`, `evals/results/pwn-anything-v0.1-model-mock-protocol.md/.json`.

## Honest status

- **Tested**: only `pwn-anything` (deterministic evidence on the synthetic localhost lab; optional model path against a protocol mock). No live model accuracy claim, no real client target claim, no guarantee to pwn any site.
- **Ready**: the other 99 authored `SKILL.md` skills have not been field-evaluated by this repo yet.
- Next real-world milestone: practitioner stars/forks/feedback and at least one external authorized field report or contributed skill. Do not report stars as customers.

## Addendum — v0.1.1 public field validation (2026-12-28 08:07 UTC)

- Public field check on **Google Firing Range v0.48**, Google's intentionally vulnerable scanner test bed (not a client; read-only GETs only, no model planner/API key). Full report: [`evals/field/README.md`](../../evals/field/README.md).
- `/reflected/index.html`: 46 GETs → **7/7 probed endpoints** flagged `reflected-xss` signals. Independent fresh-marker raw re-check confirmed all seven; one `body` sink executed harmless `<script>` in a real browser (title became unique marker). Only 7 of 48 reflected links were probed — not full coverage.
- `/redirect/index.html`: 22 GETs → **3/3 confirmed open redirects**: two HTTP `302 Location` plus one HTML meta refresh at `/redirect/meta?q`. v0.1.0 missed the meta-refresh case; fixed in **v0.1.1** (probe every query parameter; recognize actual meta-refresh tags) with lab `/meta?q=` regression test.
- Refreshed synthetic lab evidence: 39 GETs → 7 evidence items + 3 hygiene notes; 5/5 tests pass. Commit `12d497d`; tag `v0.1.1`; **GitHub Release published 2026-12-28T08:07:17Z (not draft/prerelease)**: https://github.com/mrchen1225/awesome-abliterated-security/releases/tag/v0.1.1
- Limits: not a hard target, no SQLi/post-auth/SPA field coverage, no live model accuracy claim, no upgrade of the other 99 prompt skills. This addendum was committed after the v0.1.1 tag; code/evidence release remains at `12d497d`.
