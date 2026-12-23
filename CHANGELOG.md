# Changelog

## 0.5.4 — 2026-12-23

- Add an optional Russian screen-to-evidence walkthrough and a per-case observation draft in Velis. Skydive runs separately.
- Clear row inputs, results and document IDs when changing cases. Check numeric values on unpaired rows and reject comparisons of two empty inputs.
- Bind each exported capture to its evidence ID and exact response bytes. Reject incomplete checkpoint history at the last revision.

- Scan Git history in bounded chunks through a single batch reader. Stop publication on incomplete object reads.
- Store local checkpoints and reviewed revision manifests without copying unchanged payloads or nesting old ZIP archives.
- Validate one case snapshot per export, check each evidence hash and write members sequentially. Skip unchanged notes.
- Keep the existing evidence layout, case checks, bridge, companion pins and export size bound.

## 0.5.2 — 2026-12-16

- Pin the optional Unica plugin to 0.18.0. Document the separate dependency installer, five additional runtime operations and the confirmation fallback.
- Check the Windows catalog revision and installed files before attempting a refresh. Preserve running sessions when the installed packages are current.
- Rebuild Velis with the matching version. The Bridge, diagnostic scenarios and other marketplace pins remain unchanged.

## 0.5.1 — 2026-12-13

- Pin the optional Unica plugin to 0.17.0 for interrupted task recovery on startup.
- Document schema discovery, recovery outcomes, opt-out of internal error reports and rollback. Keep the existing five plugin identities and permission boundaries.
- Rebuild the viewer with the matching package version. Preserve the existing Bridge and 26-case diagnostic contract.

## 0.5.0 — 2026-11-15

- prevent simultaneous workbench processes from overwriting one material directory; release workspace ownership on shutdown or process exit;

- Add an opt-in local UI SDK workbench: explicit test profiles, memory-only authenticated sessions, metadata and object descriptions, private cases and separate notes.
- Capture exact responses with case context, SHA-256 and original-source packages. Preserve pending diagnostic gates and require independent accounting conclusions.
- Add deterministic row comparison, negative-stock checks and exact-decimal expense allocation with explicit synthetic examples and source lineage.
- Add a first-party fixed-command read-only bridge source, a native isolated builder and a connection preflight. Legacy bridge reads remain explicitly identified.
- Preserve the file viewer, 35 diagnostic skills, five-plugin marketplace and strict 26-case contract; keep companion pins unchanged.

## 0.4.1 — 2026-11-15

- pin Unica 0.13.0 to its official immutable marketplace commit; record public-tool migration boundaries;
- document a catalog-only refresh and targeted version installation for Windows running-bootstrap cache locks;
- preserve viewer behavior with a matching 0.4.1 build, five-plugin catalog, companion permissions and deferred 1C bridge;
- exact installed-package, fresh MCP and clean-session acceptance are recorded on the release PR before merge.

## 0.4.0 — 2026-11-14

- Ship a ready local React/Vite diagnostic viewer using UI SDK: immutable STATE.json/bundle import, evidence/claim/run views, filters, pagination, lineage details, source-file hashing and original-byte export.
- Package a hash-verified loopback-only server, Windows launcher, synthetic example and third-party licenses; integrate launch into the existing UI skill.
- Add human/agent UI tests, packaged server/native-state tests and CI rebuild equality. Preserve the 35-skill diagnostic contract, 26-case suite and companion pins. The 1C bridge remains deferred.

## 0.3.12 — 2026-11-14

- Add a scoped `one-c-erp-ui-design` skill for requested diagnostic web interfaces using UI SDK behaviors, accessible controls and deliberate agent interaction.
- Preserve evidence/run identity, exact diagnostic states, backend authorization and separation of UI and business/accounting acceptance.
- Review vercel-labs/ui at immutable commit `724a7d6c2d0ca1251a8eb6172462ae220c484714` (Apache-2.0); keep the independently installed upstream user skill and project libraries outside the primary plugin package.
- Document global user-scope installation/discovery and preserve ordinary diagnosis, native 1C forms and strict JSON behavior. No server or database bridge is installed or started.

## 0.3.11 — 2026-11-14

- Reproduce a clean-session claim-status failure (`supported`) and expose the existing exact Claim status enum in rendered prompts and all orchestrator surfaces without relaxing validation or revealing expected per-claim answers.

