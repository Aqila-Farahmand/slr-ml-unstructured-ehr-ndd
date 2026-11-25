# Machine Learning on Unstructured EHR Text for Neurodegenerative Disease — Systematic Review

Data, code and audit trail for a systematic literature review of machine-learning, NLP and LLM methods applied to
**unstructured electronic health record text** (clinical notes) for **dementia and other neurodegenerative diseases
(NDDs)**. The repository keeps every stage, from database searches to the synthesis, so the review can be
reproduced, updated and audited.

| | |
| --- | --- |
| **Reviewer** | Aqila Farahmand, University of Luxembourg |
| **Screening platform** | Covidence (review 832962) and Rayyan |
| **Synthesis** | Synthesis without meta-analysis (SWiM), Python |
| **Included** | 40 studies + 3 linked secondary reports |
| **Last updated** | 2026-11-25 |

## Review status

| Stage | Folder | Status |
| --- | --- | --- |
| Protocol and eligibility criteria | [`01_protocol`](01_protocol) | ✅ criteria and scope decision recorded · ⬜ registration record to add |
| Database searches | [`02_search`](02_search) | ⬜ strings, search log and raw exports to add |
| Deduplication | [`03_deduplication`](03_deduplication) | ⬜ log and libraries to add |
| Screening | [`04_screening`](04_screening) | ✅ full-text decisions · ⬜ title/abstract exports and identification counts to add |
| Full texts | [`05_full_texts`](05_full_texts) | ✅ PDF-to-study mapping (PDFs kept outside git) |
| Data extraction | [`06_data_extraction`](06_data_extraction) | ✅ master workbook + CSV mirrors |
| Quality appraisal | [`07_quality_appraisal`](07_quality_appraisal) | ⬜ not started (template ready) |
| Synthesis | [`08_synthesis`](08_synthesis) | ✅ 17 figures, tables, verified against full texts |
| Manuscript | [`09_manuscript`](09_manuscript) | ⬜ |

## Objective and research questions

To systematically review AI methods for dementia and related NDDs using EHRs, focusing on ML for unstructured EHR
text, data harmonisation to interoperable models (OMOP, FHIR), federated / hybrid / multimodal learning, and privacy,
trustworthy and explainable AI. Full text: [`01_protocol/research_objective.md`](01_protocol/research_objective.md).

- **RQ1 Algorithmic spectrum:** how classical ML, deep learning, GNNs and LLMs have been applied to NDD clinical text, and how they compare.
- **RQ2 Harmonisation:** which pipelines and common data models convert text into standard representations, and how semantic fidelity is evaluated.
- **RQ3 Multimodal and distributed learning:** how text is fused with other modalities and trained across sites, and what that gains.
- **RQ4 Validation, fairness and translation:** external and subgroup validation, explainability, bias and clinical readiness.

Eligibility follows PECOS ([`01_protocol/eligibility_criteria_PECOS.md`](01_protocol/eligibility_criteria_PECOS.md)).
Since 17 Nov 2026 only clinician-written free text from routine care is eligible (data-source levels D1 and D2).

## Study selection

Counts from full-text assessment onward are final; identification and title/abstract counts are still to be added
from the Covidence / Rayyan exports ([`04_screening/prisma_flow_counts.csv`](04_screening/prisma_flow_counts.csv)).

```mermaid
flowchart TD
    A["Records identified from databases<br/>n = TODO"] --> B["Records screened (title / abstract)<br/>n = TODO"]
    B --> C["Full-text reports assessed<br/>n = 241"]
    C -->|"excluded at full text: 102"| X1[" "]
    C --> D["Moved to full data extraction<br/>n = 137"]
    D -->|"excluded at extraction: 96<br/>(D3 structured only 41 · D4 public data 30 · other 25)"| X2[" "]
    D --> E["Re-review of full-text exclusions<br/>+2 restored (S094, S095)"]
    E --> F["Included: 40 studies<br/>+ 3 secondary reports"]
    style X1 fill:none,stroke:none
    style X2 fill:none,stroke:none
```

## Main findings so far

The synthesis is in [`08_synthesis`](08_synthesis); every plotted number was checked against the full-text PDFs.

- **Methods (RQ1).** The main model was rule-based NLP in 10 studies, classic ML in 9, BERT-family encoders in 8,
  generative LLMs in 8 and other deep learning in 5. On the same test set, rules win narrow concept extraction and
  transformers win tasks that need context. Task-adapted models (fine-tuning, PEFT, retrieval, ensembling) beat
  off-the-shelf prompted LLMs in 6 of 6 studies. Note-based models beat structured-data models in 7 of 7 studies,
  with gains that fade at long prediction horizons.
- **Harmonisation (RQ2).** No study used OMOP; FHIR appears only as a proposal. One study reached a common data model
  (i2b2 / ENACT, via a secondary report).
