# Simplification methods

Start with the dominant source of complexity. Choose one primary method; add another only if it addresses a distinct, material problem.

| Method | When to use it | Check before accepting |
| :--- | :--- | :--- |
| Elimination | An element has no distinct contribution to the outcome. | No remaining capability or control depends on it. |
| Decomposition | Several concepts or outcomes are tangled together. | The groups clarify the problem and retain cross-cutting constraints. |
| Abstraction | Premature implementation details obscure the requirement. | Necessary interfaces, guarantees, and constraints remain explicit. |
| Prioritization | Mandatory, optional, and future work are treated alike. | Priority comes from the input or is explicitly provisional. |
| Reformulation | The proposed solution is framed as the problem. | The new statement preserves the audience and outcome. |
| Consolidation | Steps or components appear to serve the same purpose. | A single step preserves authority, timing, independence, evidence, and failure handling where required. |
| Sequencing | Dependencies make the order of existing work unclear. | Dependent steps remain correctly ordered; no new stage is invented just to use this method. |
| Scope reduction | A proposal anticipates users, scale, or features not needed now. | The smaller version can still meet the success condition. |

Essential elements enable the outcome or satisfy a hard constraint. Optional elements add value but are not required now. Redundant elements duplicate a function with no distinct responsibility. Uncertain elements may be necessary; keep them pending verification. Out-of-scope elements do not serve the stated objective. Deferral is a decision, not a requirement classification: say what would make the deferred capability worth revisiting.