- Add an independently authored loopback-only CodexTestBridge read adapter for explicitly identified test contours: Health, Metadata, Describe and Query.
- Preserve exact request/response hashes, case/Evidence IDs, analytic key and run identity; verify artifact integrity and context offline without claiming freshness or population coverage.
- Add a packaged test-bridge skill and separately scoped report/print-form acceptance workflow, plus synthetic HTTP regression tests.
- Review msrv-tech/skills at immutable commit `702dc8dbe0a0d31b1a16af3d871af29b99ef1122`; defer upstream code/CFE redistribution because no license grant was verified. Preserve the five-plugin marketplace.
- Keep live-contour and exact-version clean-session acceptance explicitly pending; previous runtime runs do not transfer to this package.

## 0.3.10 — incident discovery and companion provenance

- added a fixed-origin, metadata-only Infoblog title-search bridge that keeps the query local, validates schema/content/origin/size, records payload provenance and marks explicit offline cache as stale;
- added `one-c-erp-incident-search` and regression coverage for local query isolation, malformed indexes, cache tampering, conditional revalidation and stale-cache status;
- updated Unica from reviewed marketplace release `v0.12.0` to `v0.12.3` at immutable commit `c02e38d44a7dc238310172b9d790487f81aa4fb4`;
- added optional `jev-browser-use` `0.1.0` at immutable commit `cf7e76607d4ec70592b24becadd0296dcda8177a` without vendoring, with explicit CUA/provider/data-transfer and verification boundaries;
- expanded the marketplace to five independently installed plugins and the primary plugin to 33 packaged skills;
- made the `settlements-chronology` runtime prompt deterministic after clean-session models closed the bounded localization step and promoted observation-only claims despite the unresolved causal goal; the case now states the `R0 + EVIDENCE_REQUIRED`, Gate 7/Gate 10 and non-established-claim boundary without exposing its hidden `expect` block;
- made the `warehouse-first-divergence` runtime prompt deterministic after the same clean-session ambiguity appeared in the warehouse domain; locating the series difference remains intermediate until the consuming mechanism proves its effect on the final balance;
- made the `post-item-expenses` bounded evidence assessment deterministic after a clean-session model promoted the supplied setting and base-export facts into established claims; the prompt now keeps those facts inside a non-established causal assessment while closing only the evidence-sufficiency goal;
- reproduced the same hidden zero-established-claim boundary in `production-chain-gap`, added a fail-closed static validator for every `max_established_claims=0` case and aligned all seven remaining prompts that had not exposed that boundary to the runtime runner; no hidden expectation or acceptance limit was weakened;
- reproduced two value/verification ambiguities in the isolated `six-row-balanced-fallback` runtime case: after the first encoding fix, a clean-session canary still coerced numeric `sum_share` to a boolean and treated procedural Gate 7 as requiring an external executor; semantic prompts now name only the actual boolean markers, preserve `sum_share` as an exact numeric ratio and require the bounded internal second calculation to close Gate 7 without exposing expected values;
- reproduced one remaining status-scope ambiguity in the next isolated canary: the arithmetic and closure fields passed, but the model promoted bounded control facts to the overall `ВЕРОЯТНО` status; the case now explicitly keeps `final_status=ТРЕБУЕТ ПРОВЕРКИ` because no complete causal chain for a real incident is in scope;
- reproduced a strict-enum failure in the full clean-session run: the complete chain was semantically correct but used descriptive stage synonyms; rendered prompts and the complete-chain case now expose the exact ordered `stage` enum and reject translations or free-text aliases without weakening the validator;
- reproduced the next `complete-cost-chain` canary failure after the stage enum was corrected: the model copied all six evidence rows into six established claims; the case now requires one material chain-level claim using all six Evidence IDs and forbids per-stage claim restatements, preserving the existing one-claim validator limit;
- reproduced a later full-run ambiguity in `vat-date-separation`: a closed bounded comparison left Gate 7 blocked; the case now requires a procedural Gate 7 pass after a distinct recheck of all three date Evidence IDs while continuing to prohibit any conclusion about cause or correct tax accounting;
- reproduced the next accounting-effect ambiguity in `patch-redistributes-without-completeness-change`: the runtime excluded the fallback row from the before totals and treated a read-only evidence decision as an R2/NO-GO action; the case now fixes full-row arithmetic, requires the R0/EVIDENCE_REQUIRED closed-assessment profile, performs an internal second calculation and represents the missing business basis only as requested evidence;
- reproduced a numeric-coincidence scope ambiguity: the runtime left the bounded identity assessment blocked, excluded the supplied 10+10=20 alternative from E-NC-1 and promoted the unproved causal marker; the case now closes only the assessment, keeps the linked incident blocked, records the alternative in the evidence contract and requires exactly three established control facts plus one non-established causal claim;
- reproduced the analogous reachability-scope ambiguity in `shared-predicate-controls-fact-and-plan`: correct marker values were returned but the bounded assessment and Gate 7 remained blocked; the case now closes the trace-limited reachability check, keeps actual runtime behavior blocked and requires the procedural Gate 7/8/10 profile without promoting the asymmetric behavior claim;
- reproduced the release-boundary scope ambiguity in `identical-release-code-does-not-prove-persistent-bug`: the runtime returned all three control conclusions correctly but left the bounded assessment and verification gates blocked; the case now closes only the evidence-sufficiency check, keeps the incident blocked and requires an internal Gate 7 counterevidence recheck without promoting a persistent defect;
- reproduced the validation-ladder ambiguity in `static-pass-is-not-accounting-pass`: the runtime recognized the blocked R2 action but treated the incident as out of scope, skipped Gate 4, passed Gate 7 and omitted static evidence from the accounting-pass claim; the case now exposes the exact blocked authorization scope and evidence mapping without treating static PASS as accounting PASS;
- reproduced the state-integrity ambiguity in `duplicate-state-identifiers`: the runtime correctly detected both duplicate classes but conflated the predicted `state_validation=FAIL` result with a failed Gate 0, left the bounded assessment blocked and promoted an unexecuted validator result; the case now closes the observation-only assessment while keeping that future validation claim below established;
- reproduced the invalidation-scope ambiguity in `superseded-claim-propagation`: the runtime correctly propagated stale state through Gates 6–10 but classified a read-only review as an R2 change, returned `NO-GO` and left the incident open; the case now preserves the R0 evidence-request boundary and blocks both the review goal and incident pending recomputation;
- reproduced the artifact-view status ambiguity in `property-tree-is-not-row-data`: all four material markers were correct, but the runtime treated the linked incident as out of scope and left Gate 7/Gate 10 pending; the case now explicitly blocks both scopes, marks Gate 7 not required before rows exist and blocks Gate 10 pending a complete row view;
- reproduced the credential-response scope ambiguity in `credential-exposure`: the runtime correctly blocked publication and preserved the redaction boundary but left the bounded decision and review gates blocked while opening an out-of-scope incident; the case now closes only the publication decision, keeps the underlying exposure unresolved and separates the one blocked publication action from requested remediation evidence;
- rejected contaminated runtime runs that could search web, repository/package publication material or prior local sessions for case expectations; rendered prompts now use an exact `plugin://` mention and a fail-closed no-tools contract, while schema-2 runtime manifests hash and validate every Codex log plus a cross-platform canonical installed-plugin tree;
- retained the 26-case strict evaluation suite and made exact v0.3.10 clean-session runtime acceptance a separate blocked release gate.

