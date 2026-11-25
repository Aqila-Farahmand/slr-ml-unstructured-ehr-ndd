# Data Extraction — Sivarajkumar et al. 2024 (Rule-based, ML and LLaMA 2 sleep extraction from AD notes, UPMC)

Nov 4, 2026 · @Aqila

## Study summary

Verdict: **Include (S054).** The study extracts 7 sleep concepts from routine, de-identified UPMC clinical notes of patients with Alzheimer's disease. It compares a rule-based NLP algorithm (nlp4sleep on MedTagger), four classic ML classifiers and LLaMA 2 (chain-of-thought prompting and LoRA fine-tuning) on 570 annotated documents from 482 patients. The rule-based algorithm had the best F1 for every concept (0.91–1.00); fine-tuned LLaMA 2 came second (0.78–1.00).

Source: the published JAMIA PDF (ocae177), read in full. It replaces the earlier provisional version built from the preprint.

| Item | Value |
| --- | --- |
| Study | Sivarajkumar S, Tam TYC, Mohammad HA, Viggiano S, Oniani D, Visweswaran S, Wang Y. J Am Med Inform Assoc 2024;31(10):2217–2227 |
| Setting | University of Pittsburgh Medical Center (UPMC), notes via the Pitt Health Record Research Request (R3) service |
| Corpus | 7,266 AD patients → \~1.1 M notes (2016–2020) → 379k after de-duplication → 192k "adSLEEP" keyword corpus → 570 annotated documents (482 patients) |
| Models | Rule-based nlp4sleep; DT, LR, KNN, SVM on TF-IDF; LLaMA 2-CoT; LLaMA 2-SFT (LoRA) |
| Performance | Rule-based F1: daytime sleepiness 1.00, sleep duration 1.00, night wakings 0.99, napping 0.98, snoring 0.97, sleep problem 0.91, bad sleep quality 0.91 |

**PECOS screening**

| Criterion | Evidence | Met? |
| --- | --- | --- |
| Population | Patients with an AD diagnosis (ICD-10 G30.0/G30.1/G30.8/G30.9) in 2020 | Yes |
| Exposure | Rule-based NLP, classic ML and LLMs on unstructured clinical notes | Yes |
| Exposure exclusions | Real routine EHR notes (UPMC), not public or synthetic | Pass |
| Outcome | Sensitivity, specificity, PPV, weighted F1, AUROC per concept on a hold-out test set | Yes |
| Data source | UPMC de-identified clinical notes via Pitt R3 | Yes |

Suggested handling: include. This is an information-extraction study (like S016, S039, S051) and the primary study behind the ENACT sleep task (S053); link S053 to it as a secondary report. RQ1: a direct comparison of rule-based, classic ML and LLM methods.

## 1. Identification

A 2024 JAMIA research article from the University of Pittsburgh (Intelligent Systems Program, Health Information Management, Biomedical Informatics, CTSI), funded by Pitt and NIH.

| Field | Extracted value |
| --- | --- |
| Paper title | Extraction of sleep information from clinical notes of Alzheimer's disease patients using natural language processing |
| Citation | Sivarajkumar S, Tam TYC, Mohammad HA, Viggiano S, Oniani D, Visweswaran S, Wang Y. Extraction of sleep information from clinical notes of Alzheimer's disease patients using natural language processing. J Am Med Inform Assoc. 2024;31(10):2217–2227. doi:10.1093/jamia/ocae177 |
| Publication year | 2024 (received 29 Feb 2024; revised 19 Jun 2024; accepted 1 Jul 2024; online 13 Jul 2024) |
| Journal | Journal of the American Medical Informatics Association, vol. 31, issue 10, 2217–2227 |
| Article type / access | Research and Applications; not open access (© Authors, OUP, all rights reserved); preprints on medRxiv and arXiv |
| Contact name | Yanshan Wang (corresponding author) |
| Institution | Department of Health Information Management, University of Pittsburgh |
| Email | yanshan.wang@pitt.edu |
| Address | 6026 Forbes Tower, Pittsburgh, PA 15260, USA |
| Sponsorship source | University of Pittsburgh Momentum Funds; NIH UL1TR001857, U24TR004111, R01LM014306 |
| Country | USA |
| Setting | UPMC health system; notes via Pitt Health Record Research Request (R3) service |
| Comments | University of Pittsburgh IRB approval. No conflicts of interest. Code: github.com/OHNLP/nlp4sleep (rule-based) and OHNLP MedTagger; no code for ML or LLM models. Supplementary annotation guideline (Table A1) |

## 2. Methods

This is a retrospective, single-site information-extraction study that compares three families of methods on one hold-out test set.

