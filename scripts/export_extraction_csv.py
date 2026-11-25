"""Mirror every sheet of the extraction workbook as UTF-8 CSV so changes are visible in git diffs.

Run after editing the workbook:  python scripts/export_extraction_csv.py
The .xlsx stays the master copy; CSVs are regenerated, never edited by hand.
"""
from pathlib import Path
import re
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
XLSX = ROOT / "06_data_extraction" / "Master_data_extraction_NDD_unstructured_EHR.xlsx"
OUT = ROOT / "06_data_extraction" / "sheets_csv"
OUT.mkdir(exist_ok=True)
for name, df in pd.read_excel(XLSX, sheet_name=None, header=None).items():
    fn = re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_") + ".csv"
    df.to_csv(OUT / fn, index=False, header=False, encoding="utf-8-sig")
    print(f"{fn:40s} {df.shape[0]:>4} rows x {df.shape[1]:>3} cols")
# screening decisions recorded in the workbook are also kept with the screening stage
SCR = ROOT / "04_screening" / "full_text"
pd.read_excel(XLSX, sheet_name="Rayyan full-text exclusions", header=5).dropna(how="all").to_csv(
    SCR / "fulltext_exclusions_rayyan.csv", index=False, encoding="utf-8-sig")
pd.read_excel(XLSX, sheet_name="Rayyan extraction stage", header=5).dropna(how="all").to_csv(
    SCR / "extraction_stage_decisions_rayyan.csv", index=False, encoding="utf-8-sig")
