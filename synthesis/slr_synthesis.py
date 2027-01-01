"""
Data synthesis for the systematic review
"Machine Learning on Unstructured EHR Text for Neurodegenerative Disease".

Input : data_extraction/Master_data_extraction_NDD_unstructured_EHR.xlsx  (sheet 'Master extraction')
Output: synthesis/synthesis_dataset.csv and synthesis/outputs/{figures/*.pdf, synthesis_tables/*.csv}

Run from anywhere:  python synthesis/slr_synthesis.py
Input can be the .xlsx or data_extraction/master_extraction.csv (set SLR_MASTER, or remove the .xlsx).

Synthesis approach: Synthesis Without Meta-analysis (SWiM). Tasks, units of analysis
(note / section / patient), metrics and prevalence differ too much for pooling, so the
script (1) codes every included study into comparable synthesis variables,
(2) tabulates and maps the evidence, (3) plots headline and within-study comparisons,
(4) vote-counts the direction of within-study effects (sign test).

coded variables below are derived from the extraction fields of each study
(method, validation, performance, flags). Each dictionary states its source field.
"""
from pathlib import Path
import re
import numpy as np
import pandas as pd
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Patch
from matplotlib.lines import Line2D
from scipy.stats import binomtest

import os
ROOT = Path(__file__).resolve().parents[1]          # repository root (this file is synthesis/slr_synthesis.py)
# Input: the extraction workbook, or its CSV export (data_extraction/master_extraction.csv, written by
# data_extraction/export_extraction_csv.py). Set SLR_MASTER to choose a file; if the workbook is absent the CSV is used.
_XLSX = ROOT / "data_extraction" / "Master_data_extraction_NDD_unstructured_EHR.xlsx"
_CSV = ROOT / "data_extraction" / "master_extraction.csv"
MASTER = Path(os.environ.get("SLR_MASTER", _XLSX if _XLSX.exists() else _CSV))


def load_master(path=MASTER):
    if Path(path).suffix.lower() == ".csv":
        return pd.read_csv(path, dtype=str, keep_default_na=False, na_values=[""], encoding="utf-8-sig")
    return pd.read_excel(path, sheet_name="Master extraction", dtype=str)
OUT = ROOT / "synthesis" / "outputs"
FIG = OUT / "figures"
FIG.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------------------------------------------
# Style
# --------------------------------------------------------------------------------------
mpl.rcParams.update({
    "font.family": ["Inter", "DejaVu Sans"],
    "font.size": 9.5,
    "axes.titlesize": 11.5,
    "axes.titleweight": "semibold",
    "axes.titlelocation": "left",
    "axes.labelsize": 9.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.edgecolor": "#444444",
    "axes.linewidth": 0.8,
    "xtick.color": "#333333",
    "ytick.color": "#333333",
    "grid.color": "#E6E6E6",
    "grid.linewidth": 0.7,
    "legend.frameon": False,
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
    "figure.facecolor": "white",
})
INK, MUTED = "#222222", "#6B6B6B"

# Okabe-Ito colour-blind-safe palette for method families
FAM_ORDER = ["Rule / lexicon NLP", "Classic ML", "Deep learning", "Encoder transformer", "Generative LLM"]
FAM_COL = {
    "Rule / lexicon NLP": "#E69F00",
    "Classic ML": "#56B4E9",
    "Deep learning": "#009E73",
    "Encoder transformer": "#0072B2",
    "Generative LLM": "#CC79A7",
    "Coded-data algorithm": "#7F7F7F",
    "Ensemble": "#D55E00",
}
TASK_ORDER = ["Information extraction", "Case detection / phenotyping",
              "Severity staging / score estimation", "Risk prediction / prognosis",
              "Representation learning / subtyping"]


def save(fig, name):
    fig.savefig(FIG / f"{name}.pdf")
    plt.close(fig)
    print("saved", name)


# --------------------------------------------------------------------------------------
# 1. Load included studies
# --------------------------------------------------------------------------------------
master = load_master()
print(f"Input: {MASTER.relative_to(ROOT) if MASTER.is_relative_to(ROOT) else MASTER}")
inc = master[master["Verdict"] == "Include"].copy().reset_index(drop=True)
secondary = master[master["Verdict"] == "Secondary report"]
assert len(inc) == 40, len(inc)

inc["Year"] = inc["Publication year"].astype(str).str.extract(r"(\d{4})")[0].astype(int)
inc["Label"] = inc["Study ID"] + " " + inc["Study"].str.replace(r"\s+\d{4}$", "", regex=True)

COUNTRY = {  # source: 'Country'
    "S014": "Taiwan (probable)", "S035": "Australia", "S078": "Australia", "S083": "Australia",
    "S051": "UK", "S072": "UK", "S084": "Italy", "S090": "Italy", "S068": "Spain",
    "S076": "Germany", "S087": "Canada",
}
inc["Country (coded)"] = inc["Study ID"].map(COUNTRY).fillna("USA")

# --------------------------------------------------------------------------------------
# 2. Reviewer-coded synthesis variables
# --------------------------------------------------------------------------------------
# Task type -- source: 'Clinical phenotype', 'Study design', 'Method and model architecture'
TASK = {
    **{s: "Information extraction" for s in
       ["S003", "S016", "S035", "S039", "S051", "S054", "S060", "S065", "S068", "S072",
        "S076", "S083", "S084", "S090", "S094", "S095"]},
    **{s: "Case detection / phenotyping" for s in
       ["S006", "S008", "S011", "S030", "S033", "S040", "S041", "S069", "S074", "S078", "S087"]},
    **{s: "Severity staging / score estimation" for s in ["S014", "S037", "S089"]},
    **{s: "Risk prediction / prognosis" for s in
       ["S012", "S027", "S036", "S042", "S049", "S052", "S070", "S081"]},
    **{s: "Representation learning / subtyping" for s in ["S038", "S050"]},
}

# Method families evaluated: M = main / proposed model, C = comparator, baseline or pipeline component
# source: 'Method and model architecture' + intervention status/detail columns
FAMILIES = {
    "S003": {"Rule / lexicon NLP": "M"},
    "S006": {"Classic ML": "C", "Encoder transformer": "M", "Generative LLM": "C"},
    "S008": {"Classic ML": "C", "Deep learning": "C", "Generative LLM": "M"},
    "S011": {"Classic ML": "C", "Deep learning": "C", "Generative LLM": "M"},
    "S012": {"Generative LLM": "M"},
    "S014": {"Generative LLM": "M"},
    "S016": {"Rule / lexicon NLP": "M"},
    "S027": {"Rule / lexicon NLP": "C", "Classic ML": "M", "Deep learning": "C"},
    "S030": {"Rule / lexicon NLP": "C", "Classic ML": "M"},
    "S033": {"Classic ML": "C", "Deep learning": "M"},
    "S035": {"Generative LLM": "M"},
    "S036": {"Classic ML": "C", "Deep learning": "C", "Encoder transformer": "M"},
    "S037": {"Classic ML": "C", "Encoder transformer": "C", "Generative LLM": "M"},
    "S038": {"Rule / lexicon NLP": "C", "Classic ML": "M", "Encoder transformer": "C"},
    "S039": {"Rule / lexicon NLP": "M"},
    "S040": {"Classic ML": "M", "Deep learning": "C"},
    "S041": {"Rule / lexicon NLP": "C", "Classic ML": "M", "Encoder transformer": "C"},
    "S042": {"Classic ML": "C", "Generative LLM": "M"},
    "S049": {"Rule / lexicon NLP": "C", "Classic ML": "C", "Deep learning": "M"},
    "S050": {"Rule / lexicon NLP": "C", "Classic ML": "C", "Deep learning": "M"},
    "S051": {"Deep learning": "C", "Encoder transformer": "M"},
    "S052": {"Encoder transformer": "M"},
    "S054": {"Rule / lexicon NLP": "M", "Classic ML": "C", "Generative LLM": "C"},
    "S060": {"Rule / lexicon NLP": "M"},
    "S065": {"Rule / lexicon NLP": "M"},
    "S068": {"Rule / lexicon NLP": "M", "Classic ML": "C"},
    "S069": {"Rule / lexicon NLP": "C", "Classic ML": "C", "Encoder transformer": "M", "Generative LLM": "C"},
    "S070": {"Rule / lexicon NLP": "C", "Classic ML": "M"},
    "S072": {"Rule / lexicon NLP": "M", "Classic ML": "C"},
    "S074": {"Classic ML": "C", "Deep learning": "M"},
    "S076": {"Rule / lexicon NLP": "M"},
    "S078": {"Rule / lexicon NLP": "C", "Encoder transformer": "M"},
    "S081": {"Rule / lexicon NLP": "C", "Classic ML": "M"},
    "S083": {"Encoder transformer": "C", "Generative LLM": "M"},
    "S084": {"Deep learning": "M"},
    "S087": {"Classic ML": "M", "Deep learning": "C"},
    "S089": {"Classic ML": "M", "Deep learning": "C"},
    "S090": {"Rule / lexicon NLP": "C", "Encoder transformer": "M", "Generative LLM": "C"},
    "S094": {"Rule / lexicon NLP": "C", "Classic ML": "C", "Encoder transformer": "M"},
    "S095": {"Rule / lexicon NLP": "M", "Classic ML": "C", "Deep learning": "C"},
}
assert set(FAMILIES) == set(inc["Study ID"])
RANK = {f: i for i, f in enumerate(FAM_ORDER)}


def primary_family(sid):
    mains = [f for f, r in FAMILIES[sid].items() if r == "M"]
    return max(mains, key=RANK.get)


