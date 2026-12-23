# 0.5.4 Public Preview

Start with the [Russian walkthrough](../plugins/one-c-erp-diagnostics/skills/one-c-erp-evidence-intake/references/screen-observation.ru.md). Use the new observation template in a selected Velis case. It requires no sign-in and no Skydive session. Unsaved edits are kept by case while the page remains open. Save notes before export. Switching cases clears the prior row selection, document identifiers and comparison result.

The comparison now checks unpaired numeric values and refuses to call two empty inputs a match. Capture exports reject a source index pointing to a different evidence ID, even within the same case. They check the bytes written against recorded hashes.

Velis validates a snapshot once per export and checks the exact bytes included in the archive. Repeated notes skip redundant writes. Local case history stores validated versions, and revision staging keeps prior immutable ZIPs as verified references. The existing EVAL_RESULT_JSON format, Unica pin, historical inputs and 1C access remain unchanged.

The marketplace pins [Unica 0.18.0](https://github.com/IngvarConsulting/unica/releases/tag/v0.18.0) at marketplace commit `a291fb717619ab860c5605d7c5eec5ffe5c634f5`. The previous release added guidance for the separate dependency installer and the new runtime operations. Check the dictionary with `unica.run {}` in a fresh task. No operation or component installation is needed for discovery.

Review the [Windows update procedure](PLUGIN_UPDATES.md) and [error reporting settings](../PRIVACY.md). Check the catalog before replacing files and preserve active sessions. A failed confirmation leaves an operation stopped. Check for completed steps before retrying.

The other optional plugins keep their independent permissions, licenses and pins. 1C Skills uses `8cb7868145281d8e353831512cc1ffa72f1b5c89`, 1C Skills Python uses `c1f79f5ac9f31c620b8508f75464f8c42c559ae4` and Jev uses `cf7e76607d4ec70592b24becadd0296dcda8177a`.

The viewer build reports 0.5.4. The existing read-only Bridge, evidence formats and strict `EVAL_RESULT_JSON` contract remain unchanged. This package update requires no Bridge replacement or database access.

Protected CI and CodeQL, the exact 26-case [clean-session run](RUNTIME_ACCEPTANCE.md), UI tests, installed hashes and a fresh companion session are separate checks. Runtime results belong with the identified acceptance run.

See the matching pull request for validation results. To roll back, select the prior accepted 0.5.2 source and verify the installed package and viewer version. Keep all private data. Export needed historical states to separate files before reverting the plugin.
