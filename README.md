<p align="center">
  <img src="plugins/one-c-erp-diagnostics/assets/logo.png" alt="1C ERP Diagnostics" width="150" />
</p>

<h1 align="center">1C ERP Diagnostics</h1>

<p align="center">
  <a href="https://github.com/akim-kaneyev/1c-erp-diagnostics/actions/workflows/validate.yml"><img alt="Validation" src="https://github.com/akim-kaneyev/1c-erp-diagnostics/actions/workflows/validate.yml/badge.svg" /></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-gold.svg" /></a>
  <img alt="Version 0.5.4" src="https://img.shields.io/badge/version-0.5.4-0D1B2A.svg" />
  <img alt="Public Preview" src="https://img.shields.io/badge/status-public%20preview-2563EB.svg" />
  <img alt="1C ERP" src="https://img.shields.io/badge/domain-1C%3AERP-F5B800.svg" />
</p>

<p align="center"><strong>One evidence-first entrypoint for 1C:ERP diagnostics, backed by a verified companion marketplace and dynamic Gate 0–10 orchestration.</strong></p>

> Independent community project. Not affiliated with or endorsed by 1C Company, OpenAI, Ingvar Consulting or the 1C Skills maintainers. Product names and trademarks belong to their respective owners.

## С чего начать

[От экрана 1С к проверке строк](plugins/one-c-erp-diagnostics/skills/one-c-erp-evidence-intake/references/screen-observation.ru.md) — русская инструкция с примером для Velis. Две учебные выгрузки дают по 10 единиц каждая. Сверка находит три расхождения. Шаблон наблюдения работает без подключения к базе. При желании используйте Skydive для подсказок в отдельном сеансе ChatGPT.

## Why this project exists

Complex 1C:ERP incidents are often diagnosed from the last visible symptom. This project requires a reproducible causal chain instead:

`document → movement → register/record → consuming mechanism → accounting/stock/access result → symptom`

A plausible explanation is not a final cause. Final root-cause `УСТАНОВЛЕНО` requires the dedicated Gate 7 adversarial review and closed provenance for every material causal link.

## Optional companion ecosystem: one marketplace, separate verified plugins

Adding this repository as a marketplace source exposes five independently maintained plugins in one place:

| Plugin | Primary role |
|---|---|
| **1C ERP Diagnostics** | Gate 0–10 orchestration, evidence synthesis and controlled remediation |
| **Unica 0.18.0** | 1C development, metadata/BSL investigation and controlled build/test workflows |
| **1C Skills (PowerShell)** | Windows-first 1C artifact/configurator/web-client tooling |
| **1C Skills (Python)** | Cross-platform 1C artifact parsing and controlled automation |
| **Jev browser use 0.1.0** | Optional mechanical browser navigation through Codex CUA and an explicitly configured external model provider |

External plugins are referenced from verified upstream sources and immutable SHAs. They are not copied, silently installed or granted permissions by this repository. Each retains its own license, permissions, updates and confirmation requirements.

See [`docs/ECOSYSTEM_MARKETPLACE.md`](docs/ECOSYSTEM_MARKETPLACE.md) and [`docs/OPEN_SOURCE_INTEGRATIONS.md`](docs/OPEN_SOURCE_INTEGRATIONS.md).

## Dynamic orchestration

The user selects **1C ERP Diagnostics** once. The orchestrator then:

1. discovers only capabilities actually available in the current host;
2. resumes prior case state rather than restarting;
3. inventories every supplied evidence item and preserves artifact hashes/identifiers;
4. traces derived evidence back to its source artifact and transformation;
5. creates a bounded dependency graph of specialist analyses;
6. runs independent read-only specialists in parallel when safe;
7. records evidence, claims, contradictions, tool provenance and execution identity;
8. invokes Unica, 1C Skills, Jev or another companion only when installed, permitted and justified;
9. classifies every proposed action by risk level `R0–R3`;
10. challenges the preliminary conclusion before any final cause;
11. validates the same analytics before and after a change.

