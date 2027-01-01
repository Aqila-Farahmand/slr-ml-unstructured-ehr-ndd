"""
Re-run the automated checks of the synthesis against the full-text PDFs.

Needs the included-study PDFs in full_texts/pdfs/ (not committed, copyright) and
poppler's `pdftotext` / `pdfinfo` on PATH (Linux: apt install poppler-utils; macOS: brew install poppler;
Windows: conda install -c conda-forge poppler).

Run:  python synthesis/verify_against_pdfs.py

Writes to synthesis/verification/auto/:
  pdf_title_match.csv   one-to-one PDF -> study match by paper title (Hungarian assignment)
  value_locations.csv   page and context of every extracted value (extracted_values.py)
  term_search.csv       counts of NDD / harmonisation / privacy terms per study (reference lists excluded)

The automated output is a finding aid. Final judgements (right model, metric and test set; values read
from charts or page images) are recorded by hand in synthesis/verification/numeric_values.csv.
"""
from pathlib import Path
import re
import subprocess
import sys

import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment

ROOT = Path(__file__).resolve().parents[1]          # repository root (this file is synthesis/verify_against_pdfs.py)
PDFS = ROOT / "full_texts" / "pdfs"
MASTER = ROOT / "data_extraction" / "Master_data_extraction_NDD_unstructured_EHR.xlsx"
AUTO = ROOT / "synthesis" / "verification" / "auto"
sys.path.insert(0, str(Path(__file__).resolve().parent))
from extracted_values import EXTRACTED_VALUES  # noqa: E402

STOP = set("a an the of and in for to with from using on by via at as or its".split())
TERMS = {
    "Dementia (any)": r"[Dd]ementia", "AD": r"Alzheimer", "MCI": r"[Mm]ild cognitive impairment|\bMCI\b",
    "VaD / VCI": r"[Vv]ascular [Dd]ementia|[Vv]ascular cognitive|\bVCI\b|\bVaD\b", "DLB": r"Lewy",
    "FTD": r"[Ff]ronto-?\s?temporal|\bFTD\b|\bFTLD\b", "PPA": r"[Pp]rimary progressive aphasia|\bPPA\b",
    "PD": r"Parkinson", "PDD": r"Parkinson'?s? disease dementia|\bPDD\b", "PSP": r"[Pp]rogressive supranuclear|\bPSP\b",
    "MSA": r"[Mm]ultiple system atrophy", "CBD": r"[Cc]orticobasal", "ALS / MND": r"[Aa]myotrophic|[Mm]otor neuron",
    "Huntington": r"Huntington", "SCA": r"[Ss]pinocerebellar", "Prion / CJD": r"[Pp]rion|Creutzfeldt|\bCJD\b",
    "OMOP": r"\bOMOP\b", "FHIR": r"\bFHIR\b", "i2b2 / ENACT": r"\bi2b2\b|\bENACT\b", "UMLS": r"\bUMLS\b",
    "SNOMED": r"SNOMED", "federated": r"[Ff]ederated", "GDPR": r"\bGDPR\b|General Data Protection",
    "APPI": r"\bAPPI\b", "HIPAA": r"\bHIPAA\b", "calibration": r"[Cc]alibrat", "SHAP": r"\bSHAP\b",
    "EEG": r"\bEEG\b",
}


def norm(s):
    s = s.lower().replace("’", "'").replace("ﬁ", "fi").replace("ﬂ", "fl")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", s)).strip()


def pdf_pages(f):
    out = subprocess.run(["pdftotext", "-layout", str(f), "-"], capture_output=True, text=True).stdout
    return [re.sub(r"\s+", " ", p) for p in out.split("\f")]


def pdf_meta_title(f):
    m = re.search(r"Title:\s*(.*)", subprocess.run(["pdfinfo", str(f)], capture_output=True, text=True).stdout)
    return norm(m.group(1)) if m else ""


def body(text):
    """Drop the reference list so cited works are not counted as the study's own content."""
    m = list(re.finditer(r"\b(References|REFERENCES|Bibliography)\b", text))
    return text[:m[-1].start()] if m and m[-1].start() > len(text) * 0.5 else text


