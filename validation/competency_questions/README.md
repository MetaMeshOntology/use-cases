# MMO Competency-Question Suite

This directory contains the executable competency questions for the MMO
synthetic mental health use case. It tests integration across the MMO core,
CDF, all 10 domain modules, and the 50-variable use-case graph.

The suite is intentionally centralized here. Syntax, OWL profile, and logical
consistency checks remain owned by the MMO, CDF, and domain-module repositories;
cross-repository retrieval and traceability are integration concerns and are
therefore tested in `use-cases`.

## Scope

The suite evaluates:

1. retrieval of all 50 synthetic data points;
2. patient-link completeness;
3. five-data-point coverage for each of the 10 modules;
4. traversal from use-case resources through module classes to CDF anchors;
5. provenance coverage for every used module class;
6. explicit external SKOS mapping coverage;
7. FHIR Quantity completeness;
8. one complete worked mapping chain;
9. retrieval of the distinct CDF anchors represented in the scenario; and
10. one selected OWL entailment after OWL-RL materialization; and
11. the absence of FHIR Quantity values on ICD-10 data points.

Four negative controls verify that the suite detects a missing patient link,
an incomplete FHIR Quantity, missing module provenance, and an ICD-10 data
point with an inappropriate FHIR Quantity value.

## Reproducible execution

The repositories must be sibling directories under one workspace, as documented
by the MMO project architecture. From the `use-cases` repository, run:

```bash
python -m pip install -r requirements-validation.txt
python scripts/run_competency_questions.py
```

For the checked-out workspace, the repository-local environment can be used:

```bash
.venv/bin/python scripts/run_competency_questions.py
```

The process exits with status 1 if an expected result differs, a query raises an
exception, or a negative control is not detected.

## Version and provenance controls

`manifest.json` records every input file and declared ontology version. Each run
adds the input SHA-256 digest, repository commit, and input-file dirty state to
the JSON report. The expected values are committed separately from observed
results. They must be reviewed before a modified query is executed; they must
not be changed merely to make a failing run pass.

Generated reports are written to `reports/`:

- `competency-question-report.json` — machine-readable complete result;
- `competency-question-report.md` — human-readable summary; and
- `competency-question-report.junit.xml` — CI-compatible test report.

Execution durations are recorded for reproducibility only and are not evidence
of production performance or scalability.

## Interpretation boundary

A passing suite establishes the specified retrieval, traceability, integrity,
and selected entailment behavior for the recorded input files. It does not
establish clinical validity, mapping completeness, interoperability between
deployed systems, production scalability, or correctness of every possible
inference.
