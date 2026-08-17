# MMO Competency-Question Validation Report

- Suite: `mmo-synthetic-use-case-cq` version `1.0.0`
- Generated: `2026-08-17T13:58:36.442363+00:00`
- Asserted triples: `3651`
- Competency questions: `11/11` passed
- Negative controls: `4/4` passed
- Overall result: `PASS`

## Competency Questions

| ID | Question | Expected | Observed | Result |
|---|---|---:|---:|---|
| CQ-01 | Use-case data-point cardinality | `50` | `50` | PASS |
| CQ-02 | Patient association completeness | `true` | `true` | PASS |
| CQ-03 | Module coverage | `[{"module": "aceso", "count": "5"}, {"module": "aware", "count": "5"}, {"module": "go", "count": "5"}, {"module": "hitop", "count": "5"}, {"module": "icd10", "count": "5"}, {"module": "iso37120", "count": "5"}, {"module": "loinc", "count": "5"}, {"module": "snomed", "count": "5"}, {"module": "soho", "count": "5"}, {"module": "umls", "count": "5"}]` | `[{"module": "aceso", "count": "5"}, {"module": "aware", "count": "5"}, {"module": "go", "count": "5"}, {"module": "hitop", "count": "5"}, {"module": "icd10", "count": "5"}, {"module": "iso37120", "count": "5"}, {"module": "loinc", "count": "5"}, {"module": "snomed", "count": "5"}, {"module": "soho", "count": "5"}, {"module": "umls", "count": "5"}]` | PASS |
| CQ-04 | CDF traversal completeness | `50` | `50` | PASS |
| CQ-05 | Source provenance completeness | `true` | `true` | PASS |
| CQ-06 | External semantic-link coverage | `47` | `47` | PASS |
| CQ-07 | FHIR Quantity completeness | `true` | `true` | PASS |
| CQ-08 | Worked mapping traceability | `true` | `true` | PASS |
| CQ-09 | Distinct CDF-anchor retrieval | `16` | `16` | PASS |
| CQ-10 | Selected OWL entailment | `true` | `true` | PASS |
| CQ-11 | ICD-10 value-structure integrity | `true` | `true` | PASS |

## Negative Controls

| ID | Control | Expected | Observed | Result |
|---|---|---:|---:|---|
| NC-01 | Missing patient association | `false` | `false` | PASS |
| NC-02 | Incomplete FHIR Quantity | `false` | `false` | PASS |
| NC-03 | Missing module provenance | `false` | `false` | PASS |
| NC-04 | ICD-10 data point with FHIR Quantity value | `false` | `false` | PASS |

## Interpretation Boundary

Passing results establish the specified retrieval, traceability, integrity, and selected entailment behavior for the recorded input versions. They do not establish clinical validity, production interoperability, query scalability, or correctness of all possible inferences.