# Harmonisation target -- source: 'Data harmonisation and interoperability', 'Coding systems / CDM'
HARM = {
    "Common data model (i2b2 / ENACT)": ["S054"],
    "Reference terminology (UMLS / SNOMED CT)": ["S003", "S038", "S041", "S065", "S068", "S070", "S076", "S078", "S094"],
    "Standard instruments or consensus forms": ["S016", "S037", "S039", "S090"],
    "Local schema or data-driven grouping": ["S027", "S030", "S040", "S042", "S049", "S050", "S051", "S060",
                                             "S069", "S072", "S074", "S081", "S083", "S084", "S087", "S089"],
    "None": ["S006", "S008", "S011", "S012", "S014", "S033", "S035", "S036", "S052", "S095"],
}
# Semantic-fidelity evaluation -- source: 'Semantic fidelity evaluation'
FIDELITY = {
    "Expert gold standard (P / R / F1)": ["S033", "S039", "S042", "S051", "S054", "S060", "S068", "S072",
                                          "S076", "S083", "S089", "S090", "S094", "S095"],
    "Criterion validity vs external measures": ["S016", "S069"],
    "Precision-only review": ["S003", "S065", "S070"],
    "Semantic-similarity metrics": ["S035", "S038"],
    "Indirect (silver standard, downstream, inspection)": ["S027", "S052", "S081", "S084", "S087"],
    "Not reported / not applicable": ["S006", "S008", "S011", "S012", "S014", "S030", "S036", "S037",
                                      "S040", "S041", "S049", "S050", "S074", "S078"],
}
# Fusion design -- source: 'Multimodal learning — status/detail'
FUSION = {
    "Text only": ["S003", "S006", "S008", "S011", "S012", "S014", "S016", "S033", "S035", "S036", "S037",
                  "S039", "S042", "S051", "S052", "S054", "S060", "S069", "S072", "S076", "S078", "S083",
                  "S084", "S087", "S090", "S094", "S095"],
    "Early fusion: text + structured EHR": ["S027", "S030", "S040", "S049", "S050", "S070", "S074", "S081", "S089"],
    "Linkage / covariate adjustment": ["S065", "S068"],
    "Joint embedding (knowledge graph)": ["S038"],
    "Late fusion: text + EHR + speech": ["S041"],
}
# Explainability approach -- source: 'XAI mechanisms — data value'
XAI = {
    "Intrinsic (transparent rules)": ["S003", "S016", "S039", "S054", "S060", "S065", "S072", "S076", "S094", "S095"],
    "Global importance / coefficients": ["S012", "S027", "S030", "S038", "S040", "S041", "S049", "S050",
                                         "S069", "S070", "S081", "S087", "S089"],
    "Local post hoc (SHAP / attention)": ["S006", "S008", "S033", "S036"],
    "LLM rationale or retrieved evidence": ["S014", "S037", "S042", "S083"],
    "Span inspection / error analysis only": ["S051", "S084", "S090"],
    "None": ["S011", "S035", "S052", "S068", "S074", "S078"],
}
# Data source / institution -- source: 'Setting'
SOURCE = {
    "Mass General Brigham": ["S006", "S008", "S012", "S016", "S033", "S037", "S040", "S069"],
    "US Veterans Health Admin.": ["S038", "S042", "S074"],
    "VNS Health home care": ["S041", "S065", "S070"],
    "Regenstrief INPC (Indiana)": ["S052", "S081"],
    "NSW residential aged care": ["S035", "S083"],
    "SLaM CRIS (London)": ["S051", "S072"],
    "Mayo Clinic": ["S003", "S049"],
}
# RQ4 indicators -- sources: validation, performance, calibration, bias and flags columns
EXTERNAL = {"Yes": ["S012", "S040", "S054", "S081"], "Partial": ["S036", "S038", "S090"]}
CI95 = {"Yes": ["S008", "S011", "S012", "S016", "S030", "S033", "S040", "S042", "S051", "S069"],
        "Partial": ["S035", "S036", "S037", "S052", "S083"]}
CALIB = {"Yes": ["S012", "S087"], "Partial": []}
FAIR = {"Yes": ["S012"], "Partial": ["S016", "S037", "S039", "S040"]}
# Design features flagged by extractors as likely to inflate performance
OPTIMISM = ["S006", "S008", "S033", "S037", "S039", "S040", "S041", "S042", "S052", "S054",
            "S060", "S069", "S070", "S078", "S087", "S090"]


def invert(d):
    return {s: k for k, v in d.items() for s in v}


inc["Task type"] = inc["Study ID"].map(TASK)
inc["Primary method family"] = inc["Study ID"].map(primary_family)
inc["Families evaluated"] = inc["Study ID"].map(lambda s: "; ".join(f"{f} ({r})" for f, r in FAMILIES[s].items()))
inc["Harmonisation target"] = inc["Study ID"].map(invert(HARM))
inc["Semantic fidelity (coded)"] = inc["Study ID"].map(invert(FIDELITY))
inc["Fusion design"] = inc["Study ID"].map(invert(FUSION))
inc["XAI approach"] = inc["Study ID"].map(invert(XAI))
inc["Data source cluster"] = inc["Study ID"].map(invert(SOURCE)).fillna("Single-study source")
for name, d in [("External validation", EXTERNAL), ("95% CI reported", CI95), ("Calibration", CALIB),
                ("Demographic fairness analysis", FAIR)]:
    inc[name] = inc["Study ID"].map(invert(d)).fillna("No")
inc["Optimism flag"] = np.where(inc["Study ID"].isin(OPTIMISM), "Yes", "No")
for col, mapping in [("Task type", TASK), ("Harmonisation target", HARM), ("XAI approach", XAI)]:
    assert inc[col].notna().all(), col

# --------------------------------------------------------------------------------------
# 3. Headline performance (best model, primary task) -- source: 'Reported model performance'
#    kind: 'ci' = 95% CI; 'range' = range across concepts, sites or horizons; None = point only
#    value None = only a range was reported (midpoint drawn hollow)
# --------------------------------------------------------------------------------------
AUROC = [  # (study, value, lo, hi, kind, note)
    ("S006", 0.999, None, None, None, "section level"),
    ("S011", 0.953, 0.915, 0.984, "ci", ""),
    ("S012", 0.79, 0.78, 0.80, "ci", "zero-shot, 2 sites"),
    ("S014", 0.58, 0.55, 0.58, "range", "best model per CDR pair"),  # Table II p. 7: 0.56, 0.58, 0.55, 0.57
    ("S027", 0.94, 0.58, 0.94, "range", "0-8 y horizon"),
    ("S030", 0.670, 0.638, 0.702, "ci", ""),
    ("S033", 0.997, 0.994, 0.999, "ci", "section level"),
    ("S036", 0.849, 0.644, 0.883, "range", "2 sites, 4 windows"),
    ("S040", 0.97, 0.95, 0.98, "range", "cross-site"),
    ("S041", 0.902, None, None, None, "+speech; n = 47"),
    ("S049", 0.75, None, None, None, ""),
    ("S052", 0.784, None, None, None, "balanced test"),
    ("S069", 0.83, 0.77, 0.89, "ci", "6-way dx"),
    ("S070", 0.75, None, None, None, "1-y window"),  # shortest horizon; Table 4 p. 6 (4-y window 0.76)
    ("S074", 0.832, None, None, None, ""),
]
F1 = [
    ("S006", 0.929, None, None, None, ""),
    ("S008", 0.921, 0.868, 0.964, "ci", ""),
    ("S011", 0.857, None, None, None, ""),
    ("S014", 0.56, 0.53, 0.56, "range", ""),
    ("S035", 0.90, None, None, None, ""),
    ("S036", 0.44, 0.269, 0.68, "range", "2 sites, 4 windows"),
    ("S039", 0.906, None, None, None, "micro"),
    ("S040", 0.90, None, None, None, ""),
    ("S041", 0.889, None, None, None, ""),
    ("S042", 0.65, 0.26, 0.65, "range", "-1 d to -10 y"),
    ("S049", 0.46, None, None, None, ""),
    ("S051", 0.89, None, None, None, ""),
    ("S052", 0.702, None, None, None, ""),
    ("S054", 0.966, 0.91, 1.00, "range", "mean of 7 concepts"),
    ("S060", None, 0.65, 1.00, "range", "10 phenotypes"),
    ("S068", 0.89, None, None, None, ""),
    ("S069", None, 0.89, 0.98, "range", "symptom stages I-II"),
    ("S070", 0.63, None, None, None, ""),
    ("S072", None, 0.873, 0.942, "range", "derived from P/R"),
    ("S076", 0.969, 0.449, 0.99, "range", ""),
    ("S078", 0.814, None, None, None, ""),
    ("S083", 0.946, None, None, None, ""),
    ("S084", None, 0.24, 0.31, "range", "handwritten Italian"),
    ("S087", 0.772, None, None, None, ""),
    ("S089", 0.534, None, None, None, "4-class MMSE band"),
    ("S090", 0.847, None, None, None, ""),
    ("S094", 0.925, 0.92, 0.93, "range", ""),
    ("S095", None, 0.46, 1.00, "range", "7 SDoH domains"),
]

# --------------------------------------------------------------------------------------
# 4. Figures
# --------------------------------------------------------------------------------------
fam_of = dict(zip(inc["Study ID"], inc["Primary method family"]))
task_of = dict(zip(inc["Study ID"], inc["Task type"]))
lab_of = dict(zip(inc["Study ID"], inc["Label"]))

# ---- Figure 1: PRISMA-style flow (full-text stage onward) ---------------------------
def fig_prisma():
    fig, ax = plt.subplots(figsize=(9.0, 7.4))
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")

    def box(x, y, w, h, text, fc="#F4F6F8", ec="#9AA5B1", bold=False, size=9):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=1.2",
                                    fc=fc, ec=ec, lw=1))
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=size,
                fontweight="semibold" if bold else "normal", color=INK, linespacing=1.35)

    def arrow(x1, y1, x2, y2):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>", color="#6B7785", lw=1.1))

    box(2, 84, 52, 12, "Full-text records assessed for eligibility\n(Rayyan full-text stage)\nn = 241", bold=True)
    box(61, 79, 38, 20, "Excluded at full text: n = 102\nPublic / research dataset 27 · Study design 18\n"
        "Population 14 · Insufficient reporting 11\nNon-routine data 9 · Imaging / signals only 8\n"
        "No ML/NLP 8 · Structured only 4\nNot retrieved 3", size=7.3, fc="#FBF3F3", ec="#D9A3A3")
    arrow(28, 84, 28, 74)
    arrow(54, 90, 61, 90)
    box(2, 60, 52, 13, "Records moved to full data extraction\n(136 + S054 restored on re-review)\nn = 137", bold=True)
    box(61, 55, 38, 21, "Excluded at extraction: n = 96\nStructured EHR only (D3) 41\n"
        "Public / research dataset (D4) 30\nNon-routine or synthetic (D5) 8\nInsufficient reporting 6 · Population 6\n"
        "Study design 3 · No ML/NLP 2", size=7.3, fc="#FBF3F3", ec="#D9A3A3")
    arrow(54, 66, 61, 66)
    arrow(28, 60, 28, 50)
    box(2, 37, 52, 12, "Re-review of full-text exclusions (17 Nov 2026)\n+2 studies restored (S094, S095)", size=8.5)
    arrow(28, 37, 28, 29)
    box(2, 1, 52, 27, "Studies included in the synthesis\nn = 40\n(27 text-only D1 · 13 hybrid D2)\n"
        "+3 linked secondary reports\n(S053 ENACT → S054; S055 RCT → S081;\nZhang MEDINFO 2025 → S083)",
        fc="#EAF4EC", ec="#8DBF97", bold=True, size=8.6)
    box(61, 6, 38, 17, "Identification and title / abstract\nscreening counts are recorded in\nCovidence / Rayyan exports, not in\nthe master workbook: add them\nbefore submission", size=7.6,
        fc="#FFFFFF", ec="#C9CED6")
    ax.set_title("Figure 1. Study selection from full-text assessment to inclusion", loc="left", pad=4)
    save(fig, "fig01_prisma_flow")


# ---- Figure 2: publications by year and primary method family -----------------------
def fig_years():
    tab = pd.crosstab(inc["Year"], inc["Primary method family"]).reindex(columns=FAM_ORDER, fill_value=0)
    tab = tab.reindex(range(2019, 2027), fill_value=0)
    fig, ax = plt.subplots(figsize=(8.2, 4.2))
    bottom = np.zeros(len(tab))
    for f in FAM_ORDER:
        ax.bar(tab.index, tab[f], bottom=bottom, color=FAM_COL[f], width=0.72, label=f, edgecolor="white", lw=0.6)
        bottom += tab[f].values
    for x, t in zip(tab.index, bottom):
        ax.text(x, t + 0.25, f"{int(t)}", ha="center", va="bottom", fontsize=9, color=INK)
    ax.set_xticks(tab.index)
    ax.set_xticklabels([str(y) if y != 2026 else "2026*" for y in tab.index])
    ax.set_ylabel("Included studies")
    ax.set_ylim(0, bottom.max() + 2.5)
    ax.yaxis.grid(True); ax.set_axisbelow(True)
    ax.legend(ncol=3, loc="upper left", fontsize=8.3, title="Primary (proposed) method family", title_fontsize=8.3)
    recent = int(tab.loc[2024:].values.sum())
    gen_recent = int(tab.loc[2024:, "Generative LLM"].sum())
    ax.set_title(f"Figure 2. {recent} of 40 studies date from 2024 on; generative LLMs lead {gen_recent} of them")
    ax.text(1.0, -0.13, "*2026 to date (review run in November 2026)", transform=ax.transAxes, ha="right",
            fontsize=7.5, color=MUTED)
    save(fig, "fig02_years_by_family")


