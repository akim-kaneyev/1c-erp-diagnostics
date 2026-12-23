---
name: one-c-erp-case-state
description: Maintain resumable Gate 1-10 state for a 1C:ERP investigation across long sessions and project handoffs.
---

# Case state

Track: goal contract; overall status; primary/secondary domain; Gate 1-10 status; evidence set; established facts; active hypotheses with confirm/falsify conditions; conclusions under verification; changes applied; blind spots.

Initialize the ID-bearing integrity surface from the [bundled machine-state template](assets/STATE.json), persist the working copy in the case workspace, and validate it with [the state-integrity contract](references/state-integrity.md) before resume and Gate 10. `STATE.md` is the human journal, not a substitute for the machine state.

Gate statuses: `pending | passed | blocked | failed | stale | not_required`.

Resume from the earliest non-final gate. Do not repeat passed work unless new evidence invalidates it. Mismatched run identity, supersession or explicit invalidation propagates through derived evidence, claims, documents/reports and the earliest affected downstream Gate. A case is closed only when every required gate is `passed` or `not_required` and the state validator passes.

## Local checkpoints and revisions

For an authorized local case keep one working STATE.json. Before replacing a valid version and after validating a change, use [checkpoint.py](scripts/checkpoint.py) with `python -B checkpoint.py save CASE_DIR` from the scripts directory. Use `list CASE_DIR` and `restore CASE_DIR --revision N` to recover into a new STATE.restored-N.json. Compare its hash with the recorded receipt, revalidate the state and execution identity, and keep the live file untouched. A repeated save of identical bytes does not create another version. Each delta refers to one compressed full version. The state limit is 128 MiB. Keep bulky source rows outside the state and link by ID, path and hash. If validation or storage fails, preserve the current files and diagnose the failure before replacement.

For an already reviewed output folder with a JSON control file containing `revision` and `files` (each with a relative `path` and `sha256`), use [stage_revision.py](scripts/stage_revision.py). Run `python -B stage_revision.py PUBLISHED PRIVATE_STORE --save control.json`. Save the revision hash in the private run record. Verify with `--verify HASH` in place of `--save control.json`. Add `--restore-to NEW_FOLDER` only for an explicitly needed full set. Reuse an existing ZIP only if its path and content are immutable and retained. The store depends on those original ZIPs. Keep independent required backups. Never move or delete an earlier source to satisfy a hash match. A changed archive must fail verification. Never run either tool on untrusted storage, credentials, raw databases or unrelated folders. Restrict store access and keep the history private and separate from the published folder. A checkpoint cannot establish freshness, completeness or acceptance.
