# Privacy

## Scope

`1C ERP Diagnostics` v0.5.4 is a skills-first plugin and marketplace package. The project does not operate a developer-owned MCP server, API endpoint, analytics backend, user database, telemetry service or custom OAuth service.

The marketplace also references independently maintained companion plugins such as Unica, 1C Skills and Jev. Those companions are not operated, copied or controlled by this project and retain their own privacy policies, permissions and data-handling behavior.

Unica 0.18.0 enables [internal error reports](https://github.com/IngvarConsulting/unica-marketplace/blob/v0.18.0/plugins/unica/README.md#internal-error-reports) by default. According to the vendor, classified internal failures may send platform, version, failure category and sanitized stack frames to `glitch.ingvar.pro`. The receiving service also sees the source IP. Set `UNICA_ERROR_REPORTING=0` in the launching environment before starting the host and a fresh daemon to disable this reporting. Diagnostics does not control a running companion process.

## Data handling

The plugin instructions may ask ChatGPT or Codex to analyze evidence the user provides or to use tools/apps that the user has already enabled when relevant. Those host products and third-party services have their own data-handling policies and permissions.

The `1C ERP Diagnostics` package itself does not intentionally collect or transmit case data to a developer-operated service.

## Data minimization

Users should not provide production `.dt` files, full database backups, plaintext credentials, tokens, unnecessary personal data or broad confidential exports merely for convenience. Prefer the smallest evidence slice that can answer the diagnostic question and pseudonymize organizations, counterparties and people when possible.

Before sharing a file, review hidden spreadsheet sheets, document properties, embedded metadata, comments, connection strings and credentials.

## Evidence lineage and execution records

The plugin may record evidence identifiers/hashes, parent/derived relationships, transformation/tool versions, run identifiers, timestamps and output hashes in case state when those details are needed for reproducibility. These records are diagnostic metadata, not a reason to persist confidential source content. Case state and runtime evidence should remain local/ignored unless explicitly sanitized for publication.

Execution identity and strict `EVAL_RESULT_JSON` output must not contain plaintext secrets. Authentication material remains outside evidence/state/result records even when a tool invocation is recorded.

Synthetic eval capability snapshots are deterministic test inputs. Version 0.3.5 requires the result to reproduce only the capability names/statuses declared by the synthetic case. Strict capability rows contain only `name`, `status` and `simulated=false`; snapshot Evidence IDs remain in the top-level evidence ledger rather than being duplicated into each capability row. Internal reasoning steps, packaged skills and reviewer/synthesis roles are not collected or represented as user capabilities.

Version 0.3.6 keeps stale-execution results in the evidence layer only: run/input/report identities remain identifiers, not secrets, capability rows or executable action records.

Version 0.3.7 keeps under-evidenced symptom statements at claim status `ТРЕБУЕТ ПРОВЕРКИ`, requests only minimized evidence strings and does not convert evidence requests into executable action records.

Version 0.3.8 adds bounded fail-closed scanning of spreadsheet/ZIP metadata, package contents and publication history. Detected credentials or user-machine paths are represented only by control flags and redacted labels; matched values are not returned in profiles, comparisons or validator output.

Version 0.3.9 bundles only the synthetic empty case-state template required by the skill. It adds no customer data, service, telemetry or external transmission path.

Version 0.3.10 adds an explicit public-index request to Infoblog. The bridge sends a fixed HTTPS GET for `data/search.json`; the user's query is evaluated locally and is not included in the request URL or headers. An optional cache is created only at a user-selected path and records source validators, timestamps and a payload hash. Offline cache results are marked stale and are not silently substituted after a network error.

## Companion plugins and connected tools

Installing the ecosystem marketplace does not silently install or enable every companion. Each plugin remains independently installed and permissioned. Gate 0 records what is actually available in the current session; marketplace presence is not treated as runtime availability.

When Unica, 1C Skills, Jev, GitHub, Google Drive, Computer Use or another connected capability is used, its own permissions and provider policies apply. The project cannot override host confirmations or source-system access controls.

Jev uses a separately configured model provider to plan browser actions. Depending on that configuration, the goal, accessibility snapshot of the current page and action history may be sent to the external provider. Do not install or invoke Jev until that destination, its retention terms, the permitted origin and the absence of unnecessary case data are acceptable. Jev is optional and is not used by the deterministic Infoblog bridge.

## SonarQube

The optional SonarQube BSL adapter defaults to a user-managed loopback-only instance. SonarQube stores analyzed source and derived analysis data; only sanitized, minimized source should be submitted. Reading an existing report is read-only, while a scan changes analysis state on the selected instance.

Scanner and API tokens are not plugin data and must not be stored in the repository, configuration, reports, logs or conversations. The scanner receives `SONAR_TOKEN` only in its child-process environment. API reads use a separate least-privilege Bearer token supplied only for the API child process. The adapter does not automatically create projects or tokens, delete projects, or change quality profiles.

A remote SonarQube endpoint is a separate external data destination. `sonarqube-bsl-local` prohibits it. Any separate workflow that uploads source or writes analysis state remotely is `R3` and requires exact approval, HTTPS, and review of the remote operator's retention, access and privacy terms.

## Isolated execution

OpenSandbox or another isolated executor may be used only when executable validation adds measurable value. Isolation does not replace data minimization. Secrets should be injected through supported secret-management mechanisms rather than stored in files. Sandbox output is evidence to verify, not truth by itself.

## Repository security and publication controls

The public repository uses protected-branch rules, required CI and CodeQL results, private vulnerability reporting, Dependabot alerts/security updates, secret scanning and push protection. The release process validates the actual release archive tree and scans the complete available Git history for prohibited case/database/key/environment paths, plaintext credential assignments and user-machine absolute paths. CI requires a non-shallow checkout for this claim.

These controls reduce distribution risk but do not replace user-side data minimization, GitHub's own security controls or manual review of every material conclusion.

## Public issues and examples

Do not publish credentials, customer/company identifiers, real primary documents, production database artifacts or confidential register exports in GitHub Issues or repository examples. Public examples must be synthetic or irreversibly sanitized.

## Changes

If a future version adds a developer-operated MCP server, hosted service, telemetry, authentication flow or persistent data store, this privacy document must be updated before that version is published.

## Local test-bridge evidence

Version 0.3.11 adds opt-in HTTP reads against an explicitly identified loopback-only test publication. The adapter sends Health/Metadata/Describe/Query requests to that local service; proxies, redirects, remote hosts and URL credentials are rejected. It does not install or publish a bridge. Query text, parameters, metadata names and returned data may be confidential. Exact request/response files and a manifest are saved only to a fresh user-selected private directory; stdout reports status and bounded coverage only. Keep captures outside Git and restrict filesystem access. The adapter does not redact raw evidence, attest the installed CFE revision or prove that data is current. Version 0.5.0 adds explicit UTF-8 HTTP Basic credentials bound to the exact selected loopback origin; CLI passwords are read through getpass, never from command-line arguments or environment variables. No evidence is sent to a developer-operated service.

## Requested diagnostic web interfaces

Version 0.4.0 includes a local read-only diagnostic viewer with bundled, lockfile-pinned UI SDK code. Its Python server serves static assets on IPv4 loopback only, checks Host/Origin and has no upload, case-storage or database endpoint. The browser reads user-selected JSON/source files locally; files are kept in page memory without localStorage/IndexedDB, analytics, CDN or remote model calls. Refresh clears the open case. Saving a copy is a local browser download of the original bytes. Source-file hashing is local and does not change evidence status. No selected case data is sent to the static server. Stop the server with Ctrl+C when finished.

The independently installed user skill remains separate. The viewer's component agent API operates in the browser; it is not a 1C HTTP bridge, provider connection or Codex MCP installation. WebMCP is not automatically registered. UI confirmation/secret/hidden markers do not replace backend authorization. No database bridge is installed or started.

## Opt-in local workbench (0.5.0)

The separate workbench sends explicitly selected JSON and notes only to its own loopback API and persists them in a private user directory. Profiles contain no credentials. Sign-in sends existing test-base credentials to the local API and exact selected bridge; passwords and session tokens remain in process memory for at most 15 minutes and are cleared from the form after an attempt. The app uses no browser storage. Raw request/response captures may contain confidential metadata/business fields. Exports are explicit local downloads; ZIP uses a verified allowlist. No case data is sent to a developer-operated service. See [workbench boundaries and retention](docs/WORKBENCH.md). Starting the workbench does not install or publish a 1C service.

Local checkpoints can contain the complete private state. The local revision store holds manifest data and compressed file contents. Neither format provides encryption. Keep both in private storage with the same access restrictions as the case, outside public artifacts, version control and shared cloud directories. Use only reviewed, sanitized inputs.

## Screen observations

Skydive is an optional desktop feature operated separately by the user. This plugin adds no screen, microphone, transcript or desktop-control connection. Use only a permitted sanitized desktop. Review [the provider’s instructions](https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows) before starting a session. A text prompt cannot enforce read-only mode. Keep confidential documents, notifications and credentials off the shared desktop. Draft notes stay in page memory until saved. Saved notes appear in Markdown and ZIP exports. Keep those exports, checkpoints and revision stores private.
