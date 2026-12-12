# Plan examples

These examples show the shape of the user-facing plan. They are illustrative; omit fields that do not affect the task.

## `DIRECT`: rewrite supplied text

**User request:** “Plan a plain-language rewrite of the paragraph I provide, preserving its facts.”

**Recommendation:** `DIRECT` · use `LLM` to rewrite the supplied text.

**Validation:** Compare claims, names, figures, and qualifications against the input.

**Deliverable:** One plain-language paragraph.

**Status:** `PLANNED`; this plan has not performed the rewrite.

## `SEQUENTIAL`: aggregate a transaction CSV

**User request:** “Plan a repeatable analysis of my 12-month transaction CSV: check completeness, calculate totals by category, and identify the largest category. Do not change any transactions.”

**Recommendation:** `SEQUENTIAL` · validate the input before aggregating it.

**Scope and assumptions:** Use only the supplied CSV. Confirm that amounts share one currency; if currencies differ, report separate totals or stop for clarification.

1. **T1 · Validate the CSV** — `APP`. Check required columns, date coverage, duplicates, missing values, and currency. Output a validation result and a `PASS`, `PARTIAL`, or `BLOCKED` gate. The suitable runtime is `UNKNOWN` until confirmed.
2. **T2 · Calculate category totals** — `APP`, depends on `T1`. Run only after `T1` passes, or produce a clearly scoped partial result when defensible. Sum in the stated currency, round only for display, rank totals, and define tie handling. Check that category totals reconcile to the included records.

**Stop condition:** Do not report a definitive largest category if required records or currency data are missing.

**Deliverable:** Validated category totals and the largest category, with any coverage limits stated.

**Status:** `PLANNED`; no file has been read or calculated by this plan.
