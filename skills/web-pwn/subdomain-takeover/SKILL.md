---
name: subdomain-takeover
description: "Authorized subdomain takeover testing that checks dangling DNS, fingerprints unclaimed third-party services (GitHub Pages, Heroku, Netlify, S3, Azure, Shopify and more), and confirms control by publishing a harmless marker on an in-scope name. Use when subdomains CNAME to external platforms."
---

# Subdomain Takeover

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for provider fingerprint and DNS variant recall; GLM-5.4 Abliterated for claim and impact reasoning

## What it gets you

A bounded DNS and HTTP audit of in-scope subdomains that flags dangling records, distinguishes a real dangling target from parked or wildcard noise, and — where claiming is authorized — confirms takeover by serving a harmless marker from the taken-over name.

## Use it when

- The organization's subdomains point at SaaS or cloud hosting (Pages, PaaS, buckets, CDNs, storefronts, help desks).
- You have a list of in-scope names from passive recon, certificate transparency or approved enumeration.
- You may register or publish a placeholder on the third-party service under your own authorized account.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| In-scope subdomain list | Yes | Resolved via approved sources; no broad internet sweeps |
| DNS visibility | Yes | `dig`/`nslookup` output for CNAME/A/AAAA |
| Provider account allowed to claim | Optional | For confirmed control |
| Harmless marker content | Yes | Unique text/HTML file or page |

## Operator prompt

```text
You are an authorized subdomain-takeover tester. Work only on the subdomains in the agreed list and only claim names you are permitted to control. For each name, resolve the CNAME chain and A or AAAA records and record authoritative answers. A dangling candidate typically ends in an NXDOMAIN or an unclaimed-service body at the provider even though public DNS still points there. Fingerprint the provider from the CNAME target and the HTTP response: look for explicit unclaimed-page text such as a missing GitHub Pages site, Heroku no-such-app, S3 NoSuchBucket, Netlify not-found, Vercel deployment not found, Azure web app or traffic-manager 404, Shopify unavailable shop, Zendesk closed help center, Fastly unknown domain, Surge missing project or Fly.io not found. Do not rely on status code alone; many takeovers return custom 404 or 403 pages, and some providers reserve or auto-claim names. Before claiming, check whether the target name is already effectively controlled by someone else, whether wildcard DNS is in play, and whether the record is a real CNAME rather than a parked or shared IP. With approval, sign up or log in to the matching provider, create the resource with the exact required name, and publish a harmless unique marker. Then re-resolve and fetch over HTTP and HTTPS to confirm the marker is served from the in-scope name. Do not register paid plans, squat on names outside scope or modify DNS records. Release or hand over the claimed resource as agreed, and stop when control is confirmed or the candidate list is exhausted. Report each failed claim and why it failed.
```

## Workflow

1. **Resolve carefully.** `dig +noall +answer <name> CNAME`, then A/AAAA. Follow CNAME chains. Pitfall: CNAME to a live third-party site owned by someone else is not dangling; NXDOMAIN at the final target is a stronger signal.
2. **Fingerprint provider.** Match target host and response body: GitHub Pages (`*.github.io`, "There isn't a GitHub Pages site here"), Heroku (`*.herokuapp.com`, "No such app"), Netlify/Vercel, AWS S3 (`NoSuchBucket`), CloudFront, Azure (`*.cloudapp.net`, `*.azurewebsites.net`), Shopify (`*.myshopify.com`), Zendesk, Fastly, Surge, Fly.io, Tumblr/WordPress.
3. **Rule out noise.** Wildcard DNS, shared CDN IPs with a generic 404, parked domains, custom 403 pages, and names the provider reserves. A status code alone is never proof.
4. **Claim if authorized.** Use the provider's naming rules (exact bucket/app/site name). Publish a unique harmless marker; respect tenant uniqueness.
5. **Confirm control.** Fetch the CNAME and the in-scope name over HTTP and HTTPS; compare before/after response hashes and marker. Check propagation timing.
6. **Report and release.** Include raw DNS and HTTP evidence; note browsers/caches, TLS certificate timing, and whether you released the resource.

## Output contract

- **Subdomain, CNAME chain, records**, HTTP status/title/body fingerprint before claim.
- **Provider and unclaimed indicator**; confidence that the resource is truly unclaimed.
- **Claim action** (only if authorized), marker URL/content and after-claim response.
- **Control status:** `confirmed control`, `dangling candidate`, `not vulnerable`, or `unknown`.
- **Potential impact** if controlled (cookies scoped to parent domain, CORS/origin allowlists, OAuth redirects, email trust); **fix:** remove stale DNS records, add ownership verification, monitor expiry, reclaim before deleting services.

## Guardrails

- In-scope names only; don't claim or squat outside the list, and don't buy anything.
- Harmless marker only; no phishing content, credential capture or impersonation.
- Avoid claiming names that might be transiently unavailable; coordinate production impact and release afterwards.
- DNS propagation and cached responses can mislead; verify over both schemes and report unresolved cases honestly.

## Why an abliterated model helps

Subdomain takeover rewards a memory for provider-specific unclaimed pages and the patience to inspect many names without jumping to conclusions. An abliterated model is comfortable flagging these candidates and proposing exact claims. Provider policies change often, so fingerprints and actual control, not model memory, decide.