# ---- Figure 3: study landscape panel -----------------------------------------------
def fig_landscape():
    fig, axes = plt.subplots(2, 2, figsize=(10, 7.2))
    # (a) NDD targets
    ndd_named = {"AD": 0, "ADRD (aggregate)": 0, "MCI / early decline": 0, "PD": 0, "DLB": 0, "FTD": 0,
                 "VaD": 0, "ALS / MND": 0, "PSP, MSA, CBD": 0, "Huntington's": 0, "SCA": 0, "Prion / CJD": 0}
    pooled = {k: 0 for k in ndd_named}
    key = {"AD": "AD", "ADRD": "ADRD (aggregate)", "MCI": "MCI / early decline", "PD": "PD", "DLB": "DLB",
           "FTD": "FTD", "VaD": "VaD", "ALS": "ALS / MND"}
    for v in inc["NDD types (coded)"]:
        for t in re.findall(r"\[([A-Za-z]+)(-pooled)?\]", v):
            k = key[t[0]]
            if t[1]:
                pooled[k] += 1
            else:
                ndd_named[k] += 1
    ax = axes[0, 0]
    names = list(ndd_named)[::-1]
    a = [ndd_named[n] for n in names]; b = [pooled[n] for n in names]
    ax.barh(names, a, color="#0072B2", label="Named target")
    ax.barh(names, b, left=a, color="#A6CEE3", label="Only pooled in ADRD")
    for i, (x, y) in enumerate(zip(a, b)):
        ax.text(x + y + 0.3, i, f"{x}" + (f" (+{y})" if y else ""), va="center", fontsize=8.3,
                color=INK if x + y else "#B03A2E")
    ax.set_title("(a) Neurodegenerative disease targeted")
    ax.legend(loc="lower right", fontsize=8)
    ax.set_xlim(0, 23); ax.set_xlabel("Studies")
    # (b) country
    ax = axes[0, 1]
    c = inc["Country (coded)"].value_counts().sort_values()
    ax.barh(c.index, c.values, color="#56B4E9")
    for i, v in enumerate(c.values):
        ax.text(v + 0.3, i, str(v), va="center", fontsize=8.3)
    ax.set_title("(b) Country of data"); ax.set_xlim(0, 33); ax.set_xlabel("Studies")
    # (c) care setting
    ax = axes[1, 0]
    c = inc["Care setting type"].value_counts().sort_values()
    ax.barh(c.index, c.values, color="#009E73")
    for i, v in enumerate(c.values):
        ax.text(v + 0.3, i, str(v), va="center", fontsize=8.3)
    ax.set_title("(c) Care setting"); ax.set_xlim(0, 21); ax.set_xlabel("Studies")
    # (d) task type
    ax = axes[1, 1]
    c = inc["Task type"].value_counts().reindex(TASK_ORDER)[::-1]
    ax.barh(c.index, c.values, color="#CC79A7")
    for i, v in enumerate(c.values):
        ax.text(v + 0.3, i, str(v), va="center", fontsize=8.3)
    ax.set_title("(d) Analytic task"); ax.set_xlim(0, 19); ax.set_xlabel("Studies")
    for ax in axes.flat:
        ax.tick_params(axis="y", length=0)
    fig.suptitle("Figure 3. Evidence is US-, dementia- and hospital-centred; PSP, MSA, CBD, Huntington's, "
                 "SCA and prion disease have no study", x=0.01, ha="left", fontsize=11.5, fontweight="semibold")
    fig.tight_layout(rect=(0, 0, 1, 0.96))
    save(fig, "fig03_study_landscape")


# ---- Figure 4: evidence map (study x method family) ---------------------------------
def fig_evidence_map():
    d = inc.copy()
    d["task_i"] = d["Task type"].map({t: i for i, t in enumerate(TASK_ORDER)})
    d = d.sort_values(["task_i", "Year", "Study ID"]).reset_index(drop=True)
    cols = FAM_ORDER
    fig, ax = plt.subplots(figsize=(8.4, 12.4))
    for i, r in d.iterrows():
        y = len(d) - 1 - i
        for j, f in enumerate(cols):
            role = FAMILIES[r["Study ID"]].get(f)
            if role == "M":
                ax.scatter(j, y, s=120, color=FAM_COL[f], edgecolor=FAM_COL[f], zorder=3)
            elif role == "C":
                ax.scatter(j, y, s=95, facecolor="white", edgecolor=FAM_COL[f], lw=1.6, zorder=3)
        ax.text(len(cols) - 0.35, y, f"{r['Year']}", va="center", fontsize=7.8, color=MUTED)
    ax.set_yticks(range(len(d)))
    ax.set_yticklabels(d["Label"][::-1], fontsize=7.9)
    ax.set_xticks(range(len(cols)))
    nm = {f: sum(FAMILIES[x].get(f) == "M" for x in FAMILIES) for f in cols}
    na = {f: sum(f in FAMILIES[x] for x in FAMILIES) for f in cols}
    ax.set_xticklabels([c.replace(" ", "\n", 1) + f"\nmain {nm[c]} · any {na[c]}" for c in cols], fontsize=8.1)
    ax.xaxis.tick_top()
    ax.set_xlim(-0.6, len(cols) + 0.1); ax.set_ylim(-0.8, len(d) - 0.2)
    ax.spines[["left", "bottom"]].set_visible(False)
    ax.tick_params(length=0)
    # task bands
    yb = len(d)
    for t in TASK_ORDER:
        n = (d["Task type"] == t).sum()
        ax.axhspan(yb - n - 0.5, yb - 0.5, color="#F5F7FA" if TASK_ORDER.index(t) % 2 == 0 else "white", zorder=0)
        ax.text(-3.55, yb - n / 2 - 0.5, t.replace("Representation learning", "Representation").replace(" / ", " /\n"), rotation=90, va="center", ha="center",
                fontsize=7.8, color=MUTED, transform=ax.transData, clip_on=False)
        yb -= n
    ax.legend(handles=[Line2D([], [], marker="o", ls="", color="#555", ms=8, label="Main / proposed model"),
                       Line2D([], [], marker="o", ls="", mfc="white", mec="#555", mew=1.5, ms=7,
                              label="Comparator, baseline or pipeline component")],
              loc="upper center", bbox_to_anchor=(0.45, -0.005), ncol=2, fontsize=8)
    ax.set_title("Figure 4. Evidence map: method families evaluated in each study, grouped by task\n", pad=34)
    save(fig, "fig04_evidence_map")


# ---- Figure 5: within-study head-to-head comparisons --------------------------------
H2H = [  # study, metric, [(family, label, value, lo, hi)]
    ("S054", "weighted F1, 7 sleep concepts", [
        ("Rule / lexicon NLP", "nlp4sleep rules", 0.966, 0.91, 1.00),
        ("Generative LLM", "LLaMA 2 LoRA", 0.894, 0.78, 1.00),
        ("Classic ML", "decision tree", 0.789, 0.58, 0.98),
        ("Generative LLM", "LLaMA 2 CoT prompt", 0.647, 0.39, 0.83)]),
    ("S095", "F1, 7 SDoH domains", [
        ("Rule / lexicon NLP", "n-gram rules", None, 0.46, 1.00),
        ("Deep learning", "feed-forward NN", None, 0.0, 0.16),
        ("Classic ML", "lasso LR", None, 0.0, 0.05)]),
    ("S094", "weighted F1, physical activity", [
        ("Encoder transformer", "UMLS BERT", 0.92, None, None),
        ("Classic ML", "LR / SVM", 0.89, None, None),
        ("Rule / lexicon NLP", "keyword + negation", 0.62, None, None)]),
    ("S094d", "weighted F1, excessive diet", [
        ("Encoder transformer", "Bio-clinical BERT", 0.93, None, None),
        ("Rule / lexicon NLP", "keyword + negation", 0.87, None, None),
        ("Classic ML", "random forest", 0.86, None, None)]),
    ("S090", "F1, Italian eCRF QA", [
        ("Encoder transformer", "BioBIT fine-tuned", 0.847, None, None),
        ("Generative LLM", "ChatGPT-3.5 zero-shot", 0.525, None, None)]),
    ("S078", "F1, dementia vs normal", [
        ("Encoder transformer", "ClinicalBioBERT", 0.814, None, None),
        ("Rule / lexicon NLP", "245-concept keywords", 0.475, None, None)]),
    ("S006", "F1, cognitive decline", [
        ("Encoder transformer", "GatorTron fine-tuned", 0.929, None, None),
        ("Generative LLM", "GPT-4 prompted", 0.803, None, None)]),
    ("S008", "F1, cognitive decline", [
        ("Ensemble", "GPT-4 + DNN + XGBoost vote", 0.921, 0.868, 0.964),
        ("Generative LLM", "GPT-4 alone", 0.803, None, None)]),
    ("S011", "AUROC, ADRD phenotype", [
        ("Generative LLM", "Me-LLaMA 13B zero-shot", 0.953, 0.915, 0.984),
        ("Deep learning", "CNN", 0.924, None, None),
        ("Coded-data algorithm", "ICD-10 CCW codes", 0.848, None, None)]),
    ("S069", "AUROC, 6-way NDD diagnosis", [
        ("Encoder transformer", "BioBERT symptom counts", 0.83, 0.77, 0.89),
        ("Rule / lexicon NLP", "regex symptom counts", 0.59, None, None)]),
    ("S037", "weighted kappa, CU / MCI / dementia", [
        ("Generative LLM", "GPT-4o pipeline", 0.95, None, None),
        ("Ensemble", "GPT-4o summary + BERT + XGBoost", 0.90, None, None),
        ("Encoder transformer", "DementiaBERT + XGBoost", 0.85, None, None),
        ("Encoder transformer", "USE + XGBoost", 0.82, None, None)]),
    ("S074", "AUROC, ADRD phenotype", [
        ("Deep learning", "HVAT transformer, fine-tuned", 0.832, None, None),
        ("Classic ML", "linear SVM", 0.745, None, None)]),
    ("S049", "AUROC, incident MCI", [
        ("Deep learning", "LSTM", 0.75, None, None),
        ("Classic ML", "random forest", 0.73, None, None)]),
    ("S042", "accuracy, AD 10 y before dx", [
        ("Generative LLM", "CARE-AD multi-agent", 0.53, None, None),
        ("Generative LLM", "single-LLM prompting", None, 0.26, 0.45),
        ("Classic ML", "RF on structured data", 0.40, None, None)]),
]


