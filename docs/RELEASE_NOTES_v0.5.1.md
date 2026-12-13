# Velis / 1C ERP Diagnostics 0.5.1

This maintenance version pins the independent Unica 0.17.0 plugin to marketplace commit `6251bfc23234a50ea8580e969a1f8bc5a921de33`. [The upstream change](https://github.com/IngvarConsulting/unica/pull/1377) handles an interrupted handoff after task binding. A failed task with an uncertain outcome requires reconciliation before any retry. The [update procedure](PLUGIN_UPDATES.md) covers fresh sessions, isolated recovery checks and rollback. Review [the vendor's internal error reporting](../PRIVACY.md) before first use.

The other optional plugins keep their independent permissions, licenses and pins. 1C Skills uses `8cb7868145281d8e353831512cc1ffa72f1b5c89`, 1C Skills Python uses `c1f79f5ac9f31c620b8508f75464f8c42c559ae4` and Jev uses `cf7e76607d4ec70592b24becadd0296dcda8177a`.

The viewer build reports 0.5.1. The existing read-only Bridge, evidence formats and strict `EVAL_RESULT_JSON` contract remain unchanged. This package update requires no Bridge replacement or database access.

Protected CI and CodeQL, the exact 26-case [clean-session run](RUNTIME_ACCEPTANCE.md), UI tests, installed hashes and a fresh companion session are separate checks. Runtime results belong with the identified acceptance run.
