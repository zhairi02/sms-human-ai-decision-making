# Technical Design and Human Reliance on AI-Assisted Decision-Making in High-Stakes Contexts

Systematic Mapping Study - Master 1 MIAGE, Université Paris Nanterre, Research and Development (2026–2027).

This repository documents the R3 mapping, based on the OpenAlex searches of 24 November 2026 and the screening completed up to 6 December 2026. The mapping is limited to the selected corpus; it is not an exhaustive review.

## Files

- `search_protocol.md`: exact search queries, date limits and eligibility criteria.
- `data/raw/openalex_S1.csv` and `openalex_S2.csv`: metadata-only snapshots of the original exports (3,751 and 1,577 records). Row order and identifiers are preserved; abstract availability is recorded without redistributing abstract text.
- `data/processed/screening_ledger.csv`: all S2 records and their recorded statuses, including unscreened notices and metadata exclusions.
- `data/processed/provisional_extraction.csv`: extraction data for the 41 mapped studies.
- `data/processed/r2_screening_log.csv`, `r3_pass1_ledger.csv`, `r3_pass1_extraction.csv`, `r3_pass2_decisions.csv`, `r3_pass2_extraction.csv` and `r3_coding_details.csv`: inputs and intermediate records for the consolidated tables.
- `data/processed/publication_venues.csv`, `domain_factor_counts.csv`, `metric_family_counts.csv`: demographic counts and the input to the mapping figure.
- `data/processed/selected_findings.csv`: sources for three illustrative outcomes (not a full outcome synthesis).

## Reproduction

Run from the root of the repository:

```sh
python3 -m pip install -r requirements.txt
python3 scripts/build_tables.py
python3 scripts/demographics.py
```

The scripts reconstruct the consolidated tables and descriptive counts from recorded decisions and classifications. The original prioritisation script (`scripts/triage_original.py`) is included for transparency; it can only be run with the original S2 export containing abstracts, which is not published here. The exact queries and identifiers enable retrieval of the source records subject to access and licensing. A fresh search may return different results because OpenAlex changes over time. The original full exports are retained locally and may be made available to the examiner subject to access and redistribution rights. No article full texts or abstract texts are redistributed. Screening judgments are not independently reproduced by the scripts.

## Screening scope

Of 1,577 S2 records, 671 were excluded by metadata filters and 906 remained. 157 received individual screening decisions: 38 provisional inclusions, 90 exclusions and 29 unresolved decisions. 749 were not individually screened. Three complementary studies give a mapped corpus of 41. Eligibility and classification rely primarily on abstracts; systematic full-text verification and iterative snowballing were not completed. The P32 participant count (30 pediatricians, 15 per group) was checked in the publisher full text: https://doi.org/10.1186/s12911-026-03818-1. No screening decisions or demographic counts changed.

AI assistance was used for planning, screening/classification support, data processing, scripts and drafting/revising the report and its presentation of results.
