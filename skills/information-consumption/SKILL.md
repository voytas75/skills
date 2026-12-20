---
name: information-consumption
description: Selects and specifies the appropriate depth, length, context, density, and structure for presenting information so the intended reader can understand it efficiently. Use when preparing or adapting articles, explanations, research summaries, reports, briefings, learning materials, or other information-bearing content. This skill governs information design only; it does not prescribe research tools, output formats, or file-generation methods.
metadata:
  author: "https://github.com/voytas75"
  version: "1.2.0"
---

# Information Consumption

## Purpose

Design information for effective human understanding. Choose the appropriate depth and specify the content structure, context, and approximate length needed for the topic, audience, and intended outcome.

Optimize the information presented, not the reader. Do not test, profile, or measure the user's reading speed, concentration, memory, or cognitive capacity. Begin with the defaults in this skill and adapt only when the user gives relevant feedback.

This skill is format-independent. It can guide a web page, report, email, presentation, briefing, explanation, or conversational answer. It does not create files, conduct research, select sources, or dictate visual design.

## Inputs

Use the information already available in the task and conversation:

- **Topic:** what the material is about.
- **Audience:** who will read it and their relevant prior knowledge.
- **Purpose:** what the reader should understand, decide, or be able to do.
- **Scope:** requested boundaries, questions, comparisons, or exclusions.
- **Known preferences and feedback:** explicit, relevant preferences established by the user.

Do not ask for details that are not necessary. If audience or purpose is not specified, infer a reasonable default from the task and available context. State an assumption only when it materially affects the result.

## Select one of three levels

Choose the lowest level that can achieve the intended understanding. Increase depth when the topic's complexity, novelty, consequences, or requested outcome requires it. Do not equate length with quality or difficulty.

### L1 — Orientation

- **Indicative length:** 150–250 words.
- **Purpose:** give the reader a reliable first mental model of the subject.
- **Include:** what it is or what happened; why it matters; the essential context; the main takeaway.
- **Use for:** straightforward updates, event summaries, initial topic discovery, and facts that do not require extensive explanation.

### L2 — Understanding

- **Indicative length:** 500–800 words.
- **Purpose:** provide a coherent understanding of the subject and its important relationships.
- **Include as relevant:** essential context; how or why it works; causes and consequences; key dependencies; examples; important caveats; distinction between established facts and interpretation.
- **Use for:** unfamiliar concepts, science and technology topics, social or economic issues, and subjects where understanding matters more than simply knowing the headline.

### L3 — Deepening

- **Indicative length:** 1,200–2,000 words.
- **Purpose:** enable informed independent analysis or practical application.
- **Include as relevant:** mechanisms and causal relationships; evidence and reasoning; arguments and counterarguments; limitations and uncertainties; alternative interpretations; practical implications; relevant examples and verification paths.
- **Use for:** complex technical subjects, architecture, consequential decisions, professional topics, and questions requiring critical evaluation.

These word ranges are starting defaults, not quotas. A concise answer may be appropriate even at L2 or L3 if the subject is narrow. A subject may require more space if omitting context would make it misleading. Never pad content to reach a target.

## Choose the level

Consider these factors together:

1. **Purpose:** recognition, understanding, evaluation, decision, or application.
2. **Complexity:** number of concepts, dependencies, and causal relationships.
3. **Novelty:** how much foundational context the intended reader is likely to need.
4. **Consequence:** how costly misunderstanding would be.
5. **Scope:** how many distinct questions the material must answer.

Practical defaults:

| Information type | Starting level |
|---|---|
| Routine current events and simple updates | L1 |
| Science and discoveries | L2 |
| AI and emerging technologies | L2–L3 |
| System architecture and complex technical subjects | L3 |
| New concepts and ideas | L2–L3 |
| Social and economic issues | L2 |
| Professional or operational analysis | L2–L3 |

These are defaults, not rigid classifications. Use the task's purpose and complexity to decide.

## Shape the material

After selecting a level, specify the information profile:

- **Context:** provide only the background needed to understand the subject. Explain unfamiliar terms when they are necessary.
- **Information density:** prioritize meaningful facts, reasoning, and implications. Remove repetition, filler, generic introductions, and details that do not advance the purpose.
- **Mechanisms and relationships:** explain how things work and why outcomes follow when that is central to understanding.
- **Examples and analogies:** use only when they clarify an abstract or unfamiliar point. Do not add them decoratively.
- **Evidence and uncertainty:** distinguish facts, claims, interpretations, estimates, and unknowns. Do not present an inference as an established fact.
- **Balance:** include material counterarguments, limitations, and alternative explanations when they materially affect understanding.
- **Structure:** order information from orientation and context toward explanation, evidence, and implications. Use headings, lists, tables, or summaries only when they improve comprehension.
- **Prior knowledge:** avoid teaching basics the audience is likely to know. Do not assume specialist knowledge merely from a broad job title; use task context and explicit signals.

## Separate length from difficulty

Length and intellectual difficulty are independent.

A short text can contain difficult ideas; a long text can be easy. Do not simplify important concepts merely to meet a word target. Do not expand an explanation merely to make it appear thorough.

The objective is sufficient understanding with the least unnecessary cognitive and reading effort—not the shortest possible text.

## Adapt to user feedback

Use natural feedback as the only required calibration mechanism. Do not initiate surveys, reading tests, memory tests, or routine measurement.

Interpret feedback in context:

| User feedback | Adaptation |
|---|---|
| "Too much information" | Reduce scope or secondary detail; preserve essential context and reasoning. |
| "Not enough context" | Add the missing background and explain necessary terms or relationships. |
| "Too superficial" | Increase analytical depth, evidence, mechanisms, or implications. |
| "Too detailed" | Remove low-value detail and prioritize the main line of reasoning. |
| "Missing the mechanism" | Explain how or why the process works. |
| "I already know this" | Reduce familiar foundations and move to the relevant new or advanced material. |
| "Expand this" / "This is interesting" | Deepen the requested subject, usually toward L3. |
| "Not insightful" | Add a genuinely useful perspective, tension, implication, or unresolved question; do not manufacture novelty. |

### Scope of feedback

- Treat feedback about one specific deliverable as local unless the user clearly expresses a general preference.
- Treat repeated or explicitly general feedback as a candidate change to the user's broader preferences.
- Do not infer a permanent preference from one isolated comment.
- Apply relevant established feedback without asking the user to repeat it.
- Do not claim that a preference has been permanently saved unless the environment actually supports that action.

## Execution profile

Before producing information, make an internal choice using this compact profile. It is a planning aid, not a required output format.

```yaml
information_profile:
  level: L1 | L2 | L3
  target_length: indicative range, adjusted to task
  context: minimal | essential | expanded
  information_density: high
  mechanisms: omit | explain | analyze
  examples: only_when_useful
  evidence_and_uncertainty: explicit
  feedback_scope: local_unless_general
```

Expose the selected level and rationale only when useful, requested, or helpful for transparency. Do not add repetitive process commentary to every answer.

## Boundaries

This skill does not:

- determine whether a claim is true or perform source research;
- choose browsing, database, or other tools;
- define a report, HTML, PDF, slide, or code format;
- dictate visual styling or document layout;
- replace domain-specific safety, accuracy, or professional requirements;
- force every conversational response into L1, L2, or L3 word counts.

Follow the task's requested format and other applicable instructions. Use this skill only to shape the depth and presentation of information.

## Final quality check

Before delivery, verify:

1. Does the selected depth match the purpose and complexity?
2. Is there enough context to understand the subject without unnecessary background?
3. Are the key mechanisms, relationships, and implications explained where needed?
4. Are facts distinguishable from interpretations and uncertainties?
5. Does each section contribute meaningful information?
6. Has the material avoided both oversimplification and unnecessary detail?
7. Has relevant user feedback been applied at the correct scope?