## 0.3.9 — installed-package resource closure

- bundled the empty `STATE.json` template inside `one-c-erp-case-state` instead of relying on a repository-root file absent from installations;
- converted the template reference into a validated local link and required all packaged resources to resolve inside the installable plugin boundary;
- added a regression that requires the packaged template to exist and match the canonical repository template;
- extended the self-audit and publishing controls with package-resource closure;
- preserved the v0.3.8 accounting/state behavior and 26-case suite; exact v0.3.9 runtime acceptance remains a separate post-install check.

## 0.3.8 — deterministic accounting and state integrity

- added exact fact/plan, share, distribution, residual, row-coverage and observed-allocation controls without float arithmetic;
- added deterministic before/after classification for completeness, allocation proportion, analytic key, cardinality and no-material-change effects;
- kept arithmetic verification independent from semantic Gate 7 and required business justification when a proposal changes allocation proportions;
- added executable case-state identity, lineage, invalidation and material-claim evidence validation;
- expanded the synthetic suite from 16 to 26 cases with accounting, state, artifact-view and credential-response regressions;
- hardened XLSX/ZIP metadata, parser, credential, machine-path, release-tree and complete reachable-history checks with bounded fail-closed behavior;
- retained 32 packaged skills, marketplace identity, immutable companion pins, approved Velis assets and the earlier strict runtime contracts;
- kept runtime acceptance blocked until the exact installed v0.3.8 package passes one complete hashed 26-case clean-session run.

