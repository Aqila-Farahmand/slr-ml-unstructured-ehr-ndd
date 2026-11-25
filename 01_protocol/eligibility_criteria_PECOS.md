# Eligibility criteria (PECOS)

Transcribed from the Covidence review set-up (`eligibility_criteria_covidence_PECOS.pdf`, captured 23 Oct 2026,
Covidence review 832962). Keep this file and the PDF in sync; record any change in `docs/CHANGELOG.md`.

| Element | Include | Exclude |
| --- | --- | --- |
| **Population** | Neurodegenerative diseases: dementia, Alzheimer's disease, Parkinson's disease, MCI, FTD, DLB, vascular dementia, MSA, PSP, CBD, ALS, MND, Huntington's disease, spinocerebellar ataxia, prion disease, CJD | Animal studies (rat, mice) |
| **Exposure** | Machine learning applied to unstructured EHR text / clinical notes | Observational, survey, purely statistical studies; clinical trials |
| **Comparison** | — | — |
| **Outcome** | ML systems using unstructured EHR notes for NDDs, with quantitative performance metrics and validation, and qualitative measures: fairness and bias analysis; transparency, explainability, interpretability; privacy, GDPR/APPI compliance; safety, human oversight, clinical responsibility | — |
| **Study design** | — | — |
| **Other** | Studies using unstructured EHRs | Structured datasets only; public datasets such as ADNI |

**Scope decision, 17 Nov 2026** (from the workbook Legend, supersedes 13 Nov): only studies using clinician-written
free text from routine care are included — data-source level D1 (text only) or D2 (text + structured routine data).
D3 structured-only, D4 public/benchmark and D5 non-routine or synthetic data are excluded.
