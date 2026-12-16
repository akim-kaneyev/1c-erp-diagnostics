# Velis / 1C ERP Diagnostics 0.5.2

This release pins [Unica 0.18.0](https://github.com/IngvarConsulting/unica/releases/tag/v0.18.0) to marketplace commit `a291fb717619ab860c5605d7c5eec5ffe5c634f5`. It adds guidance for the separate dependency installer and the new runtime operations. Check the dictionary with `unica.run {}` in a fresh task. No operation or component installation is needed for discovery.

Review the [Windows update procedure](PLUGIN_UPDATES.md) and [error reporting settings](../PRIVACY.md). Check the catalog before replacing files and preserve active sessions. A failed confirmation leaves an operation stopped. Check for completed steps before retrying.

The other optional plugins keep their independent permissions, licenses and pins. 1C Skills uses `8cb7868145281d8e353831512cc1ffa72f1b5c89`, 1C Skills Python uses `c1f79f5ac9f31c620b8508f75464f8c42c559ae4` and Jev uses `cf7e76607d4ec70592b24becadd0296dcda8177a`.

The viewer build reports 0.5.2. The existing read-only Bridge, evidence formats and strict `EVAL_RESULT_JSON` contract remain unchanged. This package update requires no Bridge replacement or database access.

Protected CI and CodeQL, the exact 26-case [clean-session run](RUNTIME_ACCEPTANCE.md), UI tests, installed hashes and a fresh companion session are separate checks. Runtime results belong with the identified acceptance run.
