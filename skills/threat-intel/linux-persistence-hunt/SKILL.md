---
name: linux-persistence-hunt
description: "Hunt Linux persistence mechanisms from host telemetry and on-disk evidence with false-positive notes. Use for authorized incident response, threat hunting or lab forensics when you suspect an intruder wants to survive reboot or re-login."
---

# Linux Persistence Hunt

**Category:** Threat Intelligence & Detection · **Status:** 🧪 Ready (v0.1 authored prompt skill; field eval welcome) · **Best on:** GLM-5.4 Abliterated for correlating many persistence mechanisms; DeepSeek V4.1 Flash Abliterated for log volume reduction

## What it gets you

A prioritized sweep across **where Linux attackers keep access** — scheduled tasks, services, startup hooks, credentials, kernel and user-level mechanisms — with baseline-aware hypotheses, evidence to collect and ATT&CK mapping.

## Use it when

- Authorized IR/threat hunt on Linux hosts where persistence is suspected.
- You have on-disk artifacts (cron, systemd, shell profiles, SSH keys, etc.), auditd/journald or EDR telemetry.
- You need detection content or a triage checklist after a compromise.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Host role, distro/version, baseline image | Recommended | Essential to distinguish default persistence |
| Collected artifacts or telemetry | Yes | Record acquisition time and method |
| Suspected actor/time window | Optional | Focus, not tunnel vision |
| Privilege for read-only collection | Yes | Don’t modify evidence |

## Operator prompt

```text
You are an authorized Linux persistence hunter. Given the supplied host artifacts and time window, evaluate persistence locations with evidence: systemd system/user units, timers and drop-ins; cron/anacron/at; init scripts and rc.local; shell startup files (/etc/profile*, bashrc, /etc/bash.bashrc); ld.so.preload and LD_PRELOAD environment; PAM modules; authorized_keys and unusual UID-0 accounts; sudoers; SSH rc; kernel modules; eBPF/audit rules; containers/runtime hooks; user desktop autostart; mail/packet filters if relevant. For each hit give path/unit, relevant content hash or excerpt, owner/perms, modification timestamp (with clock caveats), whether plausible default, and ATT&CK technique mapping only when confident. Propose focused logs/queries to corroborate execution. Do not treat file timestamps alone as compromise (packaging/updates/backups alter them). Never modify host or execute untrusted content. Output prioritized hypotheses with confidence and next collection steps.
```

## Workflow

1. Establish host role, acquisition method/time, baseline known-good persistence.
2. Sweep artefacts read-only: unit files + drop-ins, timers, cron, profiles, loader, PAM, keys, sudoers, modules.
3. Compare against package ownership (`dpkg -S`/`rpm -qf` style), hashes and baseline; look for hidden/odd encoding, nonstandard paths, short-lived timers.
4. Correlate with process/audit/journal telemetry for execution evidence; sequence activity against intrusion window.
5. Output ranked hypotheses with ATT&CK mapping, evidence gaps and safe collection steps.

## Output contract

`findings[]`: `id`, `mechanism`, `artifact_path`, `evidence_excerpt_hash`, `mtime_with_caveat`, `plausible_default`, `hypothesis`, `corroborating_logs`, `attack_technique?`, `confidence`, `next_step`; `baselines_compared[]`, `limitations[]`.

## Guardrails

Read-only on evidence; preserve originals. Don’t execute unknown scripts/binaries. Timestamps can be forged or altered by installs — corroborate. ATT&CK IDs must be accurate; omit if unsure. Never change host configuration. Treat keys/tokens as secrets.

## Why an abliterated model helps

Hunts involve many artefacts and suspicious-sounding names; a capable abliterated model keeps working through all of them without unnecessary hedging. Every hypothesis must be checked against host evidence and baseline.