def fig_h2h():
    groups = [("Information extraction", ["S054", "S095", "S094", "S094d", "S090"]),
              ("Case detection / phenotyping", ["S078", "S006", "S008", "S011", "S069", "S074"]),
              ("Severity staging", ["S037"]),
              ("Risk prediction", ["S049", "S042"])]
    rows = {r[0]: r for r in H2H}
    n_lines = sum(len(rows[s][2]) + 1 for _, ss in groups for s in ss) + len(groups)
    fig, ax = plt.subplots(figsize=(9.4, 0.22 * n_lines + 1.6))
    y = 0
    yt, yl, ycol = [], [], []
    for g, ss in groups:
        ax.text(-0.53, y - 0.1, g.upper(), fontsize=7.8, color="#444", fontweight="semibold",
                transform=ax.get_yaxis_transform(), ha="left", va="center")
        y -= 1.1
        for sid in ss:
            _, metric, ms = rows[sid]
            ax.text(-0.53, y, f"{lab_of[sid[:4]]}  ·  {metric}", fontsize=7.6, color=INK, fontweight="semibold",
                    transform=ax.get_yaxis_transform(), ha="left", va="center")
            y -= 0.85
            for fam, lab, v, lo, hi in ms:
                col = FAM_COL[fam]
                if lo is not None:
                    ax.plot([lo, hi], [y, y], color=col, lw=5, alpha=0.30, solid_capstyle="round", zorder=2)
                if v is not None:
                    ax.scatter(v, y, s=52, color=col, edgecolor="white", lw=0.8, zorder=3)
                    vt = ("%.3f" % v).rstrip("0").rstrip(".")  # reported precision, no rounding
                else:
                    ax.scatter((lo + hi) / 2, y, s=44, facecolor="white", edgecolor=col, lw=1.5, zorder=3)
                    vt = f"{lo:.2f}-{hi:.2f}"
                ax.text(1.035, y, vt, fontsize=7.2, color=MUTED, va="center", ha="left")
                yt.append(y); yl.append(lab); ycol.append(col)
                y -= 0.78
            y -= 0.35
        ax.axhline(y + 0.4, color="#D9D9D9", lw=0.8)
        y -= 0.5
    ax.set_yticks(yt); ax.set_yticklabels(yl, fontsize=7.6)
    for t, c in zip(ax.get_yticklabels(), ycol):
        rgb = np.array(mpl.colors.to_rgb(c)) * 0.72  # darker shade of the family colour for legible text
        t.set_color(rgb)
    ax.tick_params(axis="y", length=0)
    ax.set_ylim(y + 0.3, 0.6)
    ax.set_xlim(-0.02, 1.02); ax.set_xlabel("Score on the study's own test set (0-1); metric named per study")
    ax.xaxis.grid(True); ax.set_axisbelow(True)
    ax.spines["left"].set_visible(False)
    fams = ["Rule / lexicon NLP", "Classic ML", "Deep learning", "Encoder transformer", "Generative LLM",
            "Ensemble", "Coded-data algorithm"]
    h = [Line2D([], [], marker="o", ls="", color=FAM_COL[f], ms=7, label=f) for f in fams]
    h += [Line2D([], [], color="#999", lw=5, alpha=0.4, label="range across concepts / CI"),
          Line2D([], [], marker="o", ls="", mfc="white", mec="#777", ms=6, label="only a range reported")]
    ax.legend(handles=h, loc="upper center", bbox_to_anchor=(0.3, -0.045), ncol=3, fontsize=7.8)
    ax.set_title("Figure 5. Same-test-set comparisons: rules win narrow extraction, transformers win "
                 "contextual tasks", x=-0.53, ha="left")
    save(fig, "fig05_head_to_head")


# ---- Figure 6: adapting generative / transformer models ------------------------------
ADAPT = [  # study, base label, base value, adapted label, adapted value, metric
    ("S090", "ChatGPT-3.5 zero-shot", 0.525, "BioBIT fine-tuned (encoder)", 0.847, "F1"),
    ("S054", "LLaMA 2 chain-of-thought", 0.647, "LLaMA 2 LoRA fine-tuned", 0.894, "mean weighted F1"),
    ("S035", "Llama 3.1-8B zero-shot", 0.655, "few-shot + LoRA PEFT", 0.90, "F1"),
    ("S083", "Llama 3.1-8B, no retrieval", 0.702, "dense + rerank RAG", 0.946, "answer F1"),
    ("S006", "GPT-4 prompted", 0.803, "GatorTron fine-tuned (encoder)", 0.929, "F1"),
    ("S008", "GPT-4 alone", 0.803, "GPT-4 + DNN + XGBoost vote", 0.921, "F1"),
]


def fig_adapt():
    fig, ax = plt.subplots(figsize=(8.8, 4.6))
    rows = sorted(ADAPT, key=lambda r: r[4] - r[2], reverse=True)
    tr = ax.get_yaxis_transform()
    for i, (sid, bl, bv, al, av, met) in enumerate(rows):
        y = len(rows) - 1 - i
        ax.plot([bv, av], [y, y], color="#C9C9C9", lw=2.2, zorder=1)
        ax.scatter(bv, y, s=60, facecolor="white", edgecolor="#CC79A7", lw=1.6, zorder=3)
        ax.scatter(av, y, s=70, color="#6A3D9A", zorder=3)
        ax.text(bv, y + 0.3, bl, ha="center", va="center", fontsize=7.3, color=MUTED)
        ax.text(av, y + 0.3, al, ha="center", va="center", fontsize=7.3, color=INK)
        ax.text(1.03, y, f"+{av - bv:.2f}", transform=tr, ha="left", va="center", fontsize=9.5,
                fontweight="semibold", color="#6A3D9A")
    ax.text(1.03, len(rows) - 0.35, "gain", transform=tr, ha="left", fontsize=7.8, color=MUTED)
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([f"{lab_of[r[0]]}\n({r[5]})" for r in rows][::-1], fontsize=7.8)
    ax.tick_params(axis="y", length=0)
    ax.set_xlim(0.42, 1.0); ax.set_ylim(-0.6, len(rows) - 0.25)
    ax.xaxis.grid(True); ax.set_axisbelow(True)
    ax.set_xlabel("Score on the study's own test set")
    ax.legend(handles=[Line2D([], [], marker="o", ls="", mfc="white", mec="#CC79A7", mew=1.6, ms=7,
                              label="Off-the-shelf prompted LLM"),
                       Line2D([], [], marker="o", ls="", color="#6A3D9A", ms=7,
                              label="Task-adapted model: fine-tuning, PEFT, RAG or ensemble")],
              loc="upper center", bbox_to_anchor=(0.45, -0.14), ncol=2, fontsize=7.8)
    gains = [r[4] - r[2] for r in rows]
    ax.set_title(f"Figure 6. Task-adapted models beat off-the-shelf prompted LLMs in 6 of 6 studies "
                 f"(median gain +{np.median(gains):.2f})")
    save(fig, "fig06_llm_adaptation")


# ---- Figure 7: headline performance forest-style dot plot --------------------------
def forest(ax, rows, title, xlab, xlim):
    rows = [r for r in rows]
    rows.sort(key=lambda r: (TASK_ORDER.index(task_of[r[0]]),
                             -(r[1] if r[1] is not None else (r[2] + r[3]) / 2)))
    y = 0; yt, yl = [], []
    prev = None
    for sid, v, lo, hi, kind, note in rows:
        t = task_of[sid]
        if t != prev:
            y -= 0.7
            ax.text(xlim[0] + 0.005, y + 0.02, t, fontsize=7.4, color=MUTED, fontweight="semibold", va="bottom")
            prev = t
            y -= 0.55
        col = FAM_COL[fam_of[sid]]
        if lo is not None:
            ax.plot([lo, hi], [y, y], color=col, lw=1.6 if kind == "ci" else 4, alpha=1 if kind == "ci" else 0.35,
                    solid_capstyle="butt" if kind == "ci" else "round")
        if v is not None:
            ax.scatter(v, y, s=40, color=col, zorder=3, marker="s" if kind == "ci" else "o")
        else:
            ax.scatter((lo + hi) / 2, y, s=34, facecolor="white", edgecolor=col, lw=1.3, zorder=3)
        if note:
            ax.text(1.02, y, note, fontsize=6.6, color=MUTED, ha="left", va="center",
                    transform=mpl.transforms.blended_transform_factory(ax.transAxes, ax.transData))
        yt.append(y); yl.append(lab_of[sid]); y -= 1
    ax.set_yticks(yt); ax.set_yticklabels(yl, fontsize=7.4)
    ax.tick_params(axis="y", length=0)
    ax.set_xlim(*xlim); ax.set_ylim(y + 0.3, 0.2)
    ax.xaxis.grid(True); ax.set_axisbelow(True)
    ax.set_xlabel(xlab); ax.set_title(title, fontsize=10.5)


def fig_forest():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.6, 9.6), gridspec_kw={"width_ratios": [1, 1.15], "wspace": 0.58})
    forest(a1, AUROC, "(a) AUROC, best model per study (n = 15)", "AUROC", (0.40, 1.005))
    forest(a2, F1, "(b) F1, best model per study (n = 28)", "F1", (0.0, 1.005))
    a1.axvline(0.5, color="#B03A2E", lw=0.8, ls=":")
    h = [Patch(color=FAM_COL[f], label=f) for f in FAM_ORDER]
    h += [Line2D([], [], marker="s", ls="-", color="#666", lw=1.6, ms=5, label="95% CI"),
          Line2D([], [], color="#666", lw=4, alpha=0.35, label="range (concepts, sites or horizons)"),
          Line2D([], [], marker="o", ls="", mfc="white", mec="#666", ms=6, label="only a range reported")]
    fig.legend(handles=h, loc="lower center", ncol=4, fontsize=8, bbox_to_anchor=(0.5, -0.02))
    fig.suptitle("Figure 7. Headline performance by task: extraction and phenotyping score high; "
                 "prediction and staging score lower", x=0.01, ha="left", fontsize=11.5, fontweight="semibold")
    fig.subplots_adjust(left=0.13, right=0.9, top=0.92, bottom=0.1)
    save(fig, "fig07_headline_performance")


# ---- Figure 8: added value of free text over structured data -------------------------
TEXT_GAIN = [  # label, structured-only, text alone (or None), structured + text / text model, metric
    # One row per study at its shortest horizon (used for the vote count), then longer-horizon rows.
    # S040 Table 2 p. 5; S011 abstract p. 1; S042 Tables 4 and 7 (accuracy, -1 day) pp. 3, 5
    ("S040 Wei 2025: MCI/ADRD phenotype", 0.56, 0.94, 0.97, "AUROC (best single coded source)"),
    ("S011 Knox 2025: ADRD phenotype", 0.848, None, 0.953, "AUROC (ICD codes vs note LLM)"),
    ("S042 Li 2025: AD 1 d before dx", 0.75, None, 0.83, "accuracy (RF codes vs note LLM)"),
    ("S027 Hane 2020: onset, year 0", 0.84, None, 0.94, "AUROC"),
    ("S081 Ben Miled 2020: dementia in 1 y", 0.704, 0.741, 0.774, "accuracy (best single coded source)"),
    ("S030 Penfold 2022: MCI", 0.598, None, 0.670, "AUROC (demographics only)"),
    ("S027 Hane 2020: onset, year 3", 0.67, None, 0.70, "AUROC"),
    ("S070 Zolnoori 2023: ADRD in 1 y", 0.73, None, 0.75, "AUROC"),
    ("S027 Hane 2020: onset, year 8", 0.59, None, 0.58, "AUROC"),
    ("S042 Li 2025: AD 10 y before dx", 0.40, None, 0.53, "accuracy (RF codes vs note LLM)"),
]

