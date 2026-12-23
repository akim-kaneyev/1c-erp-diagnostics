# Updating the two installed plugins on Windows

The primary plugin and Unica remain independently installed under the stable `one-c-erp-diagnostics-marketplace` identity. Version 0.5.4 pins Unica 0.18.0 to the official marketplace commit `a291fb717619ab860c5605d7c5eec5ffe5c634f5`.

## Before starting Unica 0.18.0

Review the [vendor update notes](https://github.com/IngvarConsulting/unica-marketplace/blob/v0.18.0/plugins/unica/README.md). Check for the retired `providers.kb-1ci` section, `search_git_grep_timeout_seconds` and the rename from `search_rlm_timeout_seconds` to `search_semantic_timeout_seconds`. Keep existing settings until their actual use is established. The vendor enables internal error reports by default. Set `UNICA_ERROR_REPORTING=0` in the host environment before starting a new host and daemon where required. A shared daemon keeps its original environment.

## Why access can fail

Windows may refuse a backup/rename of an installed version directory while that version's MCP bootstrap is running. A user who already has full control of the directory does not need an ACL change. A catalog refresh that automatically reinstalls every configured plugin can therefore fail on an unchanged running Unica version.

## Update without replacing unchanged running files

From outside the plugin cache, compare the configured Git source, branch, catalog revision, Unica commit and path, installed manifests and hashes with the reviewed release. Check both saved enabled flags. For a Git catalog following `main`, read the upstream revision before any upgrade.

```powershell
git ls-remote --exit-code https://github.com/akim-kaneyev/1c-erp-diagnostics.git refs/heads/main
codex.exe plugin list --marketplace one-c-erp-diagnostics-marketplace --available --json
```

If the revision and files match, skip the refresh and reinstall. When they differ, review the new pin, compare the permission surface and check whether the version directory is in use. A Windows sharing violation (32) means a handle is busy. An access error (5) alone does not establish a lock. Let affected sessions finish normally before replacing their files.

For a reviewed catalog change, use the scoped upgrade and inspect the resulting plugin list.

```powershell
codex.exe plugin marketplace upgrade one-c-erp-diagnostics-marketplace --json
codex.exe plugin list --marketplace one-c-erp-diagnostics-marketplace --available --json
```

The CLI can also refresh installed packages, even with an empty plugin-map override. If an upgrade reports a failure, check which revision, pins and files actually changed. Never assume a partial refresh succeeded. Verify saved flags and check for a concurrent replacement.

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

Check that the primary app and diagnostic plugin both report 0.5.4. The viewer is rebuilt with the matching version and retains its behavior. UI acceptance and 1C runtime acceptance remain separate. This update leaves the live Bridge and its local commands untouched.

Rollback restores Diagnostics 0.5.2 and retains Unica 0.18.0 from marketplace commit `7048cf42c591d8afe3afa8d2ef89694e925ec1ba` through the same supported install flow and starts a fresh task. Do not modify the user's database, credentials, licenses or companion configuration to make an update pass.

For the earlier transition to 0.5.2, the historical rollback pair was Diagnostics 0.5.1 and Unica 0.17.0 (marketplace commit `ece3caa244cd4c1309271af54d57420983a3692b`). Keep 0.18.0 for the 0.5.4 to 0.5.2 rollback.
