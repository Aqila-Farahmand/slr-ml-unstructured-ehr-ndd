# 08 Synthesis

Synthesis without meta-analysis (SWiM)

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

