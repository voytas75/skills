---
name: "evidence-led-deliberation"
description: "Evaluate approaches, execute and verify complex tasks with dependent steps, material cost of error, and observable acceptance criteria."
metadata:
  author: "https://github.com/voytas75"
  version: "1.1.0"
---

# Evidence-led Deliberation

## When to use

Use only when all three conditions hold: several dependent steps, a material cost of error, and observable acceptance criteria. Do not use for routine questions, trivial changes, or outcomes that cannot be checked. Delegation availability is not a trigger.

## Procedure

1. **Agree on the contract.** Record the deliverable, non-goals, permitted reads and writes, prohibited side effects, and a check for each acceptance criterion. Specify whether independent review is required and what qualifies. Ask before starting if a missing criterion changes what success means. Keep a concise record in an authorized work area outside the target repository. One document is enough: capture the contract, decision, assignments, candidate versions, checks, and unresolved gaps. Exclude credentials, unrelated private data, and private reasoning.
2. **Choose the working mode.** Delegate bounded roles when authorized and suitable; otherwise the lead carries them out sequentially. Both modes use the same criteria and evidence standard. Self-review never counts as independent review. If independence is required but no eligible reviewer is available, report the blocker before implementation and do not accept the result.
3. **Compare approaches.** The architect presents two or three genuinely distinct approaches, their assumptions and risks, and an objective check for each. The architect does not implement. The lead selects an approach against the criteria and records the reason.
4. **Produce a candidate.** The executor works only within the approved scope and returns a new versioned artifact, changed paths, assumptions, and a concise handoff. The lead inspects actual changes before accepting the handoff. If the executor cannot write safely within scope, request a patch for the lead to inspect and apply. A write-scope instruction is not a security boundary. Never overwrite a prior candidate.
5. **Verify.** The lead checks each criterion against the artifact using the strongest available evidence and records the method, observed result, and gaps. Obtain independent review where required, even if all technical checks pass. A reviewer assessment is not a substitute for objective checks. Follow [verification and repair guidance](references/verification.md). Mark each criterion `verified`, `failed`, or `inconclusive`; the candidate is verified only when all required criteria are verified.
6. **Repair only when warranted.** After the initial candidate, allow at most three repair rounds. The reviewer identifies one prioritized repair, a discriminating check, or a justified change of approach. Without delegation, the lead performs this assessment without claiming independent review. Each round must change the approach, address a specific observed defect, or obtain new evidence; do not repeat an unchanged attempt. Version and recheck the candidate. Stop early when all criteria pass or no authorized next step can resolve the blocker.
7. **Report.** Give the selected artifact/version, criterion-level evidence, unresolved gaps, and record location. If none qualifies, report the best supported partial result and the blocker; distinguish a failed check from a check that could not be completed.

## Delegation boundaries

- The lead owns assignments, scope, coordination and acceptance. Give each delegate only the necessary information and record accepted assignments and their status. Do not duplicate an accepted assignment just because it is slow.
- Do not delegate or execute actions that exceed the agreed scope. No external writes, configuration changes or destructive actions without separate authorization.
- Execute generated code only under the applicable policy in a disposable isolated environment. If required verification cannot run safely, mark it `inconclusive`.
