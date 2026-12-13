# Plugin audit — v0.5.1

This review covers the change from 0.5.0. No known critical control is waived. Runtime checks are recorded for the specific candidate and installed files. A source review cannot establish their outcome.

| Area | Source review | Acceptance evidence required |
|---|---|---|
| Marketplace | Same installation identity, five entries and explicit installation. Only the Unica SHA changes. | Compare the release tag, resolved marketplace commit, manifest, archive and installed files. |
| Companion | Unica 0.17.0 remains external under LGPL-3.0-or-later with its own read and write capabilities. [Internal error reporting](../PRIVACY.md) is enabled by default upstream. | Compare both versions against equivalent interrupted task records, verify terminal outcome and restart, then exercise a fresh session with synthetic XML, including a missing target. |
| Diagnostics | 35 skills, Gate 0–10, mandatory adversarial review, strict JSON and risk checks. The companion skill now separates lookup, startup, refusal and task outcome. | Regenerate the skill lock and run package, history and marketplace checks plus the complete 26-case installed suite. |
| Viewer | Rebuilt with 0.5.1 using the existing lockfile. No new UI flow, network call or permission. | TypeScript, UI tests, reproducible production build and local server identity. |
| Bridge | No change to source, allowlists or profile handling. No migration of installed extensions. | Compare the Bridge tree with 0.5.0 and run offline checks. The update does not establish current 1C connectivity or accounting correctness. |

Record protected PR checks, CodeQL, accepted and merged tree identity and verification after installation before claiming completion. No credentials, real task records or private case material belong in the repository.
