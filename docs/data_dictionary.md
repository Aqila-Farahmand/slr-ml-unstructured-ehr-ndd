# Data dictionary

## Study identifiers

`S###` is the record ID assigned at extraction and used in every file. Secondary reports keep their own ID and are
linked to the primary study (S053 → S054, S055 → S081; Zhang MEDINFO 2025 → S083 has no separate ID).

## `08_synthesis/outputs/synthesis_dataset.csv`

One row per included study (n = 40). Columns copied from the workbook are marked *W*; reviewer-coded columns are
marked *C* and are defined in `08_synthesis/code/slr_synthesis.py`.

| Column | Type | Values / definition |
| --- | --- | --- |
| Study ID, Study, Paper title | W | Identifier, short citation, full title |
| Year | W | Publication year (checked against each PDF) |
| Country (coded) | C | Country of the **data source**, not author affiliation; S014 = "Taiwan (probable)" (not stated in paper) |
| Data-source level | W | D1 text only; D2 text + structured routine data (D3–D5 are exclusion levels, see below) |
| Care setting type | W | Hospital / academic, specialist clinic, integrated / veterans, home health, multi-institution / HIE, mental health, primary care, residential aged care, claims-linked warehouse |
| Text language | W | Language of the clinical notes |
| NDD types (coded) | W | `[AD]`, `[ADRD]`, `[MCI]`, `[PD]`, `[DLB]`, `[FTD]`, `[VaD]`, `[ALS]`; suffix `-pooled` = only inside an aggregate ADRD group |
| Task type | C | Information extraction; Case detection / phenotyping; Severity staging / score estimation; Risk prediction / prognosis; Representation learning / subtyping |
| Primary method family | C | Family of the main / proposed model: Rule / lexicon NLP; Classic ML; Deep learning (CNN, RNN, autoencoder, transformer trained from scratch); Encoder transformer (BERT family, fine-tuned); Generative LLM |
| Families evaluated | C | Every family in the study: (M) main model, (C) comparator, baseline or pipeline component |
| Harmonisation target | C | Furthest target reached: Common data model (i2b2 / ENACT); Reference terminology (UMLS / SNOMED CT); Standard instruments or consensus forms; Local schema or data-driven grouping; None |
| Semantic fidelity (coded) | C | How the text-to-structure mapping was checked: Expert gold standard (P/R/F1); Criterion validity vs external measures; Precision-only review; Semantic-similarity metrics; Indirect; Not reported / not applicable |
| Fusion design | C | Text only; Early fusion text + structured EHR; Linkage / covariate adjustment; Joint embedding (knowledge graph); Late fusion text + EHR + speech |
| XAI approach | C | Intrinsic (transparent rules); Global importance / coefficients; Local post hoc (SHAP / attention); LLM rationale or retrieved evidence; Span inspection / error analysis only; None |
| External validation | C | Yes = frozen model tested on another site or period; Partial = re-fine-tuned at a second site, transferred representation or multi-centre random split; No |
| 95% CI reported | C | Yes = 95% CI for the headline metric; Partial = SD over folds, bootstrap mean or significance tests only; No |
| Calibration | C | Yes = calibration assessed (plots, slope / intercept, ICI); No |
| Demographic fairness analysis | C | Yes = performance by ≥ 2 demographic attributes; Partial = one attribute or data-level disparity only; No |
| Optimism flag | C | Yes = extractor flagged a design feature likely to inflate results (e.g. no patient-level split, keyword-sampled or enriched test set, label leakage) |
| Readiness level | W | R1 concept / protocol / proof of concept; R2 retrospective development with internal validation; R3 external or temporal validation; R4 prospective or silent evaluation; R5 deployed in clinical workflow |
| Data source cluster | C | Institution or network when ≥ 2 studies share it; otherwise "Single-study source" |

## Data-source levels (workbook Legend; scope decision 17 Nov 2026)

| Level | Definition | Decision |
| --- | --- | --- |
| D1 | Routine clinician-written free text is the only model input | Include |
| D2 | Free text combined with coded / structured routine data or other modalities | Include |
| D3 | Structured real-world routine data only, no free text | Exclude |
| D4 | Public / benchmark research datasets (ADNI, PPMI, UK Biobank, MIMIC, OASIS, Kaggle) | Exclude |
| D5 | Synthetic or LLM-generated data, research-recorded speech, score sheets, or no patient data | Exclude |

## Synthesis tables (`08_synthesis/outputs/synthesis_tables/`)

| File | Content |
| --- | --- |
| `headline_auroc.csv`, `headline_f1.csv` | Best model per study: value, low, high, interval type (`ci` = 95% CI, `range` = across concepts / sites / horizons) |
| `head_to_head.csv` | Within-study comparisons on the same test set, one row per model |
| `llm_adaptation.csv` | Off-the-shelf prompted LLM vs task-adapted model, per study |
| `text_vs_structured.csv` | Structured-only vs note-based scores |
| `vote_counting.csv` | Direction-of-effect counts with exact two-sided sign test |
| `task_by_family.csv` | Cross-tab of task type × primary method family |
| `studies_by_country.csv`, `studies_by_us_state.csv` | Geography counts with study IDs |
| `ndd_coverage.csv` | NDD types and subtypes: named-target and pooled-only counts, study IDs, status when zero |

## Verification files (`08_synthesis/verification/`)

| File | Content |
| --- | --- |
| `numeric_values.csv` | Every plotted value: figure, study, quantity, value used, value in paper, PDF page, location, status, note |
| `categorical_claims.csv` | Checks of categorical statements (e.g. "no study uses OMOP") and how they were done |
| `ndd_term_mentions.csv` | Study × disease-term counts from the full texts (reference lists excluded) |
| `auto/` | Output of `make verify` (regenerated; finding aid only) |

Status values: Verified; Verified (read from chart / figure / page image); CORRECTED; ADDED; PARTLY VERIFIED; NOT VERIFIED.
