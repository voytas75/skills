# Provenance and scope

## Original package and public inspiration

This skill and its bundled structural validator are original work prepared for
[voytas75/skills](https://github.com/voytas75/skills) by
[voytas75](https://github.com/voytas75), inspired by the public
[Ontology Anything repository and README](https://github.com/gogoymh/ontology-anything),
its [upstream skill](https://github.com/gogoymh/ontology-anything/blob/v0.1.0/skills/ontology-anything/SKILL.md),
and CLI behavior verified at [v0.1.0](https://github.com/gogoymh/ontology-anything/releases/tag/v0.1.0) during preparation of
the source workflow. That version is the verification baseline, not a promise
that later releases behave identically; use the trusted installed CLI's version
and help when selecting the optional route.

This package is **not** a fork, bundled upstream binary, official integration,
or endorsement by the upstream project. It includes only the original workflow,
its machine-graph contract, and the original Python structural validator; it does
not bundle upstream implementation code or require an upstream installation for
the default route.

## Licensing

The upstream Ontology Anything project is licensed under **Apache-2.0**; consult
its [upstream license](https://github.com/gogoymh/ontology-anything/blob/main/LICENSE)
for that project's terms. The original material in this package is covered by
this repository's root [MIT license](../../LICENSE). The repository's MIT license
does not relicense upstream software. Source attribution identifies inspiration,
not ownership of the upstream project or of ontology-extraction methods.

## Execution and verification limits

- **Default:** extraction and review by the invoking agent using its active
  session model. A hosted agent model is not an offline execution environment;
  respect input authorization and the current model/tool boundary.
- **Optional offline CLI:** a trusted local Ontology Anything executable, selected
  explicitly for the offline route. No binary is included, and the skill does not
  install or upgrade one. `--offline` disables CLI model calls, not every possible
  network operation; a no-network requirement needs authorized local inputs and
  a verified network-disabled environment.
- **Optional Python 3:** the bundled validator uses only the standard library and
  can read JSON from stdin without writing files. If a full local validator is
  unavailable, the contract provides a declared manual fallback; a failed
  available validator must not be bypassed with that fallback.
- **Structural versus semantic checks:** the local validator checks the
  `ontology-extraction/1` structure, coverage consistency, identifiers, provenance
  references, and duplicate/overlap rules. It does not establish quote accuracy,
  entailment, external truth, schema-level meaning, or extraction completeness.
  Source review and independently reconciled coverage remain necessary.
- **Evidence scope:** local package checks and validator tests use synthetic
  pass/fail fixtures. They do not constitute a broad extraction benchmark,
  high-stakes certification, or proof of compatibility with all inputs, models,
  modalities, or CLI releases. The CLI verification baseline above is distinct
  from these package checks; packaging does not imply a new CLI execution test.

Status: **experimental**.