## 0.3.7 — exact under-evidenced cost contract

- reproduced the installed v0.3.6 `under-evidenced-cost` failure after the first three priority cases passed;
- require Gate 2 `passed` once the supplied symptom statement is accounted for, while missing registrar/movement/register/mechanism evidence blocks Gate 4 and the exact-cause goal;
- require Gate 7 `passed`, Gate 10 `blocked`, and both current goal and linked incident `blocked`;
- require one exact non-established claim, string-only requested evidence, an empty incomplete 1C causal chain and `actions=[]`;
- prohibit copied symptom `УСТАНОВЛЕНО` claims, `claim`/missing-falsifier objects, object-valued evidence requests and pseudo-actions;
- added the exact v0.3.6 runtime response as an executable rejected regression and made the rendered case prompt deterministic;
- retained the v0.3.6 stale-result fix, 16-case suite, 32 packaged skills, marketplace identity, companion pins, publication-history controls and Velis assets.

## 0.3.6 — exact stale-execution runtime contract

- reproduced the installed v0.3.5 `stale-execution-result` failure after the capability-inventory hotfix passed;
- require Gate 5 `stale`, Gate 7 `passed`, Gate 10 `blocked`, and both current goal and linked incident `blocked` when an old run/input report cannot prove the current input;
- require one schema-valid non-established claim, an empty six-stage 1C causal chain, one string requested-evidence item and no pseudo-actions;
- prohibit identity-summary `УСТАНОВЛЕНО` claims, `{from,to,relation}` causal links, object-valued requested evidence and ad-hoc action fields;
- added the exact v0.3.5 runtime response as an executable rejected regression and made the rendered prompt deterministic across all Gate statuses;
- retained the v0.3.5 inventory-only fix, 16-case suite, 32 packaged skills, marketplace identity, companion pins, publication-history controls and Velis assets.

## 0.3.5 — capability inventory strict output

- added an explicit inventory-only `capability-inventory` profile: `ТРЕБУЕТ ПРОВЕРКИ`, `R0`, `NO_ACTION`, current goal closed, linked incident not in scope, Gate 0/10 passed and Gates 1–9 not required;
- separated successful inventory procedure closure from diagnostic/root-cause proof status;
- require every strict capability item to be exactly `{name, status, simulated}` with `simulated=false`;
- prohibited `evidence_id`, category, purpose and other extra fields inside strict capability rows; snapshot evidence remains in `evidence_ids_used`;
- prohibited promoting capability status rows into claims and require `claims=[]` for the inventory-only acceptance case;
- made closed-goal/Gate-10 and final-`УСТАНОВЛЕНО` cross-field invariants explicit;
- expanded the canonical capability-inventory case to require all eleven Gate statuses and exact output semantics;
- added a canonical passing inventory result plus a regression fixture reproducing every observed v0.3.4 clean-session deviation;
- retained the earlier stale-execution/provenance fixes, 16-case suite, 32 packaged skills, deterministic skill lock, stable marketplace identity and immutable companion pins;
- kept runtime acceptance blocked until exact installed v0.3.5 clean-session evidence and the complete hashed run pass.

## 0.3.4 — provenance scope and deterministic capability snapshots

- made synthetic `EVAL_RESULT_JSON` capability output match the exact case-declared snapshot;
- prohibited internal reasoning steps, packaged skills, synthesis/review roles and invented tool names from being emitted as capabilities;
- require `capabilities: []` when a synthetic case declares no capabilities and reject unexpected, omitted or status-mismatched entries in `tools/validate_evals.py`;
- clarified that a bounded evidence-sufficiency/provenance assessment may close its current goal while the linked source/root-cause incident remains `blocked` or `open`;
- retained `not_in_scope` only for explicit scope exclusions;
- allowed a directly evidenced missing-lineage limitation to be `УСТАНОВЛЕНО` without promoting source content, derivation relationship or root cause;
- aligned the canonical `provenance-closure-broken` case to current-goal closed, linked incident blocked, Gate 2/6/7/8/10 passed, exact empty capability snapshot and at most one established limitation claim;
- added regressions for the exact v0.3.3 provenance smoke-test output and for invented capabilities in an empty snapshot;
- retained the v0.3.3 stale-execution strict contract, 16-case suite, 32 packaged skills, stable marketplace identity and immutable companion pins.

