# Search protocol

Database: OpenAlex. Search fields: title, abstract, keywords. Both exports obtained on 24 November 2026.

## S1 — secondary studies

No date filter.

```text
("artificial intelligence" OR "human-AI" OR "machine learning" OR "algorithm-assisted") AND ("decision making" OR "decision support") AND ("automation bias" OR "reliance" OR "trust") AND ("systematic mapping" OR "systematic review" OR "scoping review" OR "literature review" OR "survey")
```

## S2 — primary studies

OpenAlex publication-year filter: 2015–2026. A publication-date check on the export excludes records dated after 24 November 2026.

```text
("automation bias" OR "overreliance" OR "appropriate reliance" OR "incorrect advice" OR "trust calibration") AND ("artificial intelligence" OR "AI-assisted" OR "machine learning" OR "algorithmic advice") AND ("healthcare" OR "clinical" OR "diagnosis" OR "radiology" OR "judicial" OR "criminal justice" OR "face matching" OR "face recognition" OR "high-stakes" OR "safety-critical" OR "finance" OR "aviation")
```

## Criteria (from R2)

- IC1: Published 1 January 2015 to 24 November 2026, in English.
- IC2: Scientific journal article or conference paper.
- IC3: Primary empirical research involving human decision-makers.
- IC4: AI-assisted decision task in a high-stakes domain, including simulated tasks.
- IC5: At least one relevant technical or interaction factor and extractable decision-related findings.
- EC1: Duplicate records, secondary studies, opinions or non-eligible publication types.
- EC2: Purely technical model evaluations without human decision-making.
- EC3: Generic tasks without a clear high-stakes application.
- EC4: No relevant empirical results or no relevant design/interaction factor.

Metadata filters are sequential. Title-only exclusions are recorded separately from title/abstract review. Priority scores are not eligibility decisions. Unscreened and pending records are retained in the ledger. Complementary studies from targeted searches are not counted as S2 records. Full-text verification and iterative snowballing remain to be completed.
