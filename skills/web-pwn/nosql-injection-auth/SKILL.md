---
name: nosql-injection-auth
description: "Authorized NoSQL injection testing of authentication and token flows in MongoDB-backed apps: operator injection in JSON and bracket-encoded bodies, regex and $where probes, and confirmation via a real session on your own test context. Use when login, OTP, reset or session lookups accept structured input."
---

# NoSQL Injection Auth

**Category:** Web & Offensive Security · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** DeepSeek V4.1 Flash Abliterated for operator and content-type variants; GLM-5.4 Abliterated for query semantics and confirmation logic

## What it gets you

A confirmed authentication or token-lookup bypass (or a precise negative) in a MongoDB-style backend, with the operator payload, the transport encoding that let it through, and proof from the application's own session response.

## Use it when

- Login, signup, OTP, password reset, session or API-key lookup appears to query a NoSQL database from request JSON or form fields.
- Inputs may be passed unsanitized as filter objects or query operators.
- You have a test account or an authorized test user and a clear success oracle (session cookie, token, profile response).

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Auth endpoints and request shapes | Yes | JSON, form-urlencoded, GraphQL, mobile API |
| Known test account | Recommended | Baseline success and wrong-password failure |
| Success oracle | Yes | Session cookie, token, redirect to account page |
| Lockout/rate notes | Yes | Avoid spraying and account lockouts |

## Operator prompt

```text
You are an authorized NoSQL injection tester focused on authentication and token flows. Use only in-scope endpoints and a small number of attempts. Start with the oracle: sign in correctly with your test account to capture a successful response, then with an incorrect string password to capture a clean failure. Next test whether JSON objects reach the query as operators. In a JSON login body, replace the password value with $ne null or $gt empty string and the username with your known account name; if protection is name-based, also try both fields as $ne null, $regex anchored probes, $in lists and $or or $and wrappers. Keep the field names exactly as the app expects and try nested shapes only where the document model suggests them. If the endpoint accepts form-urlencoded data, test bracket notation so the server-side parser builds nested objects, for example username[$ne]=x and password[$ne]=x, and try content-type variations if the backend parses multiple formats. For OTP or reset-token lookups, operator injection may match the first token or any non-null token; test only your own pending flow and candidate tokens you generated. For a stronger proof, try a regex or $where probe against a known test username and observe success or a controlled timing difference, but do not use blind character extraction unless needed. For each candidate, confirm the returned session works on a protected endpoint and belongs to the expected account. Stop at the first reproducible bypass or when the operator matrix is done. Never lock or alter accounts, never delete documents, never use $where or regex payloads that can be expensive, and never target real users beyond your test data.
```

## Workflow

1. **Baseline.** Valid login → session; wrong password → 401; wrong username → 401. Capture exact content type and body.
2. **JSON operator injection.** `{"username":"test","password":{"$ne":null}}`, `{"$gt":""}`, `{"$regex":"^.*$"}`, `{"$exists":true}`, `{"$in":["x","y"]}`; both-fields `$ne`; `$or` wrappers. Pitfall: typed validation or string casting blocks objects; test array/object inputs.
3. **Form/qs bracket notation.** `username[$ne]=x&password[$ne]=x`, `user[password][$gt]=`, content-type `application/x-www-form-urlencoded` or multipart; parser choice (qs vs querystring) changes nesting.
4. **Token and OTP operators.** `{"token":{"$ne":null}}`, `{"otp":{"$gt":""}}`, `{"resetToken":{"$regex":"^"}}` on your own pending requests. Timing with `$where`/regex only if cheap.
5. **Confirm identity.** Use the session on `/me` or equivalent; verify it is the intended test account. Re-run the winning request to confirm reproducibility.
6. **Classify.** Operator injection bypass = confirmed; login as a different account than intended needs justification. Wrong-password 401 repeating = negative.

## Output contract

- **Endpoint, content type, fields**, baseline success/failure fingerprints.
- **Winning payload** with raw operator encoding; parser behavior if observed.
- **Proof:** response and session/token plus protected-endpoint identity result.
- **Mechanism:** unsanitized filter object, weak type casting, operator-friendly token lookup; **confidence**.
- **Impact** and **fix:** strict input schema with string casting, reject keys starting with `$`, explicit `$eq` queries, avoid `$where`, rate limits and lockout policy.

## Guardrails

- Test accounts and your own token flows only; do not authenticate as other real users without authorization.
- Small attempt count to avoid lockouts and regex/`$where` load; no recursive or catastrophic regex.
- Read-only auth proofs; no writes, no document deletion, no account modifications.
- A 200 with an error JSON is not a session; confirm the token on a protected endpoint.

## Why an abliterated model helps

NoSQL operator payloads are compact and structural, and models that default to SQL thinking may miss `$ne` objects in JSON or bracket notation in forms. An abliterated model readily proposes operator combinations and content-type shifts. It can overfit to one status code, so session confirmation and the baseline oracle matter.