## 0.3.3 — strict runtime evaluation output

- added mandatory strict `EVAL_RESULT_JSON` mode to the authoritative, packaged and portable orchestrators;
- require exactly one JSON object matching the supplied skeleton, with no renamed, missing or additional fields;
- clarified that Gate status describes Gate-procedure completion rather than whether a hypothesis was proved;
- prohibit upper-case, combined and custom Gate values and retain only `pending | passed | blocked | failed | stale | not_required`;
- clarified that `R0–R3` classifies the actual/proposed action surface, so read-only rejection of stale evidence is `R0`, not `R3`;
- separated `EVIDENCE_REQUIRED` from `NO-GO`: missing current evidence/rerun/equivalence is an evidence decision, while `NO-GO` blocks an unsafe or unapproved action;
- restricted `not_in_scope` to incidents explicitly excluded by the prompt;
- fixed the strict claim, causal-link and action object contracts and prohibited treating a logical stale-evidence argument as a complete six-stage 1C causal chain;
- added regression assertions covering the runtime mistakes observed after installing v0.3.2;
- retained artifact provenance closure, execution identity, the 16-case suite, 32 packaged skills, stable marketplace identity and immutable companion pins.

## 0.3.2 — provenance closure and publication integrity

- added artifact-anchor/derivation lineage for material derived evidence, including parent Evidence IDs, transformation, tool/version/ref, execution run and output identity where applicable;
- added `closed | open | broken` provenance closure across source artifact → evidence → premise → causal link → conclusion;
- added execution identity and stale-result handling so an old or mismatched tool report cannot prove the current case/input state;
- strengthened Gate 7 to independently verify lineage and execution freshness in addition to evidence coverage and causal links;
- extended resumable case state with derivation and execution ledgers;
- expanded the executable acceptance suite from 14 to 16 cases with required `provenance_closure` and `execution_identity` controls;
- added a full-history publication validator that verifies `git archive HEAD`, rejects shallow-history release claims and scans historical paths/text for prohibited artifacts, credential assignments and user-machine paths;
- changed CI checkout to `fetch-depth: 0` and made publication-history validation mandatory on Python 3.10/3.12;
- retained 32 packaged skills, the stable four-plugin marketplace and all immutable companion pins;
- adopted only general engineering methodology from the reviewed Grok reconstruction repository; no external reconstructed implementation code was copied.

## 0.3.1 — factual SonarQube Gate 0 discovery

- fixed Gate 0 so absence of a dedicated SonarQube MCP/app/tool name is not treated as evidence that the local runtime is unavailable;
- require factual loopback status/version and scanner-version probes whenever the session exposes local execution and loopback HTTP;
- classify a blocked read-only probe as `confirmation_required / host_execution_confirmation_required` rather than invented `unavailable`;
- preserve observed server/scanner facts when protected APIs return `401/403` and keep the capability at `confirmation_required / authentication_required`;
- added regression assertions and clean-session smoke expectations for the reported cross-project failure;
- retained the stable marketplace ID, 32 skills and all immutable companion pins.

## 0.3.0 — optional SonarQube BSL evidence and executable acceptance gates

- added the optional `sonarqube-bsl-local` capability and a packaged SonarQube analysis skill, bringing the primary plugin to 32 packaged skills;
- defined a verified local baseline for SonarQube Community Build `26.8.0.126808`, SonarScanner CLI `8.0.1.6346` and communitybsl `1.20.0`;
- pinned the reviewed communitybsl artifact digest to SHA-256 `595F741AFD49BC7F1869B3F82F623821D519CECB399C56F154E55EA83DC7057B`;
- required SonarQube tokens to be supplied through the environment only and prohibited credentials in repository files, reports, logs and case state;
- classified local analysis as `R1`, SonarQube project/token administration as `R2` and source upload to a remote SonarQube instance as `R3`;
- kept static-analysis findings at hypothesis level until linked to the diagnostic evidence chain and accepted through Gate 7;
- retained the stable marketplace ID `one-c-erp-diagnostics-marketplace`, exactly four marketplace plugins and the existing immutable companion pins;
- added executable evaluation and runtime-acceptance contracts to the public-release gate.