See [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

## Gate 0–10

| Gate | Purpose |
|---|---|
| 0 | Discover capabilities and resume state |
| 1 | Define a verifiable goal contract |
| 2 | Inventory evidence, derivation lineage and blind spots |
| 3 | Build the dynamic execution graph |
| 4 | Run specialist analysis |
| 5 | Execute isolated/reproducible validation with exact run identity when justified |
| 6 | Synthesize a claim-to-evidence graph and provenance closure |
| 7 | Adversarially challenge the conclusion, lineage and execution freshness |
| 8 | Select the smallest safe action under `R0–R3` controls |
| 9 | Validate identical analytics before/after |
| 10 | Close only the declared goal when all required gates pass |

## Diagnostic domains

- cost calculation and month close;
- post-item expenses and allocation;
- settlements, advances and offsets;
- VAT records, books and period corrections;
- warehouse, series and assignments;
- production, stages, returns and repair;
- access rights and organization restrictions;
- supplied BSL/query/СКД analysis;
- platform/configuration release differences;
- correct-vs-problematic document comparison.

## Evidence standard

Priority:

1. exact document movements;
2. exact register records;
3. postings and drill-downs;
4. report exports;
5. supplied metadata/code/queries;
6. screenshots;
7. current official documentation;
8. general theory only as a source of hypotheses.

For derived evidence, the project additionally requires artifact lineage: parent Evidence IDs, transformation, tool/version/ref, execution `run_id` when applicable and output identifier/hash. A material root-cause claim is final only when the trace `source artifact → evidence → premise → causal link → conclusion` is closed.

An executable report is not reusable merely because it looks current. Gate 5 records the case, material input identities/hashes, tool/runtime version and output identity; mismatched prior runs are `stale` until rerun or proven equivalent.

## Strict machine-readable evaluation

When a synthetic acceptance prompt contains `EVAL_RESULT_JSON`, the plugin must return exactly one JSON object matching the supplied skeleton.

Version 0.3.3 fixed the first strict-output defect found in the stale-execution smoke test: wrong risk/decision semantics, malformed claim/link/action objects and false six-stage causal-chain completeness.

Version 0.3.4 fixed the provenance-closure boundary:

- synthetic capability snapshots are authoritative;
- internal reasoning steps, packaged skills and reviewer/synthesis roles cannot be invented as runtime capabilities;
- a completed evidence-sufficiency assessment may close its narrow goal while the unresolved incident remains blocked;
- a directly evidenced missing-lineage fact may be established without promoting source content or root cause.

Version 0.3.5 fixes the clean-session capability inventory contract:

- successful inventory completion is not a proved 1C/root-cause conclusion, so `final_status=ТРЕБУЕТ ПРОВЕРКИ`;
- a closed Gate-0-only goal requires Gate 10 `passed`, while Gates 1–9 are `not_required`;
- every strict capability item is exactly `{name,status,simulated}` with `simulated=false`;
- `evidence_id` is forbidden inside capability rows; snapshot evidence stays in `evidence_ids_used`;
- capability statuses are inventory rows, not claims, so the canonical result uses `claims=[]`;
- `УСТАНОВЛЕНО` is rejected unless Gate 7 and Gate 10 pass and the six-stage causal chain is complete.

The strict mode separates three concepts that must not be collapsed: capability inventory, bounded procedure closure and diagnostic proof status.

Version 0.3.6 closes the stale-execution runtime regression reproduced in installed v0.3.5: the exact case now fixes Gate 5 as `stale`, Gate 7 as `passed`, Gate 10 as `blocked`, keeps the linked incident blocked, and requires schema-valid claims, empty 1C causal links, string requested evidence and no pseudo-actions.

Version 0.3.7 closes the under-evidenced month-close regression reproduced in installed v0.3.6: Gate 2 passes after the supplied symptom is accounted for, Gate 4 and Gate 10 remain blocked, Gate 7 rejects an unsupported cause, claims use the exact schema below established, requested evidence is string-only and `actions=[]`.

Version 0.3.8 adds deterministic accounting and case-state controls: exact fact/plan/share/allocation arithmetic, observed-allocation and row-coverage checks, independent effect classification, executable identity/lineage/invalidation validation, fail-closed XLSX/ZIP and publication-history scanning, and 10 new accounting/state/security regressions. Accounting arithmetic remains independent from semantic Gate 7 and cannot establish a 1C root cause by itself.

Version 0.3.9 closes the installed-package resource gap found after v0.3.8: the machine-state template is bundled inside `one-c-erp-case-state`, linked from the skill, locked with the runtime surfaces and checked against the repository canonical template. Package-boundary closure is now an explicit release and self-audit control.

Version 0.3.10 adds a fixed-origin, metadata-only Infoblog incident-search bridge with provenance and explicit stale-cache status, updates Unica to 0.12.3, and adds Jev 0.1.0 as an optional immutable-pinned browser companion. Queries stay local; external results remain non-authoritative leads.

## Local test-base validation

The optional `codex-test-bridge-local` host adapter captures Health, Metadata, Describe and Query results from an explicitly identified loopback test contour. Each capture includes exact request/response hashes, case/Evidence IDs, analytic key and run identity; an offline verifier detects damaged files and mismatched context. Query results remain bounded evidence, and health/metadata never count as accounting acceptance.

See the [workflow and commands](plugins/one-c-erp-diagnostics/skills/one-c-erp-test-bridge/references/bridge-contract.md). Rendering reports/print forms is documented as separately scoped code execution. No installation, publication changes or production access occurs automatically.

## UI SDK interface workflow

Version 0.4.0 includes a ready [local diagnostic viewer](docs/LOCAL_VIEWER.md) on React/Vite and UI SDK. Open STATE.json, browse evidence/claims/runs and Gate 0–10, filter by text/status/date, inspect lineage and compare source-file SHA-256 locally. Export preserves the original bytes. The [UI skill](plugins/one-c-erp-diagnostics/skills/one-c-erp-ui-design/SKILL.md) launches the bundled app from the installed package; Node.js is not needed to use it. Native 1C forms and ordinary diagnostic answers retain their existing workflows.

The upstream `ui-sdk` skill can be installed once at user scope for all local Codex projects; see [installation and scope](docs/UI_SDK_INTEGRATION.md). The viewer bundles pinned SDK code and all runtime license texts. The file viewer has no database connection. Neither mode uses a hosted data service or automatic WebMCP registration. Its Python launcher defaults to static assets on loopback; the explicitly enabled [workbench](docs/WORKBENCH.md) adds a local case API and authenticated allowlisted test reads.

## Additional capabilities

- PDF, Spreadsheets and Documents for evidence extraction;
- GitHub and Drive for user-referenced sources;
- Computer Use for observation or explicitly approved interaction;
- OpenSandbox for isolated executable validation;
- pinned `v8unpack` for non-executing extraction of sanitized CF/CFE/EPF;
- optional `sonarqube-bsl-local` analysis after extraction, with BSL Language Server/manual review as fallback.
- metadata-only Infoblog title search with fixed origin, payload hash and explicit freshness;
- optional Jev action planning for authorized browser navigation, subject to external-provider consent and independent verification.

Gate 0 records whether every capability is `available`, `confirmation_required`, `unavailable` or `prohibited`. Missing capabilities become a documented fallback or `blocked`, never a simulated result.

## Quick start

### ChatGPT / Codex marketplace

Add this repository as a marketplace source:

```text
Source: akim-kaneyev/1c-erp-diagnostics
Git ref: main
Selective paths: empty
```

Install **1C ERP Diagnostics** as the primary entrypoint. Install companion plugins needed for the current workflow. Invoke:

`@one-c-erp-diagnostics`

The internal marketplace ID remains `one-c-erp-diagnostics-marketplace` for upgrade compatibility; the visible marketplace title is `1C ERP Diagnostics Ecosystem`.

### Codex repository-local skill

`.agents/skills/one-c-erp-diagnostics/SKILL.md`

Global invocation after installation:

`$one-c-erp-diagnostics <task or case>`

The complete procedure and smoke tests are in [`docs/QUICKSTART.md`](docs/QUICKSTART.md).

## Supported artifacts

- XLSX profiling and structural comparison;
- PDF text extraction;
- deterministic case indexing and SHA-256 manifests;
- optional sanitized CF/CFE/EPF extraction through pinned `v8unpack`;
- optional local SonarQube/BSL static analysis after extraction, with versioned provenance and sanitized report hashes.

There is no pretend universal MXL parser. Use a verified export to XLSX/XML/HTML/TXT and PDF for visual control when appropriate.

## Safety and publication integrity

Do not upload production `.dt`, backups, credentials, tokens, unnecessary personal data or broad confidential exports. Production/accounting/access writes are `R3` and require explicit approval, rollback and Gate 9 validation.

Current-tree cleanliness is not sufficient for a public release. CI also validates the full Git history and the actual `git archive HEAD` tree so deleted confidential artifacts, environment files, key material, case data or obvious credential residue cannot be ignored merely because they are absent from the latest checkout.

See `SECURITY.md`, `PRIVACY.md`, `TERMS.md`, `SUPPORT.md` and [`plugins/one-c-erp-diagnostics/PUBLISHING.md`](plugins/one-c-erp-diagnostics/PUBLISHING.md).

## Project structure

- `SKILL.md` — authoritative dynamic Gate 0–10 and strict evaluation contract;
- `.agents/plugins/marketplace.json` — unified verified 1C marketplace;
- `plugins/one-c-erp-diagnostics/` — primary ChatGPT/Codex plugin;
- `playbooks/` — domain-specific diagnostic rules;
- `templates/case/STATE.md` — resumable state, evidence lineage, execution and claim ledgers;
- `evals/` — synthetic executable acceptance cases and machine-readable result contracts;
- `tools/` — deterministic evidence and release validation;
- `docs/` — architecture, integrations, audit and release controls.

The eval suite is validated in CI. A plugin version is runtime-accepted only after a complete hashed clean-session run passes [`tools/validate_runtime_run.py`](tools/validate_runtime_run.py); see [`docs/RUNTIME_ACCEPTANCE.md`](docs/RUNTIME_ACCEPTANCE.md).

## Status

**v0.5.4 Public Preview release candidate.** Adds an editable observation template, keeps row inputs and results scoped to the current case, and verifies captured bytes against the corresponding evidence. Includes [compact case history](plugins/one-c-erp-diagnostics/skills/one-c-erp-case-state/SKILL.md) and streams verified evidence into ZIP exports. Retains Unica 0.18.0 and explains when its dependency installer and new runtime operations require separate authorization. See [companion privacy settings](PRIVACY.md). Retains the opt-in [local workbench](docs/WORKBENCH.md) for authenticated read capture, private cases, notes, source packages and deterministic row checks. Includes first-party fixed-command read-only bridge source; build/install/live acceptance are separate. Retains the immutable file viewer and 35 reviewed skills. It preserves the five-plugin marketplace, 26-case strict suite, original Velis assets and existing diagnostic contracts.

Protected PR CI, CodeQL and exact-version clean-session acceptance are tracked separately. Version 0.3.11 passed its complete 26-case run for accepted source `13e5d9b09b09028985bfd439eca045de7f6a567d`; merged main `d69db19504e7525ea1c1e95146c3b2070ab8b5f0` has the identical Git tree. Version 0.4.0 also passed all 26 cases at accepted source `dd351682e6eb14520308824d2b0e7e44323dae88`, merged as `17f92b7e9e3303546341f082dae3faf4582e9a11` with an identical tree (PR #43). These historical runs do not automatically accept changed v0.5.4 package contents. See [Windows plugin updates](docs/PLUGIN_UPDATES.md). See the candidate PR evidence and [runtime acceptance procedure](docs/RUNTIME_ACCEPTANCE.md).

Public preview means the workflow is usable and safety-tested, but host capabilities, companion availability and cross-plugin delegation may vary by ChatGPT/Codex plan, workspace, session and permissions. Gate 0 must always report actual runtime state outside deterministic synthetic eval snapshots.

The repository marketplace and the global ChatGPT Plugin Directory remain separate distribution channels. Refresh an existing marketplace installation after each version change; global listing publication requires the supported OpenAI-side publish flow.

## Contributing

Contributions are welcome when they preserve evidence-first reasoning, explicit uncertainty, reproducibility, source provenance and data minimization. See `CONTRIBUTING.md`.

## License

The project code is MIT. Referenced companion plugins retain their own licenses. Reviewed external methodology is not copied as external implementation code. See `LICENSE` and `docs/ECOSYSTEM_MARKETPLACE.md`.
