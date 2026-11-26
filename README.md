# Machine Learning on Unstructured EHR Text for Neurodegenerative Disease — Systematic Review

A systematic literature review of machine-learning methods applied to
unstructured electronic health record text for neurodegenerative diseases (NDDs).

The repository keeps every stage, from database searches to the synthesis, so the review can be reproduced, updated and audited.


| |                                           |
| --- |-------------------------------------------|
| **Reviewer** | Aqila Farahmand, University of Luxembourg |
| **Screening platform** | Covidence and Rayyan                      |
| **Synthesis** | Synthesis, Python                         |
| **Included** | 40 studies + 3 linked secondary reports   |
| **Last updated** | 2026-11-26                                |

## Review status

| Stage                             | Folder                                         | Notes                                                              |
|-----------------------------------|------------------------------------------------|--------------------------------------------------------------------|
| Protocol and eligibility criteria | [`01_protocol`](01_protocol)                   | criteria and scope decision recorded · OSF registration doi        |
| Database searches                 | [`02_search`](02_search)                       | search strings, search log and raw exports                         |
| Deduplication                     | [`03_deduplication/merged_dedupted_dataset.ris`](03_deduplication )       |                                                                    |
| Screening                         | [`04_screening`](04_screening)                 | screening stages including: title/abstract and full-text decisions |
| Full texts                        | [`05_full_texts`](05_full_texts)               |                                                                    |
| Data extraction                   | [`06_data_extraction`](06_data_extraction)     |                                                                    |
| Quality assessements              | [`07_quality_assessment`](07_quality_assessment) |                                                                    |
| Synthesis                         | [`08_synthesis`](08_synthesis)                 |                                                                    |

## Objective and research questions

To systematically review machine learning methods for neurodegenerative using unstructured EHRs text. 
Full text: [`01_protocol/research_objective.md`](01_protocol/research_objective.md).

Eligibility follows PECOS ([`01_protocol/eligibility_criteria_PECOS.md`](01_protocol/eligibility_criteria_PECOS.md)).
Since 17 Nov 2026 only clinician-written free text from routine care is eligible (data-source levels D1 and D2).

## Repository structure

```text
slr-ml-unstructured-ehr-ndd/
├── README.md                    this file
├── LICENSE                      MIT 
├── requirements.txt             Python dependencies
├── Makefile                     make csv | make synthesis | make verify
├── 01_protocol/                 objective, RQs, PECOS criteria, scope decisions, registration
├── 02_search/                   search strings per database, search_log.csv, raw exports from databases
├── 03_deduplication/            deduplication log and de-duplicated final list 
├── 04_screening/                title/abstract and full-text screening decisions, prisma_2020.pdf
├── 05_full_texts/               link to the pdf files of all included studies
├── 06_data_extraction/          master file (.xlsx) + one CSV per sheet + extraction template
├── 07_quality_assessment/        risk-of-bias template
├── 08_synthesis/
│   ├── code/                    slr_synthesis.py, 
│   ├── data/geo/                map boundaries for Figures 14–15
│   ├── outputs/                 synthesis_dataset.csv, synthesis_tables/*.csv, figures/*.png
├── docs/                        data_dictionary.md
└── scripts/                     export_extraction_csv.py
```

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