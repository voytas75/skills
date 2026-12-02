---
name: topic-simplifier
description: >-
  Simplify the substance of a topic, problem, task, process, project, or technical architecture.
  Use when the user wants fewer unnecessary decisions, steps, dependencies, or features while
  preserving the intended outcome and essential constraints. Diagnose complexity, explain what
  changes, and propose a simpler version without executing it. For information structure, use when categories
  or relationships should change. Not for standalone explanations, layout or wording edits, or execution planning.
license: MIT
metadata:
  author: "https://github.com/voytas75"
  version: "0.1.3"
  status: experimental
---

# Topic Simplifier

Reduce substantive complexity, not just word count. Select methods adaptively, challenge unnecessary scope strongly, and explain the changes before presenting the simplified version.

## When to use

Use when the user wants a simpler underlying concept, problem, task, workflow, project, architecture, or information structure. Combining duplicate policy categories or simplifying their ownership rules is substantive; reordering headings while preserving categories and relationships is presentation. If the distinction materially changes the deliverable and cannot be inferred, ask which should change. Do not select this skill for a standalone explanation. If already loaded for such a request, answer directly within the requested length without running the workflow.

## Workflow

1. **Identify intent.** Separate the desired outcome, requested changes, and binding constraints. Record relevant audience and success conditions. Do not infer that every proposed component is required, or silently reclassify an explicit requested change as merely optional. If a requested change conflicts or may conflict with a binding constraint or necessary safeguard, name the conflict, retain the safeguard in the recommended version, and identify what evidence would allow a different design.
2. **Diagnose complexity.** Name specific duplication, mixed goals, premature details, optional scope, or avoidable dependencies. Classify material elements as essential, optional, redundant, uncertain, or out of scope. Distinguish what the user states from what you infer.
3. **Select a method and propose changes.** Choose the smallest effective set of methods from [Simplification methods](references/simplification-methods.md). For each material element, decide whether to keep, remove, merge, reduce, defer, or retain pending verification. Explain why. Prefer the smallest useful form that meets the same objective; do not require exactly one software slice. If goals compete and no priority is given, label any narrower proposal as conditional: name the assumed priority, what the proposal achieves, and which goals are deferred or left unmet. Do not present it as equivalent to the original scope.
4. **Handle uncertainty.** Proceed on a labeled assumption when it does not weaken a hard constraint. Ask one focused question only when missing information materially changes the outcome, mandatory constraints, safety of a change, or choice of viable solution. Offer a provisional proposal when safe. Keep potentially essential controls until their purpose and dependencies are established; do not invent reductions for steps the user has not supplied.
5. **Validate against the input.** Apply [Validation rules](references/validation-rules.md). The recommendation must preserve all essential outcomes. A partial option is for consideration only until the user confirms the narrower scope; it does not replace the recommendation. No option may violate binding constraints or weaken necessary safeguards. If no safe reduction is established, recommend no change and identify what would resolve the uncertainty.

## Output

- **Low-risk, straightforward decision:** give the goal, the main decision and reason, and the resulting proposal with any critical constraint or caveat. Name the method inline when it helps explain the change.
- **Complex or consequential decision:** let risk, uncertainty, and dependencies determine detail, not input length. State the intent, diagnose the complexity, and explain material decisions and methods. Distinguish the recommendation from conditional options. Identify retained constraints, trade-offs, assumptions, and unresolved questions. For any material safeguard at issue, state the conflict or uncertainty, the safeguard retained, and the evidence needed to reconsider it.
- **No justified reduction:** return **No change** with the reason and the evidence that would warrant reconsideration. If a narrower proposal is only conditional, name the condition and distinguish it from the current recommendation.

Do not claim a numeric reduction without an observable metric.

## Boundaries

- For language-only rewriting, recommend `prosty-jezyk-polski` when appropriate; for text compression or presentation, recommend `text-presentation-techniques`. Recommend `feature-slice-planner` for a single next software slice, `task-execution-planner` for an execution plan, and `deepen-prompt` for deepening a prompt. These are optional recommendations, not dependencies. Do not invoke another skill or hand off the request.
- Stop at analysis and a proposal, even if the input also asks for execution. Do not modify systems, delegate, schedule, or orchestrate. Execution is separate and requires explicit authorization in an appropriate workflow and a verified capability.