- **Multimodal and federated (RQ3).** "Multimodal" means text plus coded data; no study fused imaging, EEG or genomics
  with text, and none trained across sites with federated learning.
- **Validation and trust (RQ4).** 33 of 40 studies stop at internal validation; 2 assess calibration; 1 reports
  performance by demographic subgroup; GDPR is named once and APPI never.
- **Where the evidence comes from.** 29 of 40 studies (72.5%) use US data, 14 of them from Massachusetts and New York.
- **Which NDDs.** 36 of 40 studies target only Alzheimer's disease, all-cause dementia or MCI. PSP, MSA, CBD,
  Huntington's disease, spinocerebellar ataxia, prion disease, mixed dementia and Parkinson's disease dementia have no study.

<p align="center">
  <img src="08_synthesis/outputs/figures/fig16_ndd_coverage_gaps.png" width="85%" alt="NDD types and subtypes studied, with gaps"><br>
  <img src="08_synthesis/outputs/figures/fig14_studies_by_country.png" width="85%" alt="Studies by country of the data source">
</p>

## Repository structure

```text
slr-ml-unstructured-ehr-ndd/
├── README.md                    this file
├── CITATION.cff                 how to cite the data and code
├── LICENSE                      MIT (code)
├── LICENSE-DATA.md              proposed CC BY 4.0 for review data (confirm before publishing)
├── requirements.txt             Python dependencies
├── Makefile                     make csv | make synthesis | make verify
├── 01_protocol/                 objective, RQs, PECOS criteria, scope decisions, registration
├── 02_search/                   search strings per database, search_log.csv, raw exports
├── 03_deduplication/            deduplication log and libraries
├── 04_screening/                title/abstract and full-text decisions, prisma_flow_counts.csv
├── 05_full_texts/               PDF-to-study mapping (PDFs themselves git-ignored)
├── 06_data_extraction/          master workbook (.xlsx) + one CSV per sheet + extraction template
├── 07_quality_appraisal/        risk-of-bias template (to do)
├── 08_synthesis/
│   ├── code/                    slr_synthesis.py, verify_against_pdfs.py, verification_claims.py
│   ├── data/geo/                map boundaries for Figures 14–15
│   ├── outputs/                 synthesis_dataset.csv, synthesis_tables/*.csv, figures/*.png
│   └── verification/            value-by-value and claim-by-claim checks against the PDFs
├── 09_manuscript/               drafts, PRISMA 2020 / PRISMA-S checklists
├── docs/                        data_dictionary.md, CHANGELOG.md
└── scripts/                     export_extraction_csv.py
```

Each folder has its own `README.md` describing what belongs there and how to name it.

## Reproduce the synthesis

```bash
git clone <repository-url>
cd slr-ml-unstructured-ehr-ndd
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
make all            # = python scripts/export_extraction_csv.py && python 08_synthesis/code/slr_synthesis.py
```

Without `make`, run the two Python commands directly. The synthesis reads only
`06_data_extraction/Master_data_extraction_NDD_unstructured_EHR.xlsx` and regenerates every file in
`08_synthesis/outputs/`. Tested with Python 3.12, pandas 3.0, matplotlib 3.11, scipy 1.18.

To re-run the checks against the full texts, copy the included-study PDFs into `05_full_texts/pdfs/`, install
poppler (`pdftotext`, `pdfinfo`), and run `make verify`.

## Conventions for keeping records

- **Never edit raw exports.** Database exports go into `02_search/exports/` exactly as downloaded, named
  `<database>_<YYYY-MM-DD>.<ext>`. Derived files are produced by code or by a logged manual step.
- **One master, mirrored.** The extraction workbook is the master; after every edit run `make csv` and commit the
  `.xlsx` and the CSVs together so the change is visible in the diff.
- **Study IDs are permanent.** `S###` IDs are never reused or renumbered; secondary reports link to their primary study.
- **Dates are ISO** (`YYYY-MM-DD`). Every decision, deviation or correction gets a dated entry in
  [`docs/CHANGELOG.md`](docs/CHANGELOG.md).
- **Search updates** get a new row in `02_search/search_log.csv`, a new strategy file and a new export; screening
  and extraction for update records follow the same folders.
- **Releases.** Tag a release at each milestone (e.g. `v1.0-submission`) and archive it on Zenodo to get a DOI for
  `CITATION.cff`.

## What is not in this repository

- **Full-text PDFs** of included studies (publisher copyright). Their location is recorded in
  [`05_full_texts/README.md`](05_full_texts/README.md).
- **Database exports** whose licence forbids redistribution: keep counts and strings, store the files privately.
- **Patient data:** none. All data here are bibliographic records and information extracted from published articles.

## Licence and citation

Code: MIT ([`LICENSE`](LICENSE)). Review data: proposed CC BY 4.0 ([`LICENSE-DATA.md`](LICENSE-DATA.md)) — confirm
before making the repository public. Please cite using [`CITATION.cff`](CITATION.cff).
