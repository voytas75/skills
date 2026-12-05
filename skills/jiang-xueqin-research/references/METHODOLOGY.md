# Research methodology

## 1. Research unit

The primary research unit is an **appearance or publication**, not a URL.

One interview may have:
- an original host page;
- a full video;
- a podcast audio edition;
- a transcript;
- one or more clips;
- reposts and archive copies.

Link these representations to one underlying appearance when evidence supports that relationship. Keep genuinely distinct interviews separate even when their content overlaps.

## 2. Discovery coverage

For recurring monitoring, use the caller's time windows and checkpoint. If none are supplied, use the defaults in `SKILL.md`.

Track coverage explicitly:

| Route | Result state | Meaning |
|---|---|---|
| Checked — candidate found | `FOUND` | One or more candidates were discovered. |
| Checked — no candidate found | `NO_RESULT` | The route was searched successfully but returned no relevant candidate. |
| Attempt failed | `FAILED` | The route could not be searched or retrieved successfully. |
| Not attempted | `NOT_CHECKED` | The route was outside the actual run scope. |
| Partial access | `PARTIAL` | Some results or content were accessible, but coverage is incomplete. |

Never summarize `FAILED`, `NOT_CHECKED`, or `PARTIAL` as “no new publications”.

## 3. Claim taxonomy

Use the narrowest useful category:

- `FACTUAL_ASSERTION`: a statement about an event, condition, actor, date, quantity, or state of the world.
- `CAUSAL_CLAIM`: an assertion that one factor causes or materially contributes to another.
- `INTERPRETATION`: an explanation of the meaning or significance of facts.
- `VALUE_JUDGMENT`: normative or evaluative statement.
- `HYPOTHESIS`: proposed explanation not established by the available evidence.
- `SCENARIO`: a possible future path, not necessarily a prediction.
- `FORECAST`: a future-oriented claim with identifiable outcome or trend.
- `RHETORICAL`: question, analogy, illustration, or persuasive framing not asserted as a factual proposition.

Do not over-segment. Capture claims that support the argument, establish a position, or have independent analytical value.

## 4. Argument reconstruction

Represent the argument as:

`Evidence / premises → assumptions → causal mechanism → conclusion`

For each element, label its source status:

- `EXPLICIT`: stated directly in the source.
- `IMPLICIT`: strongly implied by the source but not stated as a separate premise.
- `ANALYST_INFERRED`: added by the analyst to reconstruct a possible logical bridge.
- `UNKNOWN`: cannot be established from the material.

Do not upgrade an implicit or inferred assumption into an explicit author statement.

Check:
- validity of the inference;
- factual support for each premise;
- causal identification versus correlation;
- omitted variables and alternative causes;
- selection bias and cherry-picking;
- historical analogy fit;
- ambiguity or shifting definitions;
- counterexamples and disconfirming evidence;
- what observation would change the assessment.

A weak argument can lead to a correct conclusion by chance. A logically valid argument can still rely on false premises. Assess these dimensions separately.

## 5. Competing hypotheses

For consequential causal or forecast claims, identify at least one plausible alternative explanation when evidence allows.

For each hypothesis, state:
- what it explains;
- what evidence supports it;
- what evidence weakens it;
- what observable evidence could distinguish it from the author's explanation.

Do not manufacture alternatives merely to create symmetry. If no meaningful alternative can be supported, say so.

## 6. Independent verification

Select sources appropriate to the claim. Examples:
- official statistics or datasets for quantitative claims;
- primary documents for policy or legal claims;
- original historical records and reputable scholarship for historical claims;
- multiple independent, credible reports for developing events.

Separate:
1. what the source itself establishes;
2. what independent sources establish;
3. the analyst's interpretation.

If sources conflict, describe the disagreement and why one source may be more probative. Do not hide contrary evidence.

## 7. Position change and contradiction

Before flagging a contradiction, compare:
- the same subject and entity;
- definitions and scope;
- relevant conditions;
- time horizon;
- whether the later statement is a clarification, qualification, or explicit reversal.

Use these labels:
- `CONSISTENT`;
- `EXTENSION`;
- `QUALIFICATION`;
- `REVISION`;
- `APPARENT_CONTRADICTION`;
- `DIRECT_CONTRADICTION`;
- `INSUFFICIENT_HISTORY`.

Cite both source locations. Do not infer a change of belief from a change of wording alone.

## 8. Analysis depth

### Basic
Use for short, low-information, or repetitive materials:
- source and date;
- central claim;
- one-sentence significance;
- limitations.

### Standard
Use for substantive materials:
- claim inventory;
- explicit premises and assumptions;
- causal mechanism and conclusion;
- critical checks;
- forecast extraction;
- comparison with relevant prior statements.

### Deep
Use for high-value or consequential material:
- full claim map;
- explicit versus reconstructed reasoning;
- independent evidence;
- counterarguments and competing hypotheses;
- logical and causal critique;
- forecast implications and historical comparison;
- unresolved questions and falsification conditions.

Select depth based on novelty, analytical substance, forecast relevance, position change, and evidence quality. Do not use depth as a proxy for certainty.

## 9. Material selection

For a recurring report, include a compact inventory of all credible new candidates. Select up to the configured detailed-analysis limit (default 3) using qualitative judgment across:
- novelty;
- analytical value;
- forecast relevance;
- position change;
- evidence quality.

If more candidates exist than can be analyzed, retain the others in the discovery inventory with their status. Do not hide a material discovery solely because the report has a detailed-analysis limit.

## 10. No-new-material runs

A no-new-material report must state:
- the time window;
- routes successfully checked;
- routes that failed or were unavailable;
- routes not checked;
- whether recovery scanning found older-but-newly-discovered material.

An older analytical context may be included only if its source can be retrieved and verified. Label it clearly as historical context, not a new statement.
