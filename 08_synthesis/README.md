# 08 Synthesis

Synthesis without meta-analysis (SWiM). Tasks, units of analysis (note, section, patient), metrics and prevalence
differ too much to pool, so the code codes every included study into comparable variables, maps the evidence,
plots headline and within-study comparisons, and vote-counts the direction of within-study effects (exact sign test).

## Run

```bash
pip install -r requirements.txt
python 08_synthesis/code/slr_synthesis.py      # or: make synthesis
```

Reads `06_data_extraction/Master_data_extraction_NDD_unstructured_EHR.xlsx` and rewrites everything in `outputs/`.

## Contents

| Path | Content |
| --- | --- |
| `code/slr_synthesis.py` | The whole pipeline. Reviewer-coded variables are dictionaries at the top, each naming its source extraction field |
| `code/verify_against_pdfs.py` | Re-runs the automated checks against the full-text PDFs (`make verify`) |
| `code/verification_claims.py` | Every plotted value with the keywords expected near it in the paper |
| `data/geo/` | Natural Earth country boundaries and US state boundaries for Figures 14–15 |
| `outputs/synthesis_dataset.csv` | One row per included study with all coded synthesis variables (see `docs/data_dictionary.md`) |
| `outputs/synthesis_tables/` | The data behind each figure, as CSV |
| `outputs/figures/` | Figures 1–17 (PNG, 200 dpi) |
| `verification/` | Value-by-value check against the PDFs (page, location, status) and categorical-claim checks |

## Figures

| File | Shows | RQ |
| --- | --- | --- |
| `fig01_prisma_flow` | Study selection from full-text assessment onward (identification counts still to add) | — |
| `fig02_years_by_family` | Studies per year by primary method family | RQ1 |
| `fig03_study_landscape` | NDD targeted, country, care setting, analytic task | — |
| `fig04_evidence_map` | Method families evaluated per study, grouped by task | RQ1 |
| `fig05_head_to_head` | Same-test-set comparisons between method families | RQ1 |
| `fig06_llm_adaptation` | Off-the-shelf prompted LLMs vs task-adapted models | RQ1 |
| `fig07_headline_performance` | Best AUROC and F1 per study, by task (forest-style) | RQ1 |
| `fig08_text_vs_structured` | Note-based vs structured-data models | RQ1, RQ3 |
| `fig09_harmonisation` | Harmonisation target and semantic-fidelity evaluation | RQ2 |
| `fig10_multimodal_federated` | Fusion designs and modalities combined with text | RQ3 |
| `fig11_rq4_trust_readiness` | Validation, CI, calibration, fairness, XAI, privacy; readiness R1–R5 | RQ4 |
| `fig12_xai_and_sources` | Explainability approach; studies per data source | RQ4 |
| `fig13_rq_contribution` | Contribution of each study to RQ1–RQ4 | all |
| `fig14_studies_by_country` | World map, country ranking, continent shares | — |
| `fig15_us_states` | US studies by state of the data source | — |
| `fig16_ndd_coverage_gaps` | NDD types and subtypes against the protocol scope, with gaps | — |
| `fig17_ndd_by_task_and_method` | NDD × task and NDD × method family heatmaps | RQ1 |

## Verification status (25 Nov 2026)

All 121 plotted numeric values were located in the included-study PDFs and read in context (model, metric, test set);
values only in charts or page images were read from rendered pages. Result: 115 verified, 3 corrected, 1 added,
2 not verifiable (secondary reports S053 and S055 not in the PDF set). Categorical claims (OMOP, FHIR, GDPR, APPI,
calibration, federated learning, NDD mentions, publication years) were checked by full-text search with reference
lists excluded. Details: `verification/` and `docs/CHANGELOG.md`.