# Notes vs structured data at every reported prediction horizon (years before the index date)
# S027 Hane 2020, Table 3 p. 7: AUROC, baseline (structured) vs clinical notes; index = ADRD onset
# S042 Li 2025, Tables 4 and 7 pp. 3, 5: accuracy, CARE-AD (notes) vs random forest on ICD codes,
#   medications and abnormal labs; index = first ICD-coded AD diagnosis; 0 = 1 day before
HORIZON = [  # study ID, metric, years before index, structured only, with notes, source
    *[("S027", "AUROC", y, s_, n_, "Table 3, p. 7") for y, s_, n_ in
      [(0, 0.84, 0.94), (3, 0.67, 0.70), (4, 0.66, 0.69), (5, 0.61, 0.68), (6, 0.62, 0.63), (7, 0.62, 0.68),
       (8, 0.59, 0.58)]],
    *[("S042", "accuracy", y, s_, n_, "Tables 4 and 7, pp. 3, 5") for y, s_, n_ in
      [(0, 0.75, 0.83), (1, 0.70, 0.76), (2, 0.65, 0.71), (3, 0.53, 0.67), (5, 0.51, 0.61), (7, 0.45, 0.58),
       (10, 0.40, 0.53)]],
]


def fig_text_gain():
    fig, ax = plt.subplots(figsize=(8.8, 5.0))
    n = len(TEXT_GAIN)
    for i, (lab, s, t, c, met) in enumerate(TEXT_GAIN):
        y = n - 1 - i
        col = "#0072B2" if c >= s else "#B03A2E"
        ax.annotate("", xy=(c, y), xytext=(s, y),
                    arrowprops=dict(arrowstyle="-|>", color=col, lw=1.6, shrinkA=4, shrinkB=4))
        ax.scatter(s, y, s=55, facecolor="white", edgecolor="#555", lw=1.4, zorder=3)
        ax.scatter(c, y, s=60, color=col, zorder=3)
        if t is not None:
            ax.scatter(t, y, s=42, marker="D", facecolor="white", edgecolor=col, lw=1.2, zorder=3)
        ax.text(1.02, y, f"{c - s:+.2f}", ha="left", va="center", fontsize=9.5, fontweight="semibold", color=col,
                transform=ax.get_yaxis_transform())
        ax.text(0.385, y - 0.32, met, fontsize=6.8, color=MUTED, va="center")
    ax.set_yticks(range(n)); ax.set_yticklabels([r[0] for r in TEXT_GAIN][::-1], fontsize=8)
    ax.tick_params(axis="y", length=0)
    ax.set_xlim(0.38, 1.0); ax.set_ylim(-0.8, n - 0.3)
    ax.text(1.02, n - 0.45, "change", transform=ax.get_yaxis_transform(), fontsize=7.8, color=MUTED)
    ax.xaxis.grid(True); ax.set_axisbelow(True)
    ax.set_xlabel("Score")
    ax.legend(handles=[Line2D([], [], marker="o", ls="", mfc="white", mec="#555", ms=7, label="Structured / coded data only"),
                       Line2D([], [], marker="D", ls="", mfc="white", mec="#0072B2", ms=6, label="Notes alone"),
                       Line2D([], [], marker="o", ls="", color="#0072B2", ms=7, label="With clinical notes")],
              loc="upper center", bbox_to_anchor=(0.4, -0.12), ncol=3, fontsize=7.8)
    ax.set_title("Figure 8. Note-based models beat structured-data models in 7 of 7 studies; "
                 "the gain varied with prediction horizon")
    save(fig, "fig08_text_vs_structured")


# ---- Figure 9: RQ2 harmonisation and semantic fidelity -----------------------------
def fig_harm():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.2, 4.0))
    order = list(HARM)
    vals = [len(HARM[k]) for k in order]
    cols = ["#0072B2", "#56B4E9", "#009E73", "#E69F00", "#BDBDBD"]
    a1.barh(order[::-1], vals[::-1], color=cols[::-1])
    for i, v in enumerate(vals[::-1]):
        a1.text(v + 0.3, i, str(v), va="center", fontsize=8.5)
    a1.text(0.3, -0.85, "OMOP CDM: 0 studies  ·  HL7 FHIR: 0 implemented (proposed in S076)",
            fontsize=7.8, color="#B03A2E")
    a1.set_xlim(0, 19); a1.set_ylim(-1.2, 4.5); a1.set_title("(a) Furthest harmonisation target reached")
    a1.set_xlabel("Studies")
    order = list(FIDELITY)
    vals = [len(FIDELITY[k]) for k in order]
    cols = ["#0072B2", "#009E73", "#E69F00", "#56B4E9", "#CC79A7", "#BDBDBD"]
    a2.barh(order[::-1], vals[::-1], color=cols[::-1])
    for i, v in enumerate(vals[::-1]):
        a2.text(v + 0.3, i, str(v), va="center", fontsize=8.5)
    a2.set_xlim(0, 17); a2.set_title("(b) How the text-to-structure mapping was checked")
    a2.set_xlabel("Studies")
    for a in (a1, a2):
        a.tick_params(axis="y", length=0)
    fig.suptitle("Figure 9. Harmonisation rarely goes beyond local schemas; no study reached OMOP or FHIR",
                 x=0.01, ha="left", fontsize=11.5, fontweight="semibold")
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    save(fig, "fig09_harmonisation")


# ---- Figure 10: RQ3 modalities fused with text -------------------------------------
def fig_modal():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.0, 3.9), gridspec_kw={"width_ratios": [1.05, 1]})
    order = list(FUSION)
    vals = [len(FUSION[k]) for k in order]
    a1.barh(order[::-1], vals[::-1], color=["#CC79A7", "#56B4E9", "#E69F00", "#0072B2", "#BDBDBD"])
    for i, v in enumerate(vals[::-1]):
        a1.text(v + 0.3, i, str(v), va="center", fontsize=8.5)
    a1.set_xlim(0, 31); a1.set_xlabel("Studies"); a1.set_title("(a) Fusion design")
    # counts derived from the workbook column 'Structured data elements' among studies that fuse text
    fused = inc[inc["Fusion design"] != "Text only"]["Structured data elements"].astype(str)
    pat = {"Coded diagnoses / medications / procedures": r"Diagnosis|Medication|Procedure",
           "Demographics": r"Demographic", "Standardised assessments (OASIS, MDS, ADL)": r"Standardised assessments",
           "Labs / vitals": r"Laborator|Vital"}
    mods = {k: int(fused.str.contains(v, regex=True).sum()) for k, v in pat.items()}
    mods.update({"Recorded speech (research)": 1, "MRI (validation only, not input)": 1,
                 "Neuroimaging as model input": 0, "EEG / signals": 0, "Genomics / biomarkers": 0,
                 "Federated training across sites": 0})  # verified by full-text search of all 40 PDFs
    names = list(mods)[::-1]; v = [mods[k] for k in names]
    a2.barh(names, v, color=["#B03A2E" if x == 0 else "#009E73" for x in v])
    for i, x in enumerate(v):
        a2.text(x + 0.2, i, str(x), va="center", fontsize=8.5, color="#B03A2E" if x == 0 else INK)
    a2.set_xlim(0, 11); a2.set_xlabel("Studies"); a2.set_title("(b) What was combined with text")
    for a in (a1, a2):
        a.tick_params(axis="y", length=0)
    fig.suptitle("Figure 10. Multimodal work means text plus codes; imaging, EEG, genomics and federated "
                 "training are absent", x=0.01, ha="left", fontsize=11.5, fontweight="semibold")
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    save(fig, "fig10_multimodal_federated")


# ---- Figure 11: RQ4 trustworthiness indicators + readiness -------------------------
def fig_rq4():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.2, 4.9), gridspec_kw={"width_ratios": [2.1, 1]})
    ind = [
        ("External or cross-site validation", inc["External validation"]),
        ("95% CI for the headline metric", inc["95% CI reported"]),
        ("Calibration assessed", inc["Calibration"]),
        ("Demographic subgroup / fairness analysis", inc["Demographic fairness analysis"]),
        ("Explainability mechanism", inc["XAI mechanisms — reported"].replace(
            {"Not applicable": "Partial", "Not reported": "No"})),
        ("Privacy safeguards described", inc["Privacy principles and safeguards — reported"].replace(
            {"Not reported": "No"})),
        ("No design feature likely to inflate results", inc["Optimism flag"].map({"No": "Yes", "Yes": "No"})),
    ]
    cats = [("Yes", "#0072B2"), ("Partial", "#9ECAE1"), ("No", "#EDEDED")]
    for i, (name, s) in enumerate(ind[::-1]):
        left = 0
        for c, col in cats:
            v = int((s == c).sum())
            a1.barh(i, v, left=left, color=col, edgecolor="white", height=0.66)
            if v:
                a1.text(left + v / 2, i, str(v), ha="center", va="center", fontsize=8.2,
                        color="white" if c == "Yes" else INK)
            left += v
    a1.set_yticks(range(len(ind))); a1.set_yticklabels([n for n, _ in ind][::-1], fontsize=8.4)
    a1.set_xlim(0, 40); a1.set_xlabel("Studies (n = 40)")
    a1.tick_params(axis="y", length=0)
    a1.legend(handles=[Patch(color=c, label=l) for l, c in cats], ncol=3, loc="upper center",
              bbox_to_anchor=(0.5, -0.17), fontsize=8)
    a1.set_title("(a) Validation, fairness and trust indicators")
    lv = inc["Readiness level"].value_counts().reindex(["R1", "R2", "R3", "R4", "R5"], fill_value=0)
    desc = {"R1": "Concept", "R2": "Internal validation", "R3": "External validation",
            "R4": "Prospective / silent", "R5": "Deployed"}
    for i, (k, v) in enumerate(lv.items()):
        a2.barh(i, v, color="#009E73" if k != "R2" else "#56B4E9")
        a2.text(v + 0.5, i, f"{v}", va="center", fontsize=9)
    a2.set_yticks(range(5)); a2.set_yticklabels([f"{k}  {desc[k]}" for k in lv.index], fontsize=8.4)
    a2.invert_yaxis(); a2.set_xlim(0, 38); a2.set_xlabel("Studies")
    a2.tick_params(axis="y", length=0)
    a2.set_title("(b) Clinical workflow readiness")
    fig.suptitle("Figure 11. Validation and trust: 33 of 40 studies stop at internal validation; "
                 "1 reports demographic fairness", x=0.01, ha="left", fontsize=11.5, fontweight="semibold")
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    save(fig, "fig11_rq4_trust_readiness")


# ---- Figure 12: explainability approach + data-source concentration ----------------
def fig_xai_sources():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.4, 4.2))
    order = list(XAI); vals = [len(XAI[k]) for k in order]
    a1.barh(order[::-1], vals[::-1], color=["#BDBDBD", "#56B4E9", "#CC79A7", "#0072B2", "#009E73", "#E69F00"])
    for i, v in enumerate(vals[::-1]):
        a1.text(v + 0.2, i, str(v), va="center", fontsize=8.5)
    a1.set_xlim(0, 15.5); a1.set_xlabel("Studies"); a1.set_title("(a) Explainability approach")
    src = {k: len(v) for k, v in SOURCE.items()}
    singles = 40 - sum(src.values())
    names = list(src) + [f"{singles} other single-study sources"]
    vals = list(src.values()) + [singles]
    a2.barh(names[::-1], vals[::-1], color=["#BDBDBD"] + ["#0072B2"] * len(src))
    for i, v in enumerate(vals[::-1]):
        a2.text(v + 0.2, i, str(v), va="center", fontsize=8.5)
    a2.set_xlim(0, 21); a2.set_xlabel("Studies"); a2.set_title("(b) Studies per data source (25 sources)")
    for a in (a1, a2):
        a.tick_params(axis="y", length=0)
    fig.suptitle("Figure 12. Explanations are mostly global or intrinsic; 40 studies draw on 25 data sources, "
                 "8 from one system", x=0.01, ha="left", fontsize=11.5, fontweight="semibold")
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    save(fig, "fig12_xai_and_sources")


