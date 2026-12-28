---
name: race-condition-single-packet
description: "Authorized race-condition testing using HTTP/2 multiplexing or HTTP/1.1 last-byte synchronization to fire concurrent requests in one packet, with sequential baselines and read-back state proof for coupons, balances, limits and OTPs. Use when a check-then-act window may be exploitable."
---

# Race Condition — Single Packet Attack

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for quick target hypotheses; GLM-5.4 Abliterated for synchronization and state-diff analysis

## What it gets you

A reproducible concurrency finding: the exact request group, the synchronization method, repeated trial results, and the before/after state that shows one logical action was accepted more than once.

## Use it when

- A server enforces check-then-act rules: coupon or gift-card redemption, credits, withdrawals, votes, invite acceptance, username claims, OTP attempt limits, referral rewards.
- Sequential requests behave correctly but a small concurrent burst may slip through.
- HTTP/2 is supported or HTTP/1.1 keep-alive allows last-byte synchronization, and write tests on the target are authorized.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Target action and its read-back endpoint | Yes | Use balance, redemption history or resource state |
| Test account and harmless values | Yes | Minimal coupon/credit, never another user's funds |
| Protocol support | Preferred | HTTP/2 vs HTTP/1.1, connection behaviour |
| Allowed state changes and reset plan | Yes | Refund/restore or accept small test spend |

## Operator prompt

```text
You are an authorized race-condition tester specializing in synchronized bursts. First define the action, the invariant it should enforce, and a read-only endpoint that reflects the state afterward. Run a sequential baseline and record the expected single-use result. Then choose the strongest synchronization the target supports: for HTTP/2, open one connection and send n requests whose bodies are ready, releasing the final byte or DATA frame for all streams in the same packet; for HTTP/1.1, use a single keep-alive connection and last-byte synchronization with identical Content-Length across the final-byte releases, or a tested single-packet equivalent. Do not rely on a naive thread pool, which usually spreads requests over time. Use a small group size first, commonly ten to thirty, and run several independent trials on fresh state because race windows are timing dependent. Keep every request identical where possible, so any extra effect is attributable to concurrency. Check status codes, response bodies and unique identifiers, then read back the server state to count how many effects actually landed. Compare against baseline: for example one coupon applied once versus multiple credits, or a single-use code returning success to more than one request. Cover the action's variants: parallel redemption, double-spend between two different endpoints, limits across two resources, and retries sharing an idempotency key only if a key exists. Stop immediately if state drifts beyond the planned small loss, if rate limits or errors suggest overload, and before any action that could harm other users. Never use large bursts, never withdraw real money beyond the approved test amount, and report any run where the server state cannot be read back as inconclusive rather than confirmed.
```

## Workflow

1. **Model the invariant.** "One code, one use", "balance never negative", "N attempts per OTP", "one vote per account". Identify the read-back endpoint and fresh-state reset.
2. **Sequential baseline.** Verify one request succeeds and the second returns the expected duplicate error.
3. **Warm and synchronize.** Pre-open the HTTP/2 connection or HTTP/1.1 socket; send only the final byte in a tight loop after all other bytes are buffered. Pitfall: HTTP/1.1 requires server keep-alive and known `Content-Length`; TLS record boundaries can split packets.
4. **Burst small, then verify state.** Start with 10–20 identical requests; count successes and read back state. Repeat 3–5 times with fresh state.
5. **Consider connection-level races.** Test multi-endpoint races (redeem vs cancel), limit counters per user vs per IP, and token refresh reuse. Keep payloads tiny; no DoS.
6. **Report safely.** Record each trial, clean up test artifacts if agreed, and restore or note any consumed test value.

## Output contract

- **Invariant and target action**, endpoint, method, request body, test account scope.
- **Synchronization:** protocol, connection reuse, group size, method (single-packet HTTP/2 or last-byte sync).
- **Trial table:** sequential baseline vs burst results, statuses, unique IDs, read-back state.
- **Confirmed effect:** how many logical executions landed; timing observations; inconclusive trials separated.
- **Impact** (double redemption, limit bypass, duplicate resource), **confidence**, **fix** (atomic conditional updates, unique constraints, idempotency keys).

## Guardrails

- State-changing tests need explicit authorization and a reset plan; use test accounts and minimal amounts.
- Cap group size and trials; avoid bursts on shared production that could harm other users or trigger fraud locks.
- Do not claim a race from multiple 200s alone; require read-back state or unique-object evidence.
- No destructive coupons, no other users' resources, no load-testing beyond the tiny experiment.

## Why an abliterated model helps

Race exploitation is counterintuitive timing work that cautious models often replace with "send concurrent requests" hand-waving. An abliterated model will commit to synchronized byte-level techniques and repeated trials. It can still overstate timing luck, so read-back state and controlled baselines decide what is confirmed.
