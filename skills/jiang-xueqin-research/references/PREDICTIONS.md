# Forecast classification and review

## 1. What qualifies as a forecast?

Classify future-oriented statements before recording them.

| Type | Definition | Track as forecast? |
|---|---|---|
| Explicit event forecast | A future event or outcome is asserted with identifiable content | Yes |
| Conditional forecast | An outcome is expected if stated conditions occur | Yes, preserve conditions |
| Trend projection | Directional change over a stated or inferable period | Yes, but use trend-specific criteria |
| Scenario | One possible future path among several | Track as scenario, not as a definite prediction |
| Hypothesis | A proposed causal explanation that may imply future consequences | Not unless a future outcome is actually asserted |
| Speculation | Vague possibility without a sufficiently identifiable proposition | No; optionally note as speculation |
| Rhetorical statement | Question, metaphor, or persuasive device rather than an asserted future claim | No |

Do not force a statement into the forecast register merely because it mentions the future.

## 2. Preserve the original statement

For every tracked item, preserve:
- original wording or the shortest faithful extract needed;
- source title and canonical URL;
- source locator (timestamp, page, section, or transcript passage);
- date stated;
- original time horizon and conditions;
- whether a probability was explicitly stated.

A normalized interpretation may clarify the proposition but must be labelled as analyst interpretation. It must not replace or silently improve the original wording.

Do not invent:
- a deadline;
- a probability;
- a geographic or actor scope;
- a condition;
- an observable success criterion;
- a degree of certainty.

## 3. Resolution criteria

A forecast is fairly assessable only when its outcome can be compared with observable evidence.

Before evaluating, identify:
- event or trend being forecast;
- relevant actors, geography, and scope;
- time horizon;
- stated conditions;
- observable success/failure criteria;
- ambiguity that could change the result.

If the wording is too vague, retain it as ambiguous or unresolvable. Do not retrofit a convenient criterion after an event occurs.

For conditional forecasts, evaluate whether the condition occurred before judging the outcome. If the condition did not occur, do not automatically classify the forecast as failed.

For trend projections, define the relevant measure and comparison period. Avoid declaring success based on a single anecdote.

## 4. Status vocabulary

Use statuses that reflect the available evidence:

- `OPEN`: the horizon has not elapsed or the outcome remains in progress.
- `MET`: the predefined observable criterion was met.
- `NOT_MET`: the criterion was not met by the end of the defined horizon.
- `PARTIAL`: only part of a multi-part or directional forecast was met.
- `CONDITION_NOT_TRIGGERED`: a stated prerequisite did not occur.
- `EXPIRED_UNRESOLVED`: the horizon elapsed but the outcome cannot be fairly determined.
- `UNRESOLVABLE`: the original wording lacks a defensible resolution criterion.
- `DISPUTED`: credible evidence conflicts about whether the criterion was met.

Do not reduce every forecast to a binary correct/incorrect score.

## 5. Later revisions and clarifications

A later statement is a separate historical event:
- `CLARIFICATION`: explains the original meaning without changing it;
- `CONDITION_ADDED`: introduces a condition not clearly present before;
- `HORIZON_CHANGED`: changes the time horizon;
- `SCOPE_CHANGED`: changes actors, geography, or event definition;
- `FORECAST_REVISED`: materially changes the expected outcome;
- `FORECAST_WITHDRAWN`: explicitly retracts the earlier forecast.

Link the later statement to the earlier one. Never edit the original wording or make it appear that the later clarification was present from the start.

## 6. Evaluation discipline

- Evaluate against the original criteria, not a post hoc interpretation.
- Use independent evidence appropriate to the event.
- Record evidence sources and the date of evaluation.
- Separate outcome assessment from assessment of the reasoning process.
- A correct outcome does not prove that the argument was sound.
- An incorrect outcome does not by itself prove that the reasoning was irrational.
- Do not assign a numeric accuracy score without a defined, defensible scoring method and sufficient comparable observations.
- Do not infer calibration from a small or selectively collected sample.
- Report unresolved and disputed cases rather than hiding them.

## 7. Review cadence

Review open forecasts when:
- their stated horizon approaches or expires;
- a material event changes their status;
- a later author statement clarifies or revises them;
- a scheduled periodic review is requested.

A periodic review should prioritize forecasts whose resolution status may have changed. Do not re-evaluate every open forecast on every daily run without a reason.
