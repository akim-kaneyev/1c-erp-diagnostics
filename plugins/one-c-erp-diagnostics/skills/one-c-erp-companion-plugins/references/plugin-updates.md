# Updating the two installed plugins on Windows

The primary plugin and Unica remain independently installed under the stable `one-c-erp-diagnostics-marketplace` identity. Version 0.5.1 pins Unica 0.17.0 to the official marketplace commit `6251bfc23234a50ea8580e969a1f8bc5a921de33`.

## Before starting Unica 0.17.0

Review the [vendor update notes](https://github.com/IngvarConsulting/unica-marketplace/blob/v0.17.0/plugins/unica/README.md). Check for the retired `providers.kb-1ci` section, `search_git_grep_timeout_seconds` and the rename from `search_rlm_timeout_seconds` to `search_semantic_timeout_seconds`. Keep existing settings until their actual use is established. The vendor enables internal error reports by default. Set `UNICA_ERROR_REPORTING=0` in the host environment before starting a new host and daemon where required. A shared daemon keeps its original environment.

## Why access can fail

Windows may refuse a backup/rename of an installed version directory while that version's MCP bootstrap is running. A user who already has full control of the directory does not need an ACL change. A catalog refresh that automatically reinstalls every configured plugin can therefore fail on an unchanged running Unica version.

## Update without replacing unchanged running files

Run from a normal project or user directory outside the plugin cache:

```powershell
codex.exe -c plugins={} plugin marketplace upgrade one-c-erp-diagnostics-marketplace --json
codex.exe plugin list --marketplace one-c-erp-diagnostics-marketplace --available --json
```

The first command uses a supported configuration override for that invocation only: its empty plugin map lets the Git catalog refresh without automatically refreshing configured installed plugins. It does not disable plugins in the saved configuration. Verify both saved enabled flags afterwards. Inspect the offered and installed versions in the second command before installing anything.

For each changed version, install that exact plugin through the supported CLI:

```powershell
codex.exe plugin add one-c-erp-diagnostics@one-c-erp-diagnostics-marketplace --json
codex.exe plugin add unica@one-c-erp-diagnostics-marketplace --json
```

Run only the relevant install command when that plugin changed. If the same version is already installed and its files match the reviewed source, leave its running cache in place. New versions use separate version directories. A forced repair of an identical version requires first closing the affected host MCP sessions through their normal lifecycle; do not kill 1C, delete a live cache, broaden ACLs or edit the installed vendor package.

Open a new Codex task after an update so its MCP server and tool schemas come from the new version. Preserve the existing task history. Verify installed manifest versions, file hashes, both enabled flags, user-scope skill discovery and fresh-host MCP startup with offline synthetic inputs. A successful install does not attest a live 1C database or a business-accounting result.

## Recovery checks

Use a private isolated copy or a synthetic interrupted task. Keep the current daemon state and its original access controls intact. The endpoint belongs to a particular process and core identity. Do not copy it into a different version. Compare the same task and receipt records, verify the expected terminal state by ID, then start the test service again. An unknown outcome requires reconciliation before a retry. Preserve the original records and use read-only review if the service fails. Never edit a live ledger.

## Acceptance scope and rollback

The primary app and diagnostic plugin both report 0.5.1. The viewer is rebuilt with the matching version and retains its behavior. UI acceptance and 1C runtime acceptance remain separate. This update leaves the live Bridge and its local commands untouched.

Rollback restores Diagnostics 0.5.0 and Unica 0.13.0 from the previously reviewed marketplace revision through the same supported install flow and starts a fresh task. Do not modify the user's database, credentials, licenses or companion configuration to make an update pass.
