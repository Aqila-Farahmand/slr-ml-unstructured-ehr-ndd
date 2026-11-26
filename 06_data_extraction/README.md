# 06 Data extraction

| Path | Content |
| --- | --- |
| `Master_data_extraction_NDD_unstructured_EHR.xlsx` | **Master copy**, edited by the reviewer. 94 extracted records (40 Include, 2 Secondary report, 52 Exclude) across 13 sheets |
| `master_extraction.csv` | **Reproducibility copy** of the *Master extraction* sheet: header row + one row per record, 94 × 93. The synthesis runs from this file alone |
| `master_extraction_columns.csv` | The 93 fields, with how many records (all / included) fill each one |
| `CHECKSUMS.sha256` | SHA-256 of the workbook and `master_extraction.csv`, proving which workbook version the CSV came from |
| `sheets_csv/` | Every sheet mirrored cell for cell (raw layout), so edits to any sheet show in git diffs |
| `data_extraction_template.md` | Worked extraction for S054 (Sivarajkumar et al. 2024) showing the field structure |

## Workflow

1. Edit the `.xlsx`.
2. Run `python scripts/export_extraction_csv.py` (or `make csv`). It rewrites the CSVs and checksums and stops with
   an error if the CSV does not read back identical to the workbook.
3. Commit the `.xlsx`, the CSVs and `CHECKSUMS.sha256` together.

Check that the files match: `sha256sum -c CHECKSUMS.sha256` (macOS: `shasum -a 256 -c CHECKSUMS.sha256`).

## Reading `master_extraction.csv`

UTF-8 with byte-order mark (Excel opens it with the right characters), comma-separated, standard quoting: the 86
cells with line breaks and all cells with commas are quoted. Empty field = empty cell. All values are text.

```python
import pandas as pd
m = pd.read_csv("06_data_extraction/master_extraction.csv", dtype=str,
                keep_default_na=False, na_values=[""], encoding="utf-8-sig")
included = m[m["Verdict"] == "Include"]        # 40 studies
```

```r
m <- readr::read_csv("06_data_extraction/master_extraction.csv", col_types = readr::cols(.default = "c"), na = "")
```

`keep_default_na=False` matters: without it, a future cell containing text such as "NA" or "None" would be read as missing.
Do not round-trip the CSV through Excel and save it — Excel can reformat values; edit the workbook instead.

Key sheets in the workbook: *Master extraction* (93 fields), *PECOS screening*, *Outcomes long* (long-format
outcomes), *RQ mapping*, *Study-specific tables*, *Legend* (codes: D1–D5 data-source levels, R1–R5 readiness).
Sheets *Summary*, *Data-source hierarchy*, *EHR taxonomy*, *Real-world structured EHR* and *NDD coverage* contain
formulas; their CSV mirrors hold the calculated values.

Known transcription fix still to apply in the workbook: S090 ChatGPT-3.5 exact match is 68.9%, not 69.9%
(see `08_synthesis/verification/numeric_values.csv`).
