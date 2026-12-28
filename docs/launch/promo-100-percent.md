# Promo campaign — 100% field results (2026-12-28)

## Goal

Drive security practitioners from the strongest public proof point — **100% detection on 51/51 attempted known-positive cases across four famous targets** — to the README scorecard and raw evidence.

## Assets

- `assets/field-scorecard.png` — 1280×800 scorecard embedded in README and attached to root tweet; source `assets/field-scorecard.svg`.
- `assets/field-scorecard-social.png` — 1280×640 padded version uploaded as GitHub social preview so shared repo links show the 100% result.
- `assets/pwn-anything-demo.png` — 1280×840 actual v0.3.0 local-lab terminal findings; attached to thread post 2.
- README primary section: “🏹 Field results on famous public ranges — 100% detection (51/51)”.
- Public raw evidence: `evals/field/README.md` and reports.

## X / Twitter — posted from @abliteratedaiHQ

**Seven-post thread.** Root created **2026-12-28T10:37:04Z**. Pinned on brand profile (replaced earlier price-cut pin). Root and post 2 each verified with one image; all seven read back from the public thread.

| # | Angle | URL |
| ---: | --- | --- |
| 1 | Hook: `100% detection: 51/51.` Four famous sets, read-only GETs, zero deps, no LLM/key. + scorecard image | https://x.com/abliteratedaiHQ/status/2137498059257045016 |
| 2 | What pwn-anything is: open-source zero-dependency evidence mapper + terminal image | https://x.com/abliteratedaiHQ/status/2137498064877494372 |
| 3 | Firing Range reflected XSS: 46/46 flagged; 38 raw HTML + 2 non-HTML raw angle + 6 lower-confidence; fresh-marker replay 46/46 | https://x.com/abliteratedaiHQ/status/2137498069134692399 |
| 4 | Redirects 3/3 confirmed + XSS Game Level1 browser-proven actual JS execution | https://x.com/abliteratedaiHQ/status/2137498071613509705 |
| 5 | Juice Shop v20.5.0 search SQLi HIGH confirmed: 500 SQLITE_ERROR; OR1=1 56 products vs OR1=2 0; 14 read-only GETs | https://x.com/abliteratedaiHQ/status/2137498074494926896 |
| 6 | Honest definition of 100% and limits | https://x.com/abliteratedaiHQ/status/2137498076969599045 |
| 7 | Open-source CTA with repo URL | https://x.com/abliteratedaiHQ/status/2137498081084284957 |

**Quote post** (created 2026-12-28T10:42:44Z) quoting original launch thread root (`2137437514982138257`) with updated 100% scorecard + repo link:
https://x.com/abliteratedaiHQ/status/2137499485412753526

**Two helpful replies in live OWASP Juice Shop conversations** (value-first: specific reproducible SQLi teaching evidence + source, not bare ads):

| Target conversation | Reply URL | Created |
| --- | --- | --- |
| Prakhar @heyyprakhar_ — web pentest lab with Juice Shop, 39 findings: https://x.com/heyyprakhar_/status/2137473629323743643 | https://x.com/abliteratedaiHQ/status/2137500734245704032 | 2026-12-28T10:47:42Z |
| Pranav Patel @PranavAppSec — Juice Shop beginner guide: https://x.com/PranavAppSec/status/2137231035259613555 | https://x.com/abliteratedaiHQ/status/2137501001339039876 | 2026-12-28T10:48:46Z |

Both replies read back from `@abliteratedaiHQ/with_replies`; target posts show reply count incremented. No paid promotion, no mass mentions, no unsolicited DMs.

### Early baseline (not a victory lap)

At first public status read after posting (10:37–10:50 UTC window): thread views ~1–6 per post, likes/reposts/bookmarks 0; quote/reply metrics not yet populated. Brand account is small/new (5 followers at last snapshot). GitHub stars/forks 0 at first read. These are **starting baselines**, not virality. Follow up on genuine replies and questions; consider next distribution to practitioner communities/creators only with real value, not spam.

## GitHub promotion

- **Social preview replaced** with custom 1280×640 `assets/field-scorecard-social.png`; repository HTML `og:image` now points to new `repository-images.githubusercontent.com/1514706750/bf094e15-1ab5-4be8-9cb3-560826e9c5ef`; downloaded bytes MD5 `1a80b56aa82c215f3734892ea4466a8b` exactly matched local asset.
- **Repository pinned first on owner profile** `https://github.com/mrchen1225` via Customize your pins → Save pins. Profile now shows Pinned → `awesome-abliterated-security` with description. No existing pins were present before.
- README embeds field scorecard image above public results table (main commit after v0.3.0 docs).
- Already live: release v0.3.0, topics, homepage UTM, llms.txt/llms-full, social card.

## Measurement / next follow-up

- Track X public metrics for root/quote/replies over 24–48h; reply to every genuine human comment.
- Track GitHub stars/traffic/release downloads; UTM on repo homepage links can show referral visits; read `github`/`x` UTMs in AbliteratedAI analytics when available.
- If a security practitioner or educator picks up the scorecard, offer raw reports + reproducible commands; invite a field skill/PR. Do not report stars/views as customers.
- Possible next distribution (not yet executed): founder personal account, LinkedIn/security newsletters/Discord/Telegram where posting is welcomed with context-specific angle (Juice Shop SQLi or Firing Range recall).
