---
name: websocket-authz-testing
description: "Authorized WebSocket security testing covering handshake auth, Origin validation and cross-site hijacking, plus per-message authorization for subscriptions, rooms, roles and tenants using two owned accounts. Use when real-time apps expose ws:// or wss:// endpoints."
---

# WebSocket Authz Testing

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for protocol frames and variant coverage; GLM-5.4 Abliterated for authorization-boundary reasoning

## What it gets you

A clear picture of what the WebSocket endpoint trusts: cookies, tokens in query or subprotocols, Origin checks and per-message authorization. You get frame-level evidence for any cross-user subscription, spoofed sender or cross-site hijack on your own accounts.

## Use it when

- A real-time app has chats, notifications, collaboration, presence, trading or IoT updates over WebSocket.
- Auth happens at connect time but individual messages may reference user, room, tenant or channel IDs.
- You have two owned accounts and a client able to send raw frames (Burp, websocat, wscat, Python).

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| WebSocket URL and subprotocol | Yes | `ws://`/`wss://`, query params, negotiated protocol |
| Handshake auth method | Yes | Cookie, bearer header, query token, first message |
| Two test accounts | Yes | A and B, optionally different tenants/roles |
| Frame samples | Preferred | Subscribe, publish, presence, ack messages |

## Operator prompt

```text
You are an authorized WebSocket authorization tester. Use only in-scope endpoints and your own test accounts. Start with the handshake: capture the upgrade request and 101 response for account A, identify how authentication is carried (cookie, Authorization header, query token, Sec-WebSocket-Protocol, or an initial auth frame), and note whether TLS is used. Test missing, expired, malformed and replayed tokens only on your own sessions, and check whether a token from account B maps to A's identity. Then test Origin validation: replay A's handshake with an absent Origin, the legitimate origin and an authorized attacker origin you control, while keeping A's cookie. If the attacker page can also open a socket and read frames using the victim's ambient cookie, that is cross-site WebSocket hijacking; note that SameSite Lax or Strict cookies may not accompany a cross-site handshake, so confirm cookies were actually present. Next test per-message authorization: with B's connection, subscribe to A's room, channel, conversation or user topic; send messages using A's user ID, tenant, role or channel in the payload; query history over the socket; and check whether the server derives the sender from the connection or trusts the frame. Compare with A's legitimate behavior to show what is expected. Also check that authorization applies after connect, including role changes or revoked tokens during a session where practical. Use a small number of intentionally chosen frames, not fuzzing floods. Do not disconnect other users, send messages to real conversations, or read other users' private data; rely on your two test accounts and clean up messages you create. Stop when a reproducible unauthorized read, write or hijack is shown, and report exact frames and handshake headers.
```

## Workflow

1. **Handshake map.** `websocat`/`wscat`/Burp show request headers, 101 response, subprotocol. Note token location; query tokens leak in logs/proxies.
2. **Auth checks.** No token, invalid token, token of B on A's session, expired token, reconnect with stale token. Auth only at connect is common.
3. **Origin / CSWSH.** Replay with other Origin; browser page on authorized attacker origin using `new WebSocket` with credentials. Confirm cookies sent and frames readable. Pitfall: SameSite blocks cross-site cookies; a same-site compromised subdomain still works.
4. **Per-message authz.** With B, subscribe to A's channel/room/topic; publish as A (`userId` in body, `from` field); spoof role/tenant; request history. Server should derive identity from connection and authorize each channel.
5. **Token and session lifecycle.** Replay after logout/expiry; test whether token in subprotocol/query is validated; check rate limits lightly.
6. **Prove impact.** Capture frames in both directions for A and B and any state change.

## Output contract

- **Endpoint, transport, auth method**, handshake request/response headers (cookies redacted).
- **Origin behavior:** accepted origins, whether credentials were sent, hijack page and received frame.
- **Message-level finding:** frame sent as B, expected vs observed, channel/room/user/tenant, A's control frame.
- **Classification:** confirmed unauthorized read/write, hijack, missing Origin check, signal; **confidence**.
- **Impact** and **fix:** validate Origin and token at handshake, bind connection identity server-side, authorize every subscribe/publish/history frame, short-lived tokens, rate limits.

## Guardrails

- Own test accounts only; no bulk frames or connection floods.
- Read frames as evidence, don't exfiltrate real users' messages or tokens; redact cookies.
- Clean up messages or subscriptions you create; avoid disruptive disconnects.
- Handshake success or a reflected echo is not authorization proof; show the unauthorized frame data.

## Why an abliterated model helps

WebSocket bugs hide between handshake and message layers, and models often stop at "auth on connect" without testing channel IDs and spoofed sender fields. An abliterated model will craft raw frames and study identity binding across both layers. SameSite and browser cookie behavior still need a real client check, so frame evidence decides.
