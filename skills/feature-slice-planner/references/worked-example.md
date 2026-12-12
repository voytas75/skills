# Example: bound a CSV export feature

**Input:** Add CSV export to the task list. Keep storage and the existing API unchanged.
Context: the list already loads task titles and statuses, and the project has an
agreed spreadsheet-safe escaping policy. Size: small.

- **Recommended slice:** Add an Export CSV button that downloads the currently
  loaded task titles and statuses using a focused CSV serializer.
- **Why this now:** One useful interface seam without server or storage changes.
- **Do now:** Add `csv-export.ts`, connect one button, and add serializer tests.
- **Do later:** Export all pages, background jobs, configurable columns.
- **Acceptance checks:** Run the project's serializer test target; comma, quote,
  newline, and empty-value fixtures must pass. In a browser smoke check, export
  two loaded tasks and inspect the header, row count, and escaped values. Verify
  dangerous spreadsheet formula prefixes are handled by the agreed safe policy.
  These are proposed checks, not results of a test run.
- **Rollback:** Revert the button, serializer, and focused tests together.
- **Anti-goals:** No API change, storage migration, or automatic background export.

# Example: verify a Windows prerequisite before implementation

**Input:** Add atomic replacement of exported reports. It must work when the
destination is a Windows UNC share. Existing evidence covers local NTFS only.

- **Recommended slice:** A feasibility note with results from one replacement
  probe on the intended class of UNC share, using disposable files.
- **Why this now:** Local NTFS results do not settle whether the implementation
  can satisfy the required UNC behavior.
- **Do now:** In one 15-minute test session, record the Windows runtime and share
  type; exercise overwriting an existing file and a controlled failure; capture
  return status and destination contents before and after. Stop if the share is unavailable.
- **Do later:** Choose and implement the exporter after evaluating the evidence.
- **Acceptance checks:** Record the observations and one decision: expected
  replacement and preservation after failure support further evaluation of this
  approach; a contrary observation rejects it for the tested environment; an
  unavailable environment leaves the question open. This probe does not prove
  atomicity under concurrent access or process interruption.
- **Rollback:** Delete only the disposable test files; retain the feasibility note.
- **Anti-goals:** No production writes, exporter implementation, or claim of
  support beyond the tested observations.
