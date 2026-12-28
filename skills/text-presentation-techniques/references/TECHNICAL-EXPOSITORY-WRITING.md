# Technical Expository Writing

Use this reference when the task is to write or review an explanation of a technical subject for a human reader. Assume technical competence, not prior knowledge of the particular mechanism, unless the task establishes otherwise. Use analytical technical writing for precision and explicit reasoning, and continuous expository prose to connect the ideas. Optimize for understanding, not maximum density.

## Boundaries

- `information-consumption` governs what to cover, at what depth, and in what order. This reference governs how to write and review the explanation at that chosen depth.
- `general-html-report` governs stand-alone HTML delivery when the deliverable is a report. Do not import its rendering or interaction requirements into this editorial standard.
- Use prose for the reasoning. Keep numbered steps for execution, checklists for verification, and tables for comparison or lookup. In a mixed document, explain why the mechanism works in prose and keep the operational instructions separately usable. Use [Selection Rules](SELECTION-RULES.md) to choose supporting forms.

## Explain the mechanism

Use the following sequence as a reasoning aid, not a mandatory section template. Omit a dimension only when it does not affect understanding or application.

1. **Context:** Identify the problem the mechanism solves, where it operates, and what the reader needs to know first.
2. **Operation:** Explain what acts on what and in what order. Explain why an outcome follows when the causal link is known; distinguish a documented mechanism from an inference.
3. **Dependencies:** Name the required components, conditions, permissions, or configuration. Explain what each material dependency enables.
4. **Limits:** State what the mechanism does not guarantee and which versions, environments, or configurations change the behavior.
5. **Failures:** Explain what changes when a prerequisite or dependency fails. Separate an observable symptom from its possible causes; do not imply a diagnosis from the symptom alone.
6. **Consequences:** Connect the mechanism to a decision, diagnostic check, or design trade-off the reader can recognize in practice.

Use a concrete example where it makes a dependency or distinction easier to see. Explain what the example demonstrates, keep unrelated complexity out, and label it as illustrative or verified. Do not present illustrative commands or configurations as production-ready.

## Draft and edit the prose

- Develop one main technical idea per paragraph. Introduce the idea, connect the supporting sentences, and make any dependency on the preceding paragraph explicit. Paragraph length follows the reasoning, not a sentence quota.
- Introduce prerequisites before relying on them. Give headings the names of the mechanisms, distinctions, or questions they actually explain. Use a list or diagram to support a relationship, not as a substitute for explaining it.
- In Polish prose, retain the established English term when it is the normal professional form or translation would blur the meaning. Give a short Polish explanation of its function on first use, then use one term consistently. Preserve identifiers, commands, configuration keys and verbatim interface labels. Distinguish easily confused terms by explaining the difference that affects behavior.
- Remove generic introductions, rhetorical questions that replace explanations, and assertions of importance. State the practical consequence instead. Repeat a definition only if a new context changes its interpretation or a brief reminder is needed to follow the reasoning.
- Distinguish **fact** (documented or observed behavior), **interpretation** (what the evidence suggests or means), and **recommendation** (what to do and why). Do not word a recommendation as a requirement unless the governing specification or policy establishes it. Attach material claims to supporting sources or observations, state version and configuration limits where they matter, and mark unresolved claims as unverified.

## Editorial review

- Can the reader reconstruct how and why the mechanism works from the text, including key dependencies, limits, and what changes on failure?
- Do paragraphs advance the reasoning, headings describe their contents, and examples test or illustrate a specific distinction?
- Are terminology and literals consistent, and are observable behavior, inference, recommendation, and requirements distinguishable?
- Could the reader mistake a hypothetical example for proven behavior or a production recommendation? Can version-sensitive claims be checked against the stated evidence?
- Do the prose, lists, tables, and diagrams each serve a distinct purpose without forcing the reader to reconstruct missing reasoning?

Use the existing [Quality Checks](QUALITY-CHECKS.md) for semantic integrity, code and output, accessibility, and rendering. Editorial review can establish that the explanation supports understanding; it does not establish that a reader learned or retained it. If the task requires structured practice and evidence of competence, use `learning-design` for that work.