def title_score(title, head, meta):
    words = norm(title).split()
    tw = [w for w in words if w not in STOP]
    cov = sum(w in set(head.split()) for w in tw) / max(len(tw), 1)
    run = 0
    for i in range(len(words)):
        for j in range(len(words), i + run, -1):
            if " ".join(words[i:j]) in head:
                run = max(run, j - i)
                break
    meta_hit = 1.0 if meta and (meta in norm(title) or norm(title) in meta) else 0.0
    return 0.5 * cov + 0.5 * run / len(words) + 0.3 * meta_hit


def match_titles(inc, pdfs):
    heads = {f: norm(" ".join(pdf_pages(f)[:2])[:5000]) for f in pdfs}
    metas = {f: pdf_meta_title(f) for f in pdfs}
    S = np.array([[title_score(t, heads[f], metas[f]) for f in pdfs] for t in inc["Paper title"]])
    r, c = linear_sum_assignment(-S)
    rows = []
    for i, j in zip(r, c):
        srt = np.sort(S[i])[::-1]
        rows.append({"Study ID": inc["Study ID"].iloc[i], "PDF file": pdfs[j].name, "Match score": round(S[i, j], 2),
                     "Margin over next-best": round(srt[0] - srt[1], 2)})
    return pd.DataFrame(rows).sort_values("Study ID")


def locate(pages, value, keywords):
    num = re.compile(r"(?<![\w.])(\d{1,3}(?:\.\d+)?|\.\d+)(?!\d)")
    dp = len(str(value).split(".")[1]) if "." in str(value) else 0
    hits = []
    for pi, pg in enumerate(pages):
        for m in num.finditer(pg):
            x = float(m.group(1))
            cands = [x] + ([x / 100] if value <= 1 < x else []) + ([x * 100] if value > 1 >= x else [])
            if any(round(c, dp) == round(value, dp) for c in cands):
                near = any(k in pg[max(0, m.start() - 260):m.end() + 120] for k in keywords)
                hits.append((near, pi + 1, pg[max(0, m.start() - 110):m.end() + 60]))
    hits.sort(key=lambda h: (not h[0], h[1]))
    if not hits:
        return "NOT FOUND", None, ""
    return ("near keyword" if hits[0][0] else "found"), hits[0][1], hits[0][2]


def main():
    pdfs = sorted(PDFS.glob("*.pdf"))
    if not pdfs:
        sys.exit(f"No PDFs in {PDFS}. Copy the included-study PDFs there first.")
    m = pd.read_excel(MASTER, sheet_name="Master extraction")
    inc = m[m["Verdict"] == "Include"].reset_index(drop=True)
    AUTO.mkdir(parents=True, exist_ok=True)

    match = match_titles(inc, pdfs)
    match.to_csv(AUTO / "pdf_title_match.csv", index=False, encoding="utf-8-sig")
    print(f"Title match: {len(match)} studies; lowest score {match['Match score'].min()}")

    pages = {r["Study ID"]: pdf_pages(PDFS / r["PDF file"]) for _, r in match.iterrows()}
    rows = []
    for fig, sid, what, value, kw in EXTRACTED_VALUES:
        status, page, ctx = locate(pages[sid], value, kw)
        rows.append({"Figure": fig, "Study ID": sid, "Quantity": what, "Value": value, "Status": status,
                     "PDF page": page, "Context": ctx})
    loc = pd.DataFrame(rows)
    loc.to_csv(AUTO / "value_locations.csv", index=False, encoding="utf-8-sig")
    print(loc["Status"].value_counts().to_string())

    texts = {sid: body(" ".join(p)) for sid, p in pages.items()}
    terms = pd.DataFrame({k: {s: len(re.findall(p, t)) for s, t in texts.items()} for k, p in TERMS.items()})
    terms.index.name = "Study ID"
    terms.sort_index().to_csv(AUTO / "term_search.csv", encoding="utf-8-sig")
    print(f"Wrote {AUTO}")


if __name__ == "__main__":
    main()