# ---- Figure 13: RQ contribution heatmap ---------------------------------------------
def fig_rq_heat():
    # one '— level' column per RQ; matched by prefix because the RQ4 column was renamed in the workbook
    # ('RQ4 Validation, fairness, translation — level' -> 'RQ4 Validation, fairness, explainability, privacy — level')
    rq = []
    for i in range(1, 5):
        cols = [c for c in inc.columns if c.startswith(f"RQ{i} ") and c.endswith("— level")]
        if len(cols) != 1:
            raise KeyError(f"expected one 'RQ{i} ... — level' column in the workbook, found {cols}")
        rq += cols
    score = {"High": 3, "Medium–High": 2.5, "Medium": 2, "Low–Medium": 1.5, "Low": 1}
    d = inc[["Label"] + rq].copy()
    for c in rq:
        d[c] = d[c].map(score).fillna(0)
    d["tot"] = d[rq].sum(axis=1)
    d = d.sort_values("tot", ascending=False)
    fig, ax = plt.subplots(figsize=(6.4, 11.4))
    cmap = mpl.colors.ListedColormap(["#F4F4F4", "#DCEAF6", "#A9CBE8", "#6BAED6", "#3B87C4", "#08519C"])
    norm = mpl.colors.BoundaryNorm([-0.25, 0.25, 1.25, 1.75, 2.25, 2.75, 3.25], cmap.N)
    ax.imshow(d[rq].values, aspect="auto", cmap=cmap, norm=norm)
    ax.set_yticks(range(len(d))); ax.set_yticklabels(d["Label"], fontsize=7.6)
    ax.set_xticks(range(4)); ax.set_xticklabels(["RQ1\nAlgorithms", "RQ2\nHarmonisation", "RQ3\nMultimodal /\nfederated",
                                                  "RQ4\nValidation /\nfairness"], fontsize=8)
    ax.xaxis.tick_top(); ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xticks(np.arange(-0.5, 4), minor=True); ax.set_yticks(np.arange(-0.5, len(d)), minor=True)
    ax.grid(which="minor", color="white", lw=1.2)
    tot = (inc[rq] == "High").sum()
    for j, c in enumerate(rq):
        ax.text(j, len(d) + 0.2, f"High: {int(tot[c])}", ha="center", va="top", fontsize=7.8, color=MUTED)
    ax.legend(handles=[Patch(color="#08519C", label="High"), Patch(color="#6BAED6", label="Medium"),
                       Patch(color="#DCEAF6", label="Low"), Patch(color="#F4F4F4", label="None")],
              ncol=4, loc="upper center", bbox_to_anchor=(0.4, -0.035), fontsize=7.8)
    ax.set_title("Figure 13. Contribution of each study to RQ1-RQ4\n", pad=42)
    save(fig, "fig13_rq_contribution")



# --------------------------------------------------------------------------------------
# Geography: where the data came from (country of the data source, not author affiliation)
# Sources: 'Country' and 'Setting' fields, each checked against the institution named in the PDF.
# --------------------------------------------------------------------------------------
import json as _json
import urllib.request as _url
GEO = ROOT / "synthesis" / "data" / "geo"   # downloaded on first run
GEO_FILES = {
    "ne_110m_admin_0_countries.geojson":
        "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_110m_admin_0_countries.geojson",
    "us_states.geojson":
        "https://raw.githubusercontent.com/PublicaMundi/MappingAPI/master/data/geojson/us-states.json",
}


def _geojson(name):
    f = GEO / name
    if not f.exists():
        GEO.mkdir(parents=True, exist_ok=True)
        try:
            _url.urlretrieve(GEO_FILES[name], f)
        except Exception as e:
            if f.exists():
                f.unlink()
            raise RuntimeError(f"Could not download {name} ({e}). Download it by hand from\n  {GEO_FILES[name]}\n"
                               f"and save it as {f}") from e
    return _json.load(open(f))


# Data-source state for US studies; 'National' = multi-state national data (VA, OptumLabs)
US_STATE = {
    "S003": ["Minnesota"], "S049": ["Minnesota"], "S094": ["Minnesota"],
    "S006": ["Massachusetts"], "S008": ["Massachusetts"], "S012": ["Massachusetts"], "S016": ["Massachusetts"],
    "S033": ["Massachusetts"], "S037": ["Massachusetts"], "S040": ["Massachusetts"], "S069": ["Massachusetts"],
    "S041": ["New York"], "S050": ["New York"], "S065": ["New York"], "S070": ["New York"], "S089": ["New York"],
    "S036": ["Illinois", "New York"],          # Northwestern + Weill Cornell
    "S052": ["Indiana"], "S081": ["Indiana"], "S011": ["South Carolina"], "S030": ["Washington"],
    "S039": ["Florida"], "S054": ["Pennsylvania"], "S060": ["Missouri"], "S095": ["Michigan"],
    "S027": ["National"], "S038": ["National"], "S042": ["National"], "S074": ["National"],
}
CONTINENT = {"USA": "North America", "Canada": "North America", "UK": "Europe", "Italy": "Europe", "Spain": "Europe",
             "Germany": "Europe", "Australia": "Oceania", "Taiwan (probable)": "Asia"}
NE_NAME = {"USA": "United States of America", "UK": "United Kingdom", "Taiwan (probable)": "Taiwan"}


def _equal_earth(lon, lat):
    A1, A2, A3, A4 = 1.340264, -0.081106, 0.000893, 0.003796
    lam, phi = np.radians(lon), np.radians(lat)
    th = np.arcsin(np.sqrt(3) / 2 * np.sin(phi))
    x = 2 * np.sqrt(3) * lam * np.cos(th) / (3 * (A1 + 3 * A2 * th**2 + th**6 * (7 * A3 + 9 * A4 * th**2)))
    y = th * (A1 + A2 * th**2 + th**6 * (A3 + A4 * th**2))
    return x, y


def _albers_us(lon, lat):
    p1, p2, p0, l0 = map(np.radians, (29.5, 45.5, 37.5, -96.0))
    n = (np.sin(p1) + np.sin(p2)) / 2
    C = np.cos(p1) ** 2 + 2 * n * np.sin(p1)
    r0 = np.sqrt(C - 2 * n * np.sin(p0)) / n
    lam, phi = np.radians(lon), np.radians(lat)
    r = np.sqrt(C - 2 * n * np.sin(phi)) / n
    th = n * (lam - l0)
    return r * np.sin(th), r0 - r * np.cos(th)


def _rings(geom):
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    for poly in polys:
        yield np.array(poly[0])  # outer ring only


def _draw(ax, geom, proj, **kw):
    from matplotlib.patches import Polygon
    for ring in _rings(geom):
        x, y = proj(ring[:, 0], ring[:, 1])
        ax.add_patch(Polygon(np.c_[x, y], closed=True, **kw))


def geography_tables():
    c = inc["Country (coded)"].value_counts().rename_axis("Country").reset_index(name="Studies")
    c["Share (%)"] = (100 * c["Studies"] / len(inc)).round(1)
    c["Continent"] = c["Country"].map(CONTINENT)
    c["Study IDs"] = c["Country"].map(lambda k: "; ".join(sorted(inc.loc[inc["Country (coded)"] == k, "Study ID"])))
    rows = [(st, sid) for sid, sts in US_STATE.items() for st in sts]
    u = pd.DataFrame(rows, columns=["State", "Study ID"]).groupby("State")["Study ID"].agg(
        Studies="count", **{"Study IDs": lambda v: "; ".join(sorted(v))}).reset_index().sort_values(
        "Studies", ascending=False)
    return c, u


BINS = [(1, 1, "#C6DBEF"), (2, 2, "#9ECAE1"), (3, 3, "#4292C6"), (4, 99, "#08306B")]


STATE_LABEL_LONLAT = {  # interior label points (lon, lat)
    "Massachusetts": (-71.8, 42.3), "New York": (-75.3, 42.9), "Minnesota": (-94.3, 46.3), "Indiana": (-86.2, 39.9),
    "Illinois": (-89.2, 40.1), "Missouri": (-92.5, 38.4), "Michigan": (-84.7, 43.4), "Pennsylvania": (-77.6, 40.9),
    "South Carolina": (-80.9, 33.9), "Florida": (-81.5, 28.3), "Washington": (-120.4, 47.4)}


def _col(n):
    if n == 0:
        return "#EFEFEF"
    return next(c for lo, hi, c in BINS if lo <= n <= hi)


def fig_world():
    countries, _ = geography_tables()
    cnt = {NE_NAME.get(k, k): v for k, v in zip(countries["Country"], countries["Studies"])}
    world = _geojson("ne_110m_admin_0_countries.geojson")
    fig = plt.figure(figsize=(12.4, 8.4))
    ax = fig.add_axes([0.0, 0.34, 1.0, 0.56])
    for f in world["features"]:
        name = f["properties"]["ADMIN"]
        if name == "Antarctica":
            continue
        n = cnt.get(name, 0)
        hatch = "////" if name == "Taiwan" else None
        _draw(ax, f["geometry"], _equal_earth, fc=_col(n), ec="white", lw=0.4, hatch=hatch)
    ax.set_xlim(-2.75, 2.75); ax.set_ylim(-1.05, 1.42); ax.set_aspect("equal"); ax.axis("off")
    # count labels; Europe uses leader lines
    labels = [("USA", -98, 39, None), ("Canada", -100, 58, None), ("Australia", 134, -25, None),
              ("UK", -2, 54, (-32, 63)), ("Germany", 10, 51, (35, 66)), ("Italy", 12.5, 42.5, (33, 33)),
              ("Spain", -3.7, 40.2, (-32, 36)), ("Taiwan (probable)", 121, 23.7, (148, 12))]
    for k, lon, lat, off in labels:
        n = int(countries.set_index("Country").loc[k, "Studies"])
        x, y = _equal_earth(lon, lat)
        name = k.replace(" (probable)", "*")
        if off is None:
            ax.text(x, y, f"{name}\n{n}", ha="center", va="center", fontsize=10 if n > 2 else 8.5,
                    fontweight="semibold", color="white" if n >= 3 else INK)
        else:
            ox, oy = _equal_earth(*off)
            ax.annotate(f"{name} {n}", xy=(x, y), xytext=(ox, oy), fontsize=8.5, fontweight="semibold",
                        ha="center", va="center", color=INK,
                        arrowprops=dict(arrowstyle="-", color="#777", lw=0.7, shrinkA=2, shrinkB=1))
    ax.legend(handles=[Patch(fc=c, label=("1 study" if hi == 1 else f"{lo} studies" if lo == hi else f"{lo}+ studies"))
                       for lo, hi, c in BINS] + [Patch(fc="#EFEFEF", label="none")],
              loc="lower left", bbox_to_anchor=(0.03, 0.16), fontsize=8, ncol=1, title="Studies per country",
              title_fontsize=8.5)
    # (b) ranking with share and continent totals
    bx = fig.add_axes([0.20, 0.08, 0.42, 0.22])
    c = countries.sort_values("Studies")
    cont_col = {"North America": "#08519C", "Europe": "#6BAED6", "Oceania": "#41AB5D", "Asia": "#FD8D3C"}
    bx.barh([k.replace(" (probable)", " *") for k in c["Country"]], c["Studies"], color=[_col(n) for n in c["Studies"]],
            hatch=None)
    for i, (n, sh) in enumerate(zip(c["Studies"], c["Share (%)"])):
        bx.text(n + 0.4, i, f"{n}  ({sh:.1f}%)", va="center", fontsize=8.3)
    bx.set_xlim(0, 36); bx.set_xlabel("Included studies (n = 40)"); bx.tick_params(axis="y", length=0)
    bx.set_title("(b) Studies by country of data source", fontsize=10)
    cx = fig.add_axes([0.73, 0.08, 0.22, 0.22])
    ct = countries.groupby("Continent")["Studies"].sum().reindex(["North America", "Europe", "Oceania", "Asia"])
    cx.barh(ct.index[::-1], ct.values[::-1], color="#7F8FA6")
    for i, n in enumerate(ct.values[::-1]):
        cx.text(n + 0.4, i, f"{n}  ({100 * n / 40:.1f}%)", va="center", fontsize=8.3)
    cx.set_xlim(0, 38); cx.set_xlabel("Included studies"); cx.tick_params(axis="y", length=0)
    cx.set_title("(c) By continent", fontsize=10)
    fig.text(0.01, 0.962, f"Figure 14. Where the studies were conducted: {int(cnt['United States of America'])} of 40 "
             f"({100 * cnt['United States of America'] / 40:.1f}%) use US data; none come from Africa, South America "
             f"or mainland Asia", fontsize=11.5, fontweight="semibold", ha="left")
    fig.text(0.01, 0.928, "(a) Countries shaded by the number of included studies whose data came from them",
             fontsize=10, fontweight="semibold", ha="left")
    fig.text(0.01, 0.01, "* S014 does not state its data source; clinical co-authors are at Taiwanese hospitals. "
             "Country = location of the data source, checked against the institution named in each PDF.",
             fontsize=7.3, color=MUTED, ha="left")
    save(fig, "fig14_studies_by_country")


