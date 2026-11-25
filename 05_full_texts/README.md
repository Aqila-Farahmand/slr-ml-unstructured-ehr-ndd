# 05 Full texts

The PDFs of the 40 included studies are **not committed** (publisher copyright). `pdfs/` is git-ignored.

| Path | Content |
| --- | --- |
| `pdf_to_study_mapping.csv` | Each study ID with its paper title, PDF file name, title-match score and match basis |
| `pdfs/` | Put the PDFs here locally to run `make verify`. Keep the master copy in institutional storage |

Where the PDFs are stored (fill in): `<institutional SharePoint / OneDrive path>`

Notes from verification: 21 PDF file names differ from the workbook's *Source PDF* column, so matching uses
paper titles. S049 (Fouladvand et al. 2019) has an unreadable text layer and was matched by its embedded PDF
title and checked from page images. The secondary reports S053 and S055 were not in the PDF set.
