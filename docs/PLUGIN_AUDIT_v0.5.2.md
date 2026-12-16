# Plugin audit — v0.5.2

This review covers the change from 0.5.1. No known critical control is waived. Record runtime results for the exact installed candidate.

| Area | Finding | Check before merge |
|---|---|---|
| Marketplace | Five entries remain independently installable. Only the Unica pin changes. | Resolve the official tag to its marketplace commit. Verify the source, path, runtime manifest, archive and installed files. |
| Unica | 0.18.0 retains LGPL-3.0-or-later, the Git launcher and the Interactive, Read and Write capabilities. The new dependency installer can download components. | Compare MCP schemas and the operation dictionary. Exercise offline XML, a missing target and interrupted task recovery including a restart. Keep [error reporting](../PRIVACY.md) under host control. |
| Diagnostics | The companion instructions cover discovery, authorization and Windows cache handling. The 35 skills, Gate 0–10 and strict JSON contract remain in place. | Verify the skill lock, package, history and marketplace. Run the entire 26-case suite with the installed package. |
| Velis | The version changes to 0.5.2. Dependencies and user interactions are unchanged. | Typecheck, run interaction tests, rebuild twice and verify the server identity. |
| Bridge | No change to its code, profiles or data access. | Compare the source tree against 0.5.1. No live migration is required. |

Check protected CI, CodeQL, the merged tree and the final installation separately. Keep private acceptance records outside the public repository.