def fig_us():
    _, states = geography_tables()
    cnt = dict(zip(states["State"], states["Studies"]))
    us = _geojson("us_states.geojson")
    fig = plt.figure(figsize=(12.4, 6.0))
    ax = fig.add_axes([0.0, 0.04, 0.62, 0.84])
    centroids = {}
    for f in us["features"]:
        name = f["properties"]["name"]
        if name in ("Alaska", "Hawaii", "Puerto Rico"):
            continue
        n = cnt.get(name, 0)
        _draw(ax, f["geometry"], _albers_us, fc=_col(n), ec="white", lw=0.6)
        if n:
            centroids[name] = _albers_us(*STATE_LABEL_LONLAT[name])
    ax.set_aspect("equal"); ax.axis("off"); ax.autoscale_view()
    nudge = {}
    for name, (x, y) in centroids.items():
        dx, dy = nudge.get(name, (0, 0))
        n = cnt[name]
        if name == "Massachusetts":
            ax.annotate(f"MA {n}", xy=(x, y), xytext=(x + 0.015, y + 0.085), fontsize=9.5, fontweight="semibold",
                        ha="center", arrowprops=dict(arrowstyle="-", color="#555", lw=0.7))
        else:
            ax.text(x + dx, y + dy, str(n), ha="center", va="center", fontsize=9.5, fontweight="semibold",
                    color="white" if n >= 3 else INK)
    ax.text(0.02, 0.06, f"+ {cnt.get('National', 0)} studies on national multi-state data\n"
            "(Veterans Health Administration ×3, OptumLabs ×1)", transform=ax.transAxes, fontsize=8.5, color=INK)
    ax.legend(handles=[Patch(fc=c, label=(f"{lo}" if lo == hi else f"{lo}+")) for lo, hi, c in BINS]
              + [Patch(fc="#EFEFEF", label="0")], loc="lower right", fontsize=8, title="Studies", title_fontsize=8.5,
              ncol=5, bbox_to_anchor=(1.0, -0.02))
    ax.set_title("(a) US studies by state of the data source", fontsize=10, loc="left")
    bx = fig.add_axes([0.72, 0.12, 0.26, 0.74])
    st = states.assign(_k=states["State"].str.lower()).sort_values(["Studies", "_k"], ascending=[True, False])
    bx.barh(st["State"], st["Studies"], color=[_col(n) if s != "National" else "#BDBDBD"
                                                for s, n in zip(st["State"], st["Studies"])])
    for i, n in enumerate(st["Studies"]):
        bx.text(n + 0.15, i, str(n), va="center", fontsize=8.5)
    bx.set_xlim(0, 9.5); bx.set_xlabel("Studies"); bx.tick_params(axis="y", length=0)
    bx.set_title("(b) Ranking", fontsize=10, loc="left")
    ma_ny = cnt.get("Massachusetts", 0) + cnt.get("New York", 0)
    fig.text(0.01, 0.95, f"Figure 15. Within the US, Massachusetts ({cnt.get('Massachusetts', 0)}) and New York "
             f"({cnt.get('New York', 0)}) supply {ma_ny} of the 29 US studies", fontsize=11.5,
             fontweight="semibold", ha="left")
    fig.text(0.99, 0.005, "S036 uses data from Illinois and New York and is counted in both. Alaska, Hawaii and "
             "Puerto Rico (no studies) not shown.", fontsize=7.3, color=MUTED, ha="right")
    save(fig, "fig15_us_states")


# --------------------------------------------------------------------------------------
# NDD types and subtypes against the protocol scope (Eligibility criteria, Population)
# Named / pooled targets: workbook column 'NDD types (coded)'. Subtype rows: 'Clinical phenotype'.
# Mention status of untargeted NDDs: full-text search of all 40 PDFs, reference lists excluded
# (see verification_log/ndd_term_mentions.csv).
# --------------------------------------------------------------------------------------
def _ndd_sets():
    named, pooled = {}, {}
    for sid, v in zip(inc["Study ID"], inc["NDD types (coded)"]):
        named[sid] = {t for t, p in re.findall(r"\[([A-Za-z]+)(-pooled)?\]", v) if not p}
        pooled[sid] = {t for t, p in re.findall(r"\[([A-Za-z]+)(-pooled)?\]", v) if p}
    return named, pooled


# (group, row label, indent, code or explicit named IDs, explicit pooled IDs, status note when zero)
NDD_ROWS = [
    ("Dementia and cognitive continuum", "Dementia / ADRD, subtype not modelled", 0, "ADRD", None, ""),
    ("Dementia and cognitive continuum", "Alzheimer's disease", 0, "AD", None, ""),
    ("Dementia and cognitive continuum", "Mild cognitive impairment", 0, "MCI", None, ""),
    ("Dementia and cognitive continuum", "Subjective / early cognitive decline (pre-MCI)", 1,
     ["S006", "S008", "S033", "S041"], [], ""),
    ("Dementia and cognitive continuum", "Amnestic MCI", 1, ["S089"], [], ""),
    ("Dementia and cognitive continuum", "MCI-to-AD progression", 1, ["S036"], [], ""),
    ("Dementia subtypes", "Vascular dementia / VCI", 0, "VaD", None, ""),
    ("Dementia subtypes", "Dementia with Lewy bodies", 0, "DLB", None, ""),
    ("Dementia subtypes", "Frontotemporal dementia", 0, "FTD", None, ""),
    ("Dementia subtypes", "Primary progressive aphasia", 1, ["S069"], ["S076"], ""),
    ("Dementia subtypes", "Mixed dementia", 0, [], [], "mentioned only as an exclusion (S069)"),
    ("Dementia subtypes", "Parkinson's disease dementia", 0, [], [], "not mentioned in any study"),
    ("Parkinsonian disorders", "Parkinson's disease", 0, "PD", None, ""),
    ("Parkinsonian disorders", "Progressive supranuclear palsy", 0, [], [], "mentioned only as future work (S069)"),
    ("Parkinsonian disorders", "Corticobasal degeneration / syndrome", 0, [], [], "mentioned only as an exclusion (S069)"),
    ("Parkinsonian disorders", "Multiple system atrophy", 0, [], [], "not mentioned in any study"),
    ("Motor neuron disease", "ALS / MND", 0, "ALS", None, ""),
    ("Other rare NDDs", "Huntington's disease", 0, [], [], "not mentioned in any study"),
    ("Other rare NDDs", "Spinocerebellar ataxia", 0, [], [], "not mentioned in any study"),
    ("Other rare NDDs", "Prion disease / CJD", 0, [], [], "not mentioned in any study"),
]


def ndd_table():
    named, pooled = _ndd_sets()
    rows = []
    for grp, lab, ind, code, pool_ids, note in NDD_ROWS:
        if isinstance(code, str):
            n_ids = sorted(s for s in named if code in named[s])
            p_ids = sorted(s for s in pooled if code in pooled[s] and code not in named[s])
        else:
            n_ids, p_ids = sorted(code), sorted(pool_ids)
        rows.append(dict(Group=grp, NDD=lab, Level="subtype" if ind else "type", **{
            "Named target (studies)": len(n_ids), "Only pooled in ADRD (studies)": len(p_ids),
            "Named target IDs": "; ".join(n_ids), "Pooled IDs": "; ".join(p_ids),
            "Status if none": note}))
    return pd.DataFrame(rows)


def fig_ndd_gap():
    t = ndd_table()
    named, _ = _ndd_sets()
    core = {"AD", "ADRD", "MCI"}
    only_core = sum(1 for s in named if named[s] and named[s] <= core)
    fig, ax = plt.subplots(figsize=(12.6, 9.4))
    y = 0; yt, yl, ystyle = [], [], []
    prev = None
    for _, r in t.iterrows():
        if r["Group"] != prev:
            y -= 0.55
            ax.text(-0.005, y - 0.05, r["Group"].upper(), transform=ax.get_yaxis_transform(), ha="right",
                    va="center", fontsize=8, fontweight="semibold", color="#444")
            prev = r["Group"]; y -= 0.85
        sub = r["Level"] == "subtype"
        n, pl = r["Named target (studies)"], r["Only pooled in ADRD (studies)"]
        h = 0.52 if sub else 0.7
        ax.barh(y, n, height=h, color="#6BAED6" if sub else "#08519C", zorder=2)
        ax.barh(y, pl, left=n, height=h, color="#C6DBEF", zorder=2)
        if n + pl:
            ids = r["Named target IDs"] if n <= 4 else ""
            ptxt = f" (+{pl} pooled)" if pl else ""
            ax.text(n + pl + 0.3, y, f"{n}{ptxt}" + (f"   {ids}" if ids else ""), va="center", fontsize=8.3,
                    color=INK)
        else:
            ax.text(0.3, y, f"0  ·  {r['Status if none']}", va="center", fontsize=8.3, color="#B03A2E",
                    fontweight="semibold" if "not mentioned" in r["Status if none"] else "normal")
        yt.append(y); yl.append(("      " if sub else "") + r["NDD"]); ystyle.append(sub)
        y -= 0.78 if sub else 1.0
    ax.set_yticks(yt); ax.set_yticklabels(yl, fontsize=9)
    for tl, sub in zip(ax.get_yticklabels(), ystyle):
        tl.set_color(MUTED if sub else INK); tl.set_fontsize(8.3 if sub else 9.2)
    ax.tick_params(axis="y", length=0)
    ax.set_xlim(0, 25); ax.set_ylim(y + 0.3, 0.2)
    ax.xaxis.grid(True); ax.set_axisbelow(True); ax.spines["left"].set_visible(False)
    ax.set_xlabel("Included studies (n = 40); a study can target more than one NDD")
    ax.legend(handles=[Patch(color="#08519C", label="Named target"),
                       Patch(color="#6BAED6", label="Named target (subtype)"),
                       Patch(color="#C6DBEF", label="Only pooled inside an ADRD group"),
                       Patch(color="white", ec="#B03A2E", label="Gap: no study")],
              loc="lower right", fontsize=8.3, frameon=True, edgecolor="#DDDDDD")
    zero = int((t["Named target (studies)"] + t["Only pooled in ADRD (studies)"] == 0).sum())
    ax.set_title(f"Figure 16. NDD types and subtypes studied: {only_core} of 40 studies target only AD, dementia "
                 f"or MCI; {zero} listed types have no study", x=-0.33, ha="left")
    save(fig, "fig16_ndd_coverage_gaps")


