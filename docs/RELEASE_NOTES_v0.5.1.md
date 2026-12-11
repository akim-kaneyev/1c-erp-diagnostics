# Velis / 1C ERP Diagnostics 0.5.1

- [Locate 1C code](../plugins/one-c-erp-diagnostics/skills/one-c-erp-locate-code/SKILL.md) by object and method. Record extension interceptors, compare indexed ranges with an XML export and state what the snapshots establish.
- [Read movements for one registrar](../plugins/one-c-erp-diagnostics/skills/one-c-erp-read-registrar-movements/SKILL.md) in a verified test environment. Check the typed reference and document header before selecting register rows. A synthetic example exercises the 50-row limit, zero amounts and quantity reconciliation.

The marketplace pins are Unica 0.13.0 `885ca40dffd127dc29715f637d2ebdd7846b8b6e`, 1C Skills `8cb7868145281d8e353831512cc1ffa72f1b5c89`, 1C Skills Python `c1f79f5ac9f31c620b8508f75464f8c42c559ae4` and optional Jev `cf7e76607d4ec70592b24becadd0296dcda8177a`.

Repository validation covers skill packaging and the existing `EVAL_RESULT_JSON` contract. The [release checklist](PUBLIC_RELEASE_CHECKLIST.md) tracks protected PR CI, CodeQL and exact-version installed acceptance.