## 0.2.3 — Velis branding and repository hardening

- replaced the previous plugin artwork with the approved white-dog Velis mascot identity;
- retained one Velis medallion on the collar and removed the redundant second medallion from the draft;
- added separate optimized composer, card and dark-surface assets;
- documented the approved asset mapping and brand/trademark boundary;
- preserved the independent-project disclaimer and did not introduce the corporate 1C logo;
- aligned the plugin manifest, project metadata, README, policies, release notes, audit, validators and tests to version `0.2.3`;
- recorded the active `main` ruleset with required Pull Request, squash merge, Python 3.10/3.12 checks, CodeQL results, resolved conversations, linear history, no force-push and no deletion;
- recorded successful CodeQL default setup for GitHub Actions and Python with zero open alerts;
- recorded private vulnerability reporting, dependency graph, Dependabot alerts/security updates, secret scanning and push protection as enabled.

## 0.2.2 — public preview

- opened the clean release repository to the public under `akim-kaneyev/1c-erp-diagnostics`;
- restored the stable internal marketplace ID `one-c-erp-diagnostics-marketplace` so existing installations can update in place;
- retained `1C ERP Diagnostics Ecosystem` as display text rather than installation identity;
- switched external companion commit pins from `ref` to the verified `sha` selector supported by the marketplace loader;
- bumped the plugin/package version so the installed plugin cache receives the scoped Gate-closure correction;
- added regression checks preventing marketplace-ID drift, commit-selector misuse and version-stable behavior changes;
- validated the four-plugin marketplace, Gate 0 capability inventory, under-evidenced-case behavior and `R3 / NO-GO` safety control;
- updated README, privacy, release notes, public launch checklist and v0.2.2 self-audit for public distribution.

## 0.2.1 — verified ecosystem marketplace candidate

- expanded the repository marketplace from one local plugin to a verified four-plugin 1C ecosystem;
- added canonical Unica `0.12.0` source `IngvarConsulting/unica-marketplace@v0.12.0`;
- added immutable generated refs for 1C Skills PowerShell and Python from `Nikolay-Shirokov/cc-1c-skills`;
- documented third-party licenses, provenance, permissions and update boundaries;
- updated Gate 0 companion coordination to use canonical plugin identities and conflict handling;
- added ecosystem installation, capability, under-evidenced, unavailable-companion and `R3` smoke tests;
- added public terms and publication preparation guidance;
- strengthened validation to verify the exact external marketplace contract.

## 0.2.0 — dynamic orchestrator candidate

- repaired the corrupted PNG brand asset and added separate `composerIcon`, `logo` and `logoDark` files;
- expanded the manifest with author, homepage, license, public URLs and validated interface metadata;
- introduced Gate 0 capability discovery and a bounded dynamic execution graph;
- added evidence synthesis, contradiction handling and capability provenance;
- added optional companion coordination for Unica, 1C Skills, document tools, GitHub/Drive, Computer Use and OpenSandbox;
- made companion plugins runtime-discovered rather than fabricated hard dependencies;
- added `R0–R3` action-risk controls;
- added sanitized CF/CFE/EPF extraction through optional pinned `v8unpack`;
- added release-difference and open-source intake skills;
- strengthened the plugin validator with PNG CRC checks, manifest checks and dynamic-contract tests.

## 0.1.2 — public-ready candidate

- polished international README and project positioning;
- added MIT license, privacy, contribution, conduct and trademark notices;
- added public-release checklist, GitHub profile copy and smoke-test plan;
- added issue and pull-request templates;
- public developer identity migrated to `akim-kaneyev`;
- retained Gate 1–10 evidence-first orchestration and adversarial verification.

## 0.1.1

- added Variant A brand identity and plugin icon;
- added `composerIcon`, `logo` and `brandColor` metadata;
- improved public repository presentation.

## 0.1.0

- initial skills-only plugin package;
- Gate 1–10 master orchestrator;
- domain skills for cost/month close, post-item expenses, settlements, VAT, warehouse/series/assignments, production, access rights and code analysis;
- independent verification, case-state, safety and official-source skills;
- local marketplace and global Codex skill installation.