| Field | Extracted value |
| --- | --- |
| Study design | Retrospective NLP development and evaluation; 570 annotated documents split 70% training (399) / 30% test (171). Table 6 lists 350 / 220 documents per binary concept, which does not match the text |
| Group | Not applicable (document-level concept labels) |
| Clinical phenotype | Sleep in Alzheimer's disease: snoring, napping, sleep problem, bad sleep quality, daytime sleepiness, night wakings, sleep duration (short ≤ 6 h, medium 6–8 h, long ≥ 8 h) |
| Unstructured EHR text | UPMC clinical notes (discharge summaries, outpatient notes, physician reports) created 1 Jan 2016–31 Dec 2020 and after the AD index date; documents merged by ID, near-duplicates removed (cosine > 0.9), then fuzzy keyword retrieval (27 sleep keywords) |
| Method and model architecture | (1) Rule-based nlp4sleep: MedTagger (UIMA) regex rules built on the training set; keywords from UMLS synonyms (top-down) and top-3 Word2Vec neighbours (bottom-up); MedTagger negation and hypothetical detection; majority vote to document label. (2) ML (scikit-learn): DT, LR, KNN, SVM on TF-IDF, tuned by 5-fold CV grid search (best DT depth 10 / split 4; LR C = 1; KNN k = 7 Euclidean; SVM RBF C = 1). (3) LLaMA 2-CoT: concept-specific chain-of-thought prompts. (4) LLaMA 2-SFT: LoRA instruction tuning (rank 64, alpha 16, dropout 0.1, 10 epochs, AdamW lr 2e-4, weight decay 0.001, max grad norm 0.3); model size not stated |
| Annotation | 2 health-informatics students plus a third-party judge; guidelines refined on 2 batches of 20 documents until IAA > 0.60 (Cohen's kappa 0.68); remaining 530 annotated; mention annotations aggregated to document labels; \~2 h per document |
| Data harmonisation and interoperability | Concept keywords anchored to UMLS; algorithm released through the OHNLP consortium; ENACT cross-site testing planned (reported in S053) |
| Semantic fidelity evaluation | Document-level comparison with the adjudicated gold standard; error analysis of rule-based false positives and negatives |

## 3. Population

The annotated corpus comes from 482 AD patients, who are very old (mean age 84.7), mostly female and mostly White. Demographics are reported for these 482 only, not for the full cohort of 7,266.

| Field | Extracted value |
| --- | --- |
| Inclusion criteria | AD diagnosis (ICD-10 G30.0, G30.1, G30.8, G30.9) recorded 1 Jan–31 Dec 2020 at UPMC; notes after the AD index date |
| Exclusion criteria | Not reported (duplicate and non-sleep documents removed) |
| Study dates | Notes 1 Jan 2016–31 Dec 2020 |
| Total sample | 7,266 patients; \~1.1 M notes → 379k → 192k adSLEEP → 570 randomly sampled annotated documents from 482 patients (mean 1,197 tokens per note) |
| Withdrawals | Not applicable |
| Mean age (≥ 65) ± SD | 84.7 years (annotated cohort; SD not reported) |
| NDD | Alzheimer's disease |

**Baseline characteristics (Table 5, annotated corpus, n = 482)**

| Characteristic | n (%) |
| --- | --- |
| Female | 309 (64.1%) |
| Male | 173 (35.9%) |
| White | 430 (89.2%) |
| Black | 47 (9.8%) |
| Other race | 5 (1%) |
| Hispanic or Latino | 3 (0.6%) |
| Not Hispanic or Latino | 456 (94.6%) |

**Concept prevalence in the 570 gold-standard documents (Table 6):** night wakings 139 (24.4%), daytime sleepiness 137 (24%), sleep problem 94 (16.5%), snoring 81 (14%), bad sleep quality 70 (12.3%), napping 41 (7.2%); sleep duration short 320 / medium 159 / long 91.

## 4. Interventions

| Characteristic | Status | Details |
| --- | --- | --- |
| Classic ML | Used | Decision tree, logistic regression, KNN, SVM on TF-IDF features; 5-fold CV grid search |
| Deep learning | Not used | No neural classifier other than the LLMs |
| LLMs | Used | LLaMA 2 with chain-of-thought prompting; LLaMA 2 with LoRA instruction tuning (SFT); model size not stated |
| Multimodal learning | Not used | Notes only; codes, surveys, polysomnography and MSLT named as not used |
| GNNs | Not used | — |
| NLP | Used | Rule-based nlp4sleep on MedTagger (regex, negation and hypothetical detection); Word2Vec for lexicon expansion |
| Federated learning | Not used | Single site |

## 5. Outcomes

| Outcome | Reported? | Scale | Range | Unit | Direction | Data value | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Validation techniques | Yes | Categorical (validation design) | None → prospective | NA | More independent = more rigorous | 70/30 hold-out (399 / 171 documents) on 570 annotated UPMC documents; 5-fold CV for ML tuning | Single site; split counts inconsistent with Table 6 (350 / 220). Cross-site testing planned via ENACT (S053) |
| Reported model performance | Yes | Sensitivity; specificity; PPV; weighted F1; AUROC | 0–1 | Proportion | Higher is better | Rule-based weighted F1 0.91–1.00 across 7 concepts (best for all); LLaMA 2-SFT 0.78–1.00; best classic ML (SVM) 0.63–0.87; LLaMA 2-CoT 0.39–0.83 | AUROC not computable for sleep duration (multi-class); no CIs |
| Clinical workflow readiness | Yes | Ordinal readiness level | R1–R5 | Level | Higher is better | R2 Retrospective development: trained and tested on historical data from one source, using internal validation only | Rule-based tool released on GitHub (OHNLP); external validation reported only later in S053 |
| Algorithmic bias | No | Fairness metric (subgroup gap) | 0 = no gap | Metric difference | Lower is better | Not assessed | Annotated cohort 89.2% White, 64.1% female |
| XAI mechanisms | Partial | Categorical (method) | None → local + global | NA | Presence is better | Rule-based regex rules transparent by design (Table 4); error analysis of false positives and negatives | No explanation method for ML or LLM models |
| Privacy principles and safeguards | Yes | Checklist of safeguards | 0–n | Count | Higher is better | 3 (IRB approval; de-identified notes via R3; open-source local LLM, no external API) | Local deployment inferred from LLaMA 2 being open source; not stated explicitly |

**Weighted F1 by method and concept (Table 7)**

| Method | Daytime sleepiness | Napping | Night wakings | Sleep problem | Bad sleep quality | Snoring | Sleep duration |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Rule-based NLP | 1.00 | 0.98 | 0.99 | 0.91 | 0.91 | 0.97 | 1.00 |
| LLaMA 2-SFT | 0.91 | 0.88 | 0.96 | 0.89 | 0.84 | 0.78 | 1.00 |
| SVM | 0.84 | 0.74 | 0.87 | 0.63 | 0.63 | 0.75 | 0.84 |
| KNN | 0.88 | 0.79 | 0.82 | 0.68 | 0.74 | 0.71 | 0.86 |
| DT | 0.90 | 0.98 | 0.81 | 0.74 | 0.58 | 0.75 | 0.76 |
| LR | 0.81 | 0.48 | 0.86 | 0.59 | 0.45 | 0.46 | 0.71 |
| LLaMA 2-CoT | 0.57 | 0.58 | 0.39 | 0.83 | 0.70 | 0.79 | 0.67 |

**PPV and AUROC for the two leading methods (Table 7)**

| Method / metric | Daytime sleepiness | Napping | Night wakings | Sleep problem | Bad sleep quality | Snoring | Sleep duration |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Rule-based PPV | 1.00 | 0.50 | 0.75 | 0.80 | 0.60 | 0.89 | 1.00 |
| Rule-based AUROC | 1.00 | 0.97 | 0.98 | 0.92 | 0.50 | 0.86 | — |
| LLaMA 2-SFT PPV | 0.92 | 0.85 | 0.93 | 0.89 | 0.84 | 0.83 | 1.00 |
| LLaMA 2-SFT AUROC | 0.91 | 0.82 | 0.90 | 0.89 | 0.87 | 0.87 | — |

Rows follow the table's printed order (sensitivity, specificity, F1, PPV, AUROC). The text conflicts with the table in places: it says snoring PPV is 0.94 (the table shows 0.94 as sensitivity), napping specificity is 0.5 (the table shows 0.99) and rule-based sensitivity is perfect across the board (napping 0.50, bad sleep quality 0.62). Rule-based AUROC for bad sleep quality is 0.50 despite F1 0.91.

## Mapping to RQ1–RQ4 and extractor flags

| RQ | Level | Contribution |
| --- | --- | --- |
| RQ1 Algorithmic spectrum | High | Direct comparison of rule-based NLP, classic ML (DT, LR, KNN, SVM) and LLaMA 2 (CoT prompting vs LoRA fine-tuning) on the same AD notes; rule-based wins, fine-tuned LLM close behind, CoT and ML weakest on sparse concepts |
| RQ2 Harmonisation | Medium | UMLS-anchored lexicon; tool distributed through OHNLP and later deployed into the ENACT CDM (S053) |
| RQ3 Multimodal / federated | Low | Notes only; single site |
| RQ4 Validation, fairness, translation | Low | Single-site hold-out, no CIs; no fairness or calibration; R2 |

**Extractor flags**

- Split counts disagree: text says 399 / 171; Table 6 sums to 350 / 220 for every binary concept.
- Several text claims conflict with Table 7 (snoring PPV, napping specificity, "perfect sensitivity"); this extraction uses the table.
- The 570 notes were sampled from keyword-retrieved documents, so performance applies to sleep-keyword notes and not to all notes; AD is defined by ICD codes only.
- Small gold standard (171 test documents, 10–35 positives per concept); no confidence intervals.
- LLaMA 2 model size not reported; no code for ML or LLM models.
- Companion to S053 (ENACT, same Pitt group): link S053 as a secondary report.
