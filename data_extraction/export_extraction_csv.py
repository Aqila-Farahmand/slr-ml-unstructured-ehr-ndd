"""Export the extraction workbook to CSV. Run after every edit of the workbook:

    python data_extraction/export_extraction_csv.py      (or: make csv)

Writes
  data_extraction/master_extraction.csv   the 'Master extraction' sheet as a table (header + one row per record);
                                          the synthesis falls back to it when the .xlsx is absent
  data_extraction/sheets_csv/<sheet>.csv  every other sheet mirrored cell for cell, so edits show in git diffs
  screening/full_text/*.csv               the two Rayyan decision sheets, kept with the screening stage
The .xlsx stays the master copy; never edit the CSVs by hand.
"""
from pathlib import Path
import re

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]          # repository root (this file is data_extraction/...)
EXT = ROOT / "data_extraction"
XLSX = EXT / "Master_data_extraction_NDD_unstructured_EHR.xlsx"
SCR = ROOT / "screening" / "full_text"
RAYYAN = {"Rayyan full-text exclusions": "fulltext_exclusions_rayyan.csv",
          "Rayyan extraction stage": "extraction_stage_decisions_rayyan.csv"}
READ_CSV = dict(dtype=str, keep_default_na=False, na_values=[""], encoding="utf-8-sig")

# 1. master table, checked to read back identical
master = pd.read_excel(XLSX, sheet_name="Master extraction", dtype=str)
assert master["Study ID"].is_unique, "duplicate Study ID in the workbook"
master.to_csv(EXT / "master_extraction.csv", index=False, encoding="utf-8-sig")
pd.testing.assert_frame_equal(master, pd.read_csv(EXT / "master_extraction.csv", **READ_CSV), check_dtype=False)
print(f"master_extraction.csv: {master.shape[0]} records x {master.shape[1]} fields (reads back identical)")

# 2. every sheet except the Rayyan decisions, cell for cell
out = EXT / "sheets_csv"
out.mkdir(exist_ok=True)
for name, df in pd.read_excel(XLSX, sheet_name=None, header=None).items():
    if name in RAYYAN:
        continue
    fn = re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_") + ".csv"
    df.to_csv(out / fn, index=False, header=False, encoding="utf-8-sig")
    print(f"sheets_csv/{fn:36s} {df.shape[0]:>4} rows x {df.shape[1]:>3} cols")

# 3. screening decisions recorded in the workbook
SCR.mkdir(parents=True, exist_ok=True)
for sheet, fn in RAYYAN.items():
    pd.read_excel(XLSX, sheet_name=sheet, header=5).dropna(how="all").to_csv(SCR / fn, index=False, encoding="utf-8-sig")
    print(f"screening/full_text/{fn}")