def fig_ndd_heat():
    named, _ = _ndd_sets()
    rows = [("Dementia / ADRD (aggregate)", "ADRD"), ("Alzheimer's disease", "AD"), ("MCI / early decline", "MCI"),
            ("Vascular dementia / VCI", "VaD"), ("Dementia with Lewy bodies", "DLB"), ("Frontotemporal dementia", "FTD"),
            ("Parkinson's disease", "PD"), ("ALS / MND", "ALS"),
            ("PSP, MSA, CBD, HD, SCA, prion (6 types)", None)]
    task_short = {"Information extraction": "Information\nextraction", "Case detection / phenotyping": "Detection /\nphenotyping",
                  "Severity staging / score estimation": "Severity\nstaging", "Risk prediction / prognosis": "Risk prediction\n/ prognosis",
                  "Representation learning / subtyping": "Representation\n/ subtyping"}
    fam_short = {f: f.replace(" / ", " /\n").replace(" ", "\n", 1) if f != "Rule / lexicon NLP" else "Rule /\nlexicon NLP"
                 for f in FAM_ORDER}
    def mat(col, order):
        M = np.zeros((len(rows), len(order)), int)
        for i, (_, code) in enumerate(rows):
            if code is None:
                continue
            for j, c in enumerate(order):
                M[i, j] = sum(1 for s in named if code in named[s] and inc.set_index("Study ID").loc[s, col] == c)
        return M
    A, Bm = mat("Task type", TASK_ORDER), mat("Primary method family", FAM_ORDER)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.2, 6.0), gridspec_kw={"width_ratios": [1, 1], "wspace": 0.05})
    cmap = mpl.colors.LinearSegmentedColormap.from_list("b", ["#F7FBFF", "#C6DBEF", "#6BAED6", "#2171B5", "#08306B"])
    for ax, M, cols, title in [(a1, A, [task_short[t] for t in TASK_ORDER], "(a) Analytic task"),
                               (a2, Bm, [fam_short[f] for f in FAM_ORDER], "(b) Primary method family")]:
        disp = np.where(M == 0, np.nan, M)
        ax.imshow(np.zeros_like(M, float), cmap=mpl.colors.ListedColormap(["#F3F3F3"]), aspect="auto")
        ax.imshow(disp, cmap=cmap, vmin=0, vmax=9, aspect="auto")
        for i in range(M.shape[0]):
            for j in range(M.shape[1]):
                v = M[i, j]
                ax.text(j, i, str(v) if v else "–", ha="center", va="center", fontsize=9.5 if v else 9,
                        color=("white" if v >= 5 else INK) if v else "#B8B8B8", fontweight="semibold" if v else "normal")
        ax.set_xticks(range(len(cols))); ax.set_xticklabels(cols, fontsize=8.2)
        ax.xaxis.tick_top(); ax.tick_params(length=0)
        ax.set_xticks(np.arange(-0.5, len(cols)), minor=True); ax.set_yticks(np.arange(-0.5, len(rows)), minor=True)
        ax.grid(which="minor", color="white", lw=2)
        for sp in ax.spines.values():
            sp.set_visible(False)
        ax.set_title(title, pad=38, fontsize=10.5)
        ax.axhline(2.5, color="#555", lw=1.2); ax.axhline(7.5, color="#555", lw=1.2)
    a1.set_yticks(range(len(rows))); a1.set_yticklabels([r[0] for r in rows], fontsize=9)
    a2.set_yticks([])
    a1.text(-0.02, 1.0 / 9 * 7.5, "", transform=a1.transAxes)
    fig.text(0.01, 0.06, "Cells count studies naming the NDD as a target (pooled-only mentions excluded); "
             "a study naming several NDDs appears in several rows. Lines separate AD/dementia/MCI, other named NDDs "
             "and the rare NDDs with no study.", fontsize=7.6, color=MUTED)
    fig.suptitle("Figure 17. Where the evidence sits: non-AD NDDs appear only in extraction, phenotyping or subtyping "
                 "studies, never with generative LLMs or for risk prediction", x=0.01, ha="left", fontsize=11.5,
                 fontweight="semibold", y=1.0)
    fig.subplots_adjust(left=0.2, right=0.99, top=0.84, bottom=0.1)
    save(fig, "fig17_ndd_by_task_and_method")

# --------------------------------------------------------------------------------------
# 5. Vote counting (SWiM): direction of within-study effects, exact sign test
# --------------------------------------------------------------------------------------
# Studies that analysed the same dataset are counted once in the sign tests (they are not independent):
# S008 (Du 2024) used the same note sections as S006 (Guan 2025); S083 (Zhang 2026) used the dataset of S035
# (Vithanage 2025). A dataset favours an approach only if every study on it does.
SHARED_DATASET = {"S008": "S006", "S083": "S035"}


def _votes(label, pairs):
    """pairs: {study ID: (comparator value, approach value)} on each study's own metric and test set."""
    def count(ids):
        fav = {s for s in ids if pairs[s][1] > pairs[s][0]}
        ds = {}
        for s in ids:
            ds.setdefault(SHARED_DATASET.get(s, s), []).append(s in fav)
        k_ds = sum(all(v) for v in ds.values())
        p = binomtest(k_ds, len(ds), 0.5).pvalue if ds else float("nan")
        return len(fav), len(ids), k_ds, len(ds), p
    flagged = set(inc.loc[inc["Optimism flag"] == "Yes", "Study ID"])
    k, n, kd, nd, p = count(list(pairs))
    k2, n2, kd2, nd2, p2 = count([s for s in pairs if s not in flagged])
    return (label, k, n, kd, nd, p, k2, n2, kd2, nd2, p2)


def vote_counts():
    res = []
    # text adds value: one comparison per study at its shortest horizon
    notes = {"S040": (0.56, 0.97), "S011": (0.848, 0.953), "S042": (0.75, 0.83), "S027": (0.84, 0.94),
             "S081": (0.704, 0.774), "S030": (0.598, 0.670), "S070": (0.73, 0.75)}
    res.append(_votes("Clinical notes improve on structured / coded data", notes))
    res.append(_votes("Adapted model beats off-the-shelf prompted LLM", {r[0]: (r[2], r[4]) for r in ADAPT}))
    # transformer (encoder or adapted LLM) beats rule / keyword baseline on contextual tasks
    # S078: two-class task (in the three-class task F1 was 0.381 vs 0.387 for keywords)
    tr = {"S078": (0.475, 0.814), "S069": (0.59, 0.83), "S094": (0.62, 0.92)}
    res.append(_votes("Transformer beats rule / keyword baseline (contextual classification)", tr))
    # rule-based beats the best learned model; S095: best learned model's highest domain F1 (0.16) vs the
    # rule-based model's lowest domain F1 (0.46), validation set, Tables 1-3
    rb = {"S054": (0.894, 0.966), "S095": (0.16, 0.46)}
    res.append(_votes("Rule-based beats best learned model (narrow concept extraction)", rb))
    return pd.DataFrame(res, columns=[
        "Comparison", "Studies favouring", "Studies compared", "Datasets favouring", "Datasets compared",
        "Sign test p (two-sided, datasets)", "Without flagged: studies favouring", "Without flagged: studies compared",
        "Without flagged: datasets favouring", "Without flagged: datasets compared", "Without flagged: sign test p"])


if __name__ == "__main__":
    for f in [fig_prisma, fig_years, fig_landscape, fig_evidence_map, fig_h2h, fig_adapt, fig_forest,
              fig_text_gain, fig_harm, fig_modal, fig_rq4, fig_xai_sources, fig_rq_heat, fig_world, fig_us, fig_ndd_gap, fig_ndd_heat]:
        f()
    votes = vote_counts()
    print(votes.to_string(index=False))

    keep = ["Study ID", "Study", "Year", "Country (coded)", "Data-source level", "Care setting type",
            "Text language", "NDD types (coded)", "Task type", "Primary method family", "Families evaluated",
            "Harmonisation target", "Semantic fidelity (coded)", "Fusion design", "XAI approach",
            "External validation", "95% CI reported", "Calibration", "Demographic fairness analysis",
            "Optimism flag", "Readiness level", "Data source cluster", "Paper title"]
    inc[keep].to_csv(ROOT / "synthesis" / "synthesis_dataset.csv", index=False, encoding="utf-8-sig")
    # Synthesis tables as CSV (UTF-8 with BOM so Excel shows symbols such as en dashes correctly)
    TAB = OUT / "synthesis_tables"
    TAB.mkdir(exist_ok=True)
    csv = dict(index=False, encoding="utf-8-sig")
    pd.DataFrame(AUROC, columns=["Study ID", "AUROC", "Low", "High", "Interval", "Note"]).to_csv(
        TAB / "headline_auroc.csv", **csv)
    pd.DataFrame(F1, columns=["Study ID", "F1", "Low", "High", "Interval", "Note"]).to_csv(
        TAB / "headline_f1.csv", **csv)
    pd.DataFrame([(s[:4], m, f, l, v, lo, hi) for s, m, ms in H2H for f, l, v, lo, hi in ms],
                 columns=["Study ID", "Metric", "Family", "Model", "Value", "Low", "High"]).to_csv(
        TAB / "head_to_head.csv", **csv)
    pd.DataFrame(ADAPT, columns=["Study ID", "Off-the-shelf model", "Off-the-shelf score", "Adapted model",
                                 "Adapted score", "Metric"]).to_csv(TAB / "llm_adaptation.csv", **csv)
    pd.DataFrame(TEXT_GAIN, columns=["Comparison", "Structured only", "Notes alone", "With notes",
                                     "Metric"]).to_csv(TAB / "text_vs_structured.csv", **csv)
    hz = pd.DataFrame(HORIZON, columns=["Study ID", "Metric", "Years before index", "Structured only",
                                        "With notes", "Source"])
    hz.insert(5, "Gain", (hz["With notes"] - hz["Structured only"]).round(2))
    hz.to_csv(TAB / "notes_vs_structured_by_horizon.csv", **csv)
    votes.to_csv(TAB / "vote_counting.csv", **csv)
    by_country, by_state = geography_tables()
    by_country.to_csv(TAB / "studies_by_country.csv", **csv)
    by_state.to_csv(TAB / "studies_by_us_state.csv", **csv)
    ndd_table().to_csv(TAB / "ndd_coverage.csv", **csv)
    pd.crosstab(inc["Task type"], inc["Primary method family"]).reindex(
        index=TASK_ORDER, columns=FAM_ORDER, fill_value=0).to_csv(TAB / "task_by_family.csv", encoding="utf-8-sig")
    print(pd.crosstab(inc["Task type"], inc["Primary method family"]).reindex(index=TASK_ORDER, columns=FAM_ORDER, fill_value=0))
    print(inc["Primary method family"].value_counts())
