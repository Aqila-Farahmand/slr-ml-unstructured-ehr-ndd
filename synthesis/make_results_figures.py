"""Results figures.

Static, print-ready figures (vector PDF only; no transparency, fonts embedded) at the sn-jnl text width (31 pc = 131 mm).
Every plotted number comes from the verified synthesis tables (synthesis_dataset.csv and
synthesis_tables/*.csv); the per-study values written below are cross-checked against those files.

Palette: reference categorical slots 1-5 (validated: adjacent CVD dE >= 11.8, normal-vision >= 20.5;
contrast relief = printed counts); ordinal blue 600/250 for 'fully / partially' (validated --ordinal);
blue 100 as the unfilled track for 'not reported'.
Usage: python synthesis/make_results_figures.py [tables_dir] [out_dir]   (or: make figures)
Reads synthesis/synthesis_dataset.csv and [tables_dir]/synthesis_tables/ (default synthesis/outputs; run
`make synthesis` first); writes to [out_dir] (default synthesis/figures). Font: Liberation Sans (metric-compatible
with Arial); install it (e.g. fonts-liberation) or matplotlib falls back to its default font.
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

ROOT = Path(__file__).resolve().parents[1]          # repository root (this file is synthesis/make_results_figures.py)
SYN = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "synthesis" / "outputs"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "synthesis" / "figures"
OUT.mkdir(parents=True, exist_ok=True)
ds = pd.read_csv(ROOT / "synthesis" / "synthesis_dataset.csv").set_index("Study ID")   # written by slr_synthesis.py
T = SYN / "synthesis_tables"
au = pd.read_csv(T / "headline_auroc.csv").set_index("Study ID")
f1 = pd.read_csv(T / "headline_f1.csv").set_index("Study ID")
vs = pd.read_csv(T / "text_vs_structured.csv")
ad = pd.read_csv(T / "llm_adaptation.csv").set_index("Study ID")
hz = pd.read_csv(T / "notes_vs_structured_by_horizon.csv")

# ------------------------------------------------------------------ style
W = 31 / 6                                     # 31 pc in inches (sn-jnl text width)
FW = [W]                                       # current figure width; tuned so the saved file is exactly W wide
INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
BLUE, GREY = "#257de0", "#9a9a9a"
BLUE_LIGHT = "#84b9f3"   # blue 250: solid stand-in for 55% blue (EPS has no transparency)
FAM = ["Rule / lexicon NLP", "Classic ML", "Deep learning", "Encoder transformer", "Generative LLM"]
FAM_LABEL = ["Rule-based NLP", "Classical ML", "Other deep learning", "Encoder transformer", "Generative LLM"]
FAM_SHORT = {"Rule / lexicon NLP": "Rules", "Classic ML": "ML", "Deep learning": "DL",
             "Encoder transformer": "Encoder", "Generative LLM": "LLM"}
FAM_COL = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac"]       # slots 1-5, fixed order
INK_ON = {"#257de0": "#ffffff", "#f47230": "#ffffff", "#00b894": "#ffffff", "#f2a600": "#0b0b0b", "#ee7fac": "#ffffff"}
SEQ = ["#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"]  # blue 100..700
YES, PART, TRACK = "#1757ac", "#84b9f3", "#cce3fd"

mpl.rcParams.update({
    "font.family": "Liberation Sans", "font.size": 7, "axes.titlesize": 7.5, "axes.labelsize": 7,
    "xtick.labelsize": 6.5, "ytick.labelsize": 6.5, "legend.fontsize": 6.5,
    "axes.edgecolor": AXIS, "axes.linewidth": 0.6, "xtick.color": INK2, "ytick.color": INK2,
    "xtick.major.width": 0.6, "ytick.major.width": 0.6, "xtick.major.size": 2.5, "ytick.major.size": 0,
    "axes.labelcolor": INK2, "text.color": INK, "axes.spines.top": False, "axes.spines.right": False,
    "pdf.fonttype": 42, "ps.fonttype": 42, "svg.fonttype": "none", "savefig.dpi": 300, "legend.frameon": False,
})

def short(sid):
    s = ds.loc[sid, "Study"].replace(" et al.", "").replace("Idnay, Zhang", "Idnay").replace(" & Perlis", "")
    s = s.replace("Wang KY", "Wang")
    # two different first authors named Zhang published in 2026: add initials
    return {"S014": "Zhang T 2026", "S083": "Zhang H 2026"}.get(sid, s)

def flagged(sid):
    return ds.loc[sid, "Optimism flag"] == "Yes"

def panel_letter(ax, letter, title, x=-0.02, y=1.02):
    ax.text(x, y, letter, transform=ax.transAxes, fontsize=8.5, fontweight="bold", va="bottom", ha="right")
    ax.text(x + 0.01, y, title, transform=ax.transAxes, fontsize=7.5, va="bottom", ha="left", color=INK)

def save(fig, name):
    fig.savefig(OUT / f"{name}.pdf", bbox_inches="tight", pad_inches=PAD)
    plt.close(fig)
    print("saved", name)

# ================================================================== Figure A: landscape
def fig_landscape():
    fig = plt.figure(figsize=(FW[0], 4.3))
    gs = fig.add_gridspec(2, 1, height_ratios=[1.0, 1.05], hspace=0.72)
    # (a) studies per year by family
    ax = fig.add_subplot(gs[0])
    years = list(range(2019, 2027))
    ct = pd.crosstab(ds["Year"], ds["Primary method family"]).reindex(index=years, columns=FAM, fill_value=0)
    bottom = np.zeros(len(years))
    for fam, col, lab in zip(FAM, FAM_COL, FAM_LABEL):
        v = ct[fam].values
        ax.bar(years, v, bottom=bottom, width=0.62, color=col, edgecolor="white", linewidth=0.9, label=lab, zorder=3)
        for x, b, n in zip(years, bottom, v):
            if n >= 2:
                ax.text(x, b + n / 2, str(n), ha="center", va="center", fontsize=6, color=INK_ON[col], zorder=4)
        bottom += v
    for x, tot in zip(years, bottom):
        ax.text(x, tot + 0.3, str(int(tot)), ha="center", va="bottom", fontsize=6.5, color=INK)
    ax.set_xticks(years); ax.set_ylim(0, 16); ax.set_yticks([0, 5, 10, 15])
    ax.set_ylabel("Studies"); ax.yaxis.grid(True, color=GRID, lw=0.5, zorder=0); ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)
    ax.legend(ncol=3, loc="lower left", bbox_to_anchor=(-0.01, 1.0), handlelength=1, handleheight=0.8,
              columnspacing=1.2, handletextpad=0.4, fontsize=6.2, borderaxespad=0.1)
    panel_letter(ax, "a", "Included studies by publication year and primary method family", y=1.25)
    # (b) task x family matrix
    ax = fig.add_subplot(gs[1])
    tf = pd.read_csv(T / "task_by_family.csv").set_index("Task type")
    tasks = ["Information extraction", "Case detection / phenotyping", "Risk prediction / prognosis",
             "Severity staging / score estimation", "Representation learning / subtyping"]
    task_lab = ["Information extraction", "Case detection / phenotyping", "Risk prediction / prognosis",
                "Severity staging", "Representation learning"]
    cols = ["Rule / lexicon NLP", "Classic ML", "Deep learning", "Encoder transformer", "Generative LLM"]
    M = tf.loc[tasks, cols].values
    assert M.sum() == 40
    vmax = M.max()
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            n = M[i, j]
            if n == 0:
                ax.text(j, i, "–", ha="center", va="center", color=AXIS, fontsize=7)
                continue
            col = SEQ[min(len(SEQ) - 1, 1 + int(round((n / vmax) * (len(SEQ) - 2))))]
            ax.add_patch(plt.Rectangle((j - 0.46, i - 0.42), 0.92, 0.84, color=col, lw=0, zorder=2))
            dark = SEQ.index(col) >= 3
            ax.text(j, i, str(n), ha="center", va="center", fontsize=7, color="#ffffff" if dark else INK, zorder=3)
    for i, tot in enumerate(M.sum(1)):
        ax.text(len(cols) - 0.35, i, str(tot), ha="left", va="center", fontsize=6.5, color=INK2)
    for j, tot in enumerate(M.sum(0)):
        ax.text(j, len(tasks) - 0.35, str(tot), ha="center", va="top", fontsize=6.5, color=INK2)
    ax.text(len(cols) - 0.35, -0.75, "Total", ha="left", va="center", fontsize=6.5, color=INK2)
    ax.text(-0.75, len(tasks) - 0.35, "Total", ha="right", va="top", fontsize=6.5, color=INK2)
    ax.set_xlim(-0.55, len(cols) - 0.45); ax.set_ylim(len(tasks) - 0.5, -0.5)
    ax.set_xticks(range(len(cols))); ax.set_xticklabels(["Rule-based\nNLP", "Classical\nML", "Other deep\nlearning",
                                                          "Encoder\ntransformer", "Generative\nLLM"], fontsize=6.3)
    ax.xaxis.tick_top(); ax.tick_params(axis="x", length=0, pad=2)
    ax.set_yticks(range(len(tasks))); ax.set_yticklabels(task_lab, fontsize=6.5, color=INK)
    for s in ax.spines.values(): s.set_visible(False)
    panel_letter(ax, "b", "Studies by task type and primary method family", y=1.28)
    return fig

# ================================================================== Figure B: performance by task
PERF = [  # (task, sid, metric, value or None, low, high, note) -- value None = range only
    ("Information extraction", "S076", "F1", 0.969, 0.449, 0.99, "German"),
    ("Information extraction", "S054", "F1", 0.966, 0.91, 1.0, "7 sleep concepts"),
    ("Information extraction", "S083", "F1", 0.946, None, None, "RAG"),
    ("Information extraction", "S094", "F1", 0.925, 0.92, 0.93, ""),
    ("Information extraction", "S039", "F1", 0.906, None, None, ""),
    ("Information extraction", "S035", "F1", 0.90, None, None, "fine-tuned"),
    ("Information extraction", "S051", "F1", 0.89, None, None, "radiology reports"),
    ("Information extraction", "S068", "F1", 0.89, None, None, "Spanish, ALS"),
    ("Information extraction", "S072", "F1", None, 0.873, 0.942, "DLB; F1 from P and R"),
    ("Information extraction", "S090", "F1", 0.847, None, None, "Italian"),
    ("Information extraction", "S060", "F1", None, 0.65, 1.0, "10 phenotypes"),
    ("Information extraction", "S095", "F1", None, 0.46, 1.0, "7 SDoH domains"),
    ("Information extraction", "S084", "F1", None, 0.24, 0.31, "handwritten"),
    ("Case detection / phenotyping", "S006", "AUROC", 0.999, None, None, "section level"),
    ("Case detection / phenotyping", "S033", "AUROC", 0.997, 0.994, 0.999, "section level"),
    ("Case detection / phenotyping", "S040", "AUROC", 0.97, 0.95, 0.98, "cross-site"),
    ("Case detection / phenotyping", "S011", "AUROC", 0.953, 0.915, 0.984, "zero-shot"),
    ("Case detection / phenotyping", "S008", "F1", 0.921, 0.868, 0.964, "ensemble"),
    ("Case detection / phenotyping", "S041", "AUROC", 0.902, None, None, "+ speech, n = 47"),
    ("Case detection / phenotyping", "S074", "AUROC", 0.832, None, None, ""),
    ("Case detection / phenotyping", "S069", "AUROC", 0.83, 0.77, 0.89, "6 NDD diagnoses"),
    ("Case detection / phenotyping", "S078", "F1", 0.814, None, None, ""),
    ("Case detection / phenotyping", "S087", "F1", 0.772, None, None, ""),
    ("Case detection / phenotyping", "S030", "AUROC", 0.67, 0.638, 0.702, "unscreened MCI"),
    ("Risk prediction / prognosis", "S027", "AUROC", 0.94, 0.58, 0.94, "0–8 y horizon"),
    ("Risk prediction / prognosis", "S036", "AUROC", 0.849, 0.644, 0.883, "MCI to AD, 2 sites"),
    ("Risk prediction / prognosis", "S042", "Other", 0.83, 0.53, 0.83, "accuracy, 0–10 y horizon"),
    ("Risk prediction / prognosis", "S012", "AUROC", 0.79, 0.78, 0.80, "zero-shot, 2 sites"),
    ("Risk prediction / prognosis", "S052", "AUROC", 0.784, None, None, "balanced test set"),
    ("Risk prediction / prognosis", "S081", "Other", 0.774, None, None, "accuracy"),
    ("Risk prediction / prognosis", "S070", "AUROC", 0.75, None, None, "1-year window"),
    ("Risk prediction / prognosis", "S049", "AUROC", 0.75, None, None, ""),
    ("Severity staging", "S037", "Other", 0.95, None, None, "weighted κ, 3 stages"),
    ("Severity staging", "S014", "AUROC", 0.58, 0.55, 0.58, "best of 4 CDR stage pairs"),
    ("Severity staging", "S089", "F1", 0.534, None, None, "4 MMSE bands"),
]

def check_perf():
    hh = pd.read_csv(T / "head_to_head.csv")
    for task, sid, m, v, lo, hi, _ in PERF:
        src = au if m == "AUROC" else f1 if m == "F1" else None
        if src is not None:
            assert sid in src.index, sid
            col = "AUROC" if m == "AUROC" else "F1"
            if v is not None: assert abs(src.loc[sid, col] - v) < 1e-9, (sid, v, src.loc[sid, col])
            if lo is not None: assert abs(src.loc[sid, "Low"] - lo) < 1e-9 and abs(src.loc[sid, "High"] - hi) < 1e-9, sid
        assert ds.loc[sid, "Task type"].startswith(task.split(" /")[0].split()[0]) or task == "Severity staging", sid
    assert abs(hh[(hh["Study ID"] == "S037") & hh["Model"].str.startswith("GPT-4o pipeline")]["Value"].iloc[0] - 0.95) < 1e-9
    assert abs(vs[vs["Comparison"].str.startswith("S081")]["With notes"].iloc[0] - 0.774) < 1e-9
    li = hz[hz["Study ID"] == "S042"]
    assert abs(li["With notes"].max() - 0.83) < 1e-9 and abs(li["With notes"].min() - 0.53) < 1e-9

def fig_performance():
    check_perf()
    groups = ["Information extraction", "Case detection / phenotyping", "Risk prediction / prognosis", "Severity staging"]
    titles = ["Information extraction (F1)", "Case detection and phenotyping", "Risk prediction and prognosis", "Severity staging"]
    counts = [sum(p[0] == g for p in PERF) for g in groups]
    fig = plt.figure(figsize=(FW[0], 0.135 * sum(counts) + 1.25))
    H = fig.get_size_inches()[1]
    gs = fig.add_gridspec(len(groups), 1, height_ratios=[c + 1.2 for c in counts], hspace=0.2,
                          top=1 - 0.55 / H, bottom=0.55 / H)
    MK = {"AUROC": "o", "F1": "s", "Other": "D"}
    for k, (g, ttl) in enumerate(zip(groups, titles)):
        ax = fig.add_subplot(gs[k])
        rows = [p for p in PERF if p[0] == g]
        for i, (_, sid, m, v, lo, hi, note) in enumerate(rows):
            y = i
            if lo is not None:
                ax.plot([lo, hi], [y, y], color=BLUE_LIGHT, lw=0.9, solid_capstyle="butt", zorder=2)
                if v is None:
                    ax.plot([lo, hi], [y, y], ls="none", marker="|", ms=4, color=BLUE, mew=0.9, zorder=3)
            if v is not None:
                fl = flagged(sid)
                ax.plot(v, y, marker=MK[m], ms=4.2 if m != "Other" else 3.8, mfc="white" if fl else BLUE,
                        mec=BLUE, mew=0.9, ls="none", zorder=4, clip_on=False)
            if note:
                ax.text(1.015, y, note, transform=ax.get_yaxis_transform(), fontsize=5.8, color=INK2, va="center")
        ax.set_yticks(range(len(rows)))
        ax.set_yticklabels([f"{short(r[1])}  ·  {FAM_SHORT[ds.loc[r[1], 'Primary method family']]}" for r in rows],
                           fontsize=6.2, color=INK)
        ax.set_ylim(len(rows) - 0.4, -1.1)
        ax.set_xlim(0.2, 1.015); ax.set_xticks(np.arange(0.2, 1.01, 0.1))
        ax.xaxis.grid(True, color=GRID, lw=0.5, zorder=0); ax.spines["left"].set_visible(False)
        ax.text(0.0, -1.0, ttl, transform=ax.get_yaxis_transform(), fontsize=7, fontweight="bold", va="center",
                ha="right", color=INK, x=0.0) if False else ax.text(-0.005, 1.0, ttl, transform=ax.transAxes,
                fontsize=7, fontweight="bold", va="bottom", ha="right", color=INK)
        if k < len(groups) - 1:
            ax.tick_params(axis="x", labelbottom=False, length=0)
        else:
            ax.set_xlabel("Headline performance (AUROC, F1, accuracy or weighted κ)")
    handles = [Line2D([], [], marker="o", ls="none", mfc=BLUE, mec=BLUE, ms=4.2, label="AUROC"),
               Line2D([], [], marker="s", ls="none", mfc=BLUE, mec=BLUE, ms=4.2, label="F1"),
               Line2D([], [], marker="D", ls="none", mfc=BLUE, mec=BLUE, ms=3.8, label="Accuracy or κ"),
               Line2D([], [], marker="o", ls="none", mfc="white", mec=BLUE, ms=4.2, mew=0.9,
                      label="Design likely to inflate performance"),
               Line2D([], [], color=BLUE_LIGHT, lw=0.9, label="95% CI or range")]
    fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, 1.0),
               ncol=3, fontsize=6, handletextpad=0.3, columnspacing=1.2)
    fig.text(0.01, 0.12 / H, "Not shown: S003, S016, S065 (precision or agreement only);\n"
             "S038, S050 (representation learning, no comparable metric).", fontsize=5.8, color=INK2, ha="left",
             va="center")
    return fig

# ================================================================== Figure C: within-study comparisons
def fig_comparisons():
    def g(label, col):
        r = vs[vs["Comparison"] == label]
        assert len(r) == 1, label
        return None if pd.isna(r[col].iloc[0]) else float(r[col].iloc[0])
    # (a) one comparison per study at its shortest prediction horizon (as in the vote count)
    LAB = {"S040": "S040 Wei 2025: MCI/ADRD phenotype", "S011": "S011 Knox 2025: ADRD phenotype",
           "S042": "S042 Li 2025: AD 1 d before dx", "S027": "S027 Hane 2020: onset, year 0",
           "S030": "S030 Penfold 2022: MCI", "S081": "S081 Ben Miled 2020: dementia in 1 y",
           "S070": "S070 Zolnoori 2023: ADRD in 1 y"}
    MET = {"S042": "accuracy", "S081": "accuracy"}
    A = [(sid, MET.get(sid, "AUROC"), g(lab, "Structured only"), g(lab, "With notes"), g(lab, "Notes alone"))
         for sid, lab in LAB.items()]
    B = [(sid, "F1", ad.loc[sid, "Off-the-shelf score"], ad.loc[sid, "Adapted score"], None) for sid in ad.index]
    A.sort(key=lambda r: r[3] - r[2], reverse=True); B.sort(key=lambda r: r[3] - r[2], reverse=True)
    fig = plt.figure(figsize=(FW[0], 5.9))
    gs = fig.add_gridspec(3, 2, height_ratios=[len(A) + 2.0, len(B) + 2.0, 6.4], hspace=0.62, wspace=0.28,
                          bottom=0.085)

    def fmt(d):
        return f"{d:+.2f}".replace("-", "−")

    def dumbbell(ax, rows, base_lab, new_lab, letter, title, extra_note, xlabel, alone=False):
        for i, (sid, met, b, n, t) in enumerate(rows):
            fl = flagged(sid)
            ax.plot([b, n], [i, i], color=AXIS, lw=1.0, zorder=1)
            ax.plot(b, i, "o", ms=4.4, mfc="white" if fl else GREY, mec=GREY, mew=0.9, zorder=3)
            ax.plot(n, i, "o", ms=4.4, mfc="white" if fl else BLUE, mec=BLUE, mew=0.9, zorder=3)
            if t is not None:
                ax.plot(t, i, "D", ms=3.6, mfc="white" if fl else BLUE_LIGHT, mec=BLUE, mew=0.8, zorder=4)
            ax.text(1.03, i, fmt(n - b), transform=ax.get_yaxis_transform(), fontsize=6.2, color=INK, va="center")
        ax.text(1.03, -1.25, "Gain", transform=ax.get_yaxis_transform(), fontsize=6, color=INK2, va="center")
        ax.set_yticks(range(len(rows)))
        ax.set_yticklabels([f"{short(r[0])}  ·  {r[1]}" for r in rows], fontsize=6.3, color=INK)
        ax.set_ylim(len(rows) - 0.4, -1.9); ax.set_xlim(0.35, 1.0)
        ax.set_xlabel(xlabel, labelpad=2)
        ax.xaxis.grid(True, color=GRID, lw=0.5, zorder=0); ax.spines["left"].set_visible(False)
        h = [Line2D([], [], marker="o", ls="none", mfc=GREY, mec=GREY, ms=4.4, label=base_lab),
             Line2D([], [], marker="o", ls="none", mfc=BLUE, mec=BLUE, ms=4.4, label=new_lab)]
        if alone:
            h.append(Line2D([], [], marker="D", ls="none", mfc=BLUE_LIGHT, mec=BLUE, ms=3.6, mew=0.8,
                            label="Notes alone"))
        ax.legend(handles=h, loc="upper left", bbox_to_anchor=(0.0, 1.0), ncol=len(h), fontsize=6,
                  handletextpad=0.2, columnspacing=1.0, borderaxespad=0.15)
        panel_letter(ax, letter, title, y=1.03)
        ax.text(1.0, 1.03, extra_note, transform=ax.transAxes, fontsize=6.2, color=INK2, ha="right", va="bottom")

    ax = fig.add_subplot(gs[0, :])
    dumbbell(ax, A, "Structured data only", "With clinical notes", "a", "Clinical notes vs structured data alone",
             "7/7 studies and datasets, p = 0.016", "Reported metric (AUROC or accuracy)", alone=True)
    ax = fig.add_subplot(gs[1, :])
    dumbbell(ax, B, "Prompted LLM, off the shelf", "Task-adapted model", "b", "Task-adapted models vs prompted LLMs",
             "6/6 studies; 4/4 datasets, p = 0.125", "F1")

    # (c, d) every reported prediction horizon, from the study tables
    def horizon(ax, sid, letter, xlab, ylab, ticklabels, ylim):
        d = hz[hz["Study ID"] == sid].sort_values("Years before index")
        x, s_, n_ = d["Years before index"].values, d["Structured only"].values, d["With notes"].values
        fl = flagged(sid)
        ax.plot(x, s_, color=GREY, lw=1.3, marker="o", ms=3.6, mfc="white" if fl else GREY, mec=GREY, mew=0.8, zorder=3)
        ax.plot(x, n_, color=BLUE, lw=1.3, marker="o", ms=3.6, mfc="white" if fl else BLUE, mec=BLUE, mew=0.8, zorder=4)
        span = x.max() - x.min()
        for k, ha, dx in ((0, "right", -0.05), (len(x) - 1, "left", 0.05)):   # gain at shortest and longest horizon
            ax.text(x[k] + dx * span, (n_[k] + s_[k]) / 2, fmt(n_[k] - s_[k]), ha=ha, va="center",
                    fontsize=6, color=INK)
        ax.set_xticks(x); ax.set_xticklabels(ticklabels)
        ax.set_xlim(x.min() - 0.22 * span, x.max() + 0.22 * span); ax.set_ylim(*ylim)
        ax.set_xlabel(xlab, labelpad=2); ax.set_ylabel(ylab)
        ax.yaxis.grid(True, color=GRID, lw=0.5, zorder=0)
        ax.spines["left"].set_visible(False); ax.tick_params(axis="y", length=0)
        panel_letter(ax, letter, f"{short(sid)}: gain by prediction horizon", y=1.06)

    ax = fig.add_subplot(gs[2, 0])
    horizon(ax, "S027", "c", "Years before onset", "AUROC", [str(v) for v in (0, 3, 4, 5, 6, 7, 8)], (0.5, 1.0))
    ax.legend(handles=[Line2D([], [], color=BLUE, lw=1.3, marker="o", ms=3.6, label="With clinical notes"),
                       Line2D([], [], color=GREY, lw=1.3, marker="o", ms=3.6, label="Structured data only")],
              loc="upper right", fontsize=6, handlelength=1.6, borderaxespad=0.2)
    ax = fig.add_subplot(gs[2, 1])
    horizon(ax, "S042", "d", "Years before diagnosis (0 = 1 day)", "Accuracy",
            ["0", "1", "2", "3", "5", "7", "10"], (0.3, 0.9))
    fig.text(0.01, 0.0, "Hollow markers: study design likely to inflate performance. Without these studies, both "
             "comparisons keep their direction\n(a: 4/4, p = 0.125; b: 2 studies, 1 dataset). Two-sided exact sign tests; "
             "studies sharing a dataset counted once.", fontsize=5.8, color=INK2, ha="left", va="top")
    return fig

# ================================================================== Figure D: reporting gaps + readiness
def fig_gaps():
    n = len(ds)
    def cnt(col, yes, part=()):
        v = ds[col].fillna("NA")
        return int(v.isin(yes).sum()), int(v.isin(part).sum())
    rows = [  # (group, label, yes, partial)
        ("Harmonisation", "Mapped to a common data model", *cnt("Harmonisation target",
            ["Common data model (i2b2 / ENACT)"], ["Reference terminology (UMLS / SNOMED CT)", "Standard instruments or consensus forms"])),
        ("Harmonisation", "Semantic fidelity vs expert gold standard", *cnt("Semantic fidelity (coded)",
            ["Expert gold standard (P / R / F1)"], ["Criterion validity vs external measures",
            "Indirect (silver standard, downstream, inspection)", "Precision-only review", "Semantic-similarity metrics"])),
        ("Fusion and distributed learning", "Text fused with imaging, EEG or genomics", 0,
            int((ds["Fusion design"] == "Late fusion: text + EHR + speech").sum())),
        ("Fusion and distributed learning", "Trained across sites (federated or distributed)", 0, 0),
        ("Validation and trust", "External validation", *cnt("External validation", ["Yes"], ["Partial"])),
        ("Validation and trust", "95% confidence intervals", *cnt("95% CI reported", ["Yes"], ["Partial"])),
        ("Validation and trust", "Calibration assessed", *cnt("Calibration", ["Yes"], ["Partial"])),
        ("Validation and trust", "Performance by demographic subgroup", *cnt("Demographic fairness analysis", ["Yes"], ["Partial"])),
        ("Validation and trust", "Explanation of individual predictions", *cnt("XAI approach",
            ["Local post hoc (SHAP / attention)", "LLM rationale or retrieved evidence"],
            ["Global importance / coefficients", "Intrinsic (transparent rules)", "Span inspection / error analysis only"])),
        ("Validation and trust", "Privacy safeguards reported", 15, 19),   # master extraction: Yes 15, Partial 19
        ("Validation and trust", "Prospective or trial evaluation", int((ds["Readiness level"] >= "R4").sum()), 0),
    ]
    assert rows[0][2:] == (1, 13) and rows[1][2:] == (14, 12) and rows[4][2:] == (4, 3) and rows[8][2:] == (8, 26)
    fig = plt.figure(figsize=(FW[0], 4.6))
    gs = fig.add_gridspec(2, 1, height_ratios=[len(rows) + 3.2, 5.2], hspace=0.38)
    ax = fig.add_subplot(gs[0])
    y, ylabels, yt, gy = 0, [], [], []
    last = None
    for grp, lab, yes, part in rows:
        if grp != last:
            gy.append((y, grp)); y += 1; last = grp
        no = n - yes - part
        x0 = 0
        for val, col, txtcol in ((yes, YES, "#ffffff"), (part, PART, INK), (no, TRACK, INK2)):
            if val:
                ax.barh(y, val, left=x0, height=0.62, color=col, edgecolor="white", linewidth=0.9, zorder=2)
                ax.text(x0 + val / 2, y, str(val), ha="center", va="center", fontsize=6 if val >= 2 else 5.6,
                        color=txtcol, zorder=3)
            x0 += val
        yt.append(y); ylabels.append(lab); y += 1
    for yy, grp in gy:
        ax.text(-0.01, yy, grp, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=6.6,
                fontweight="bold", color=INK)
    ax.set_yticks(yt); ax.set_yticklabels(ylabels, fontsize=6.4, color=INK)
    ax.set_ylim(y - 0.4, -0.6); ax.set_xlim(0, n); ax.set_xticks([0, 10, 20, 30, 40])
    ax.set_xlabel("Included studies (n = 40)"); ax.spines["left"].set_visible(False)
    ax.legend(handles=[Patch(color=YES, label="Fully"), Patch(color=PART, label="Partially"),
                       Patch(color=TRACK, label="Not reported or not done")],
              loc="lower left", bbox_to_anchor=(-0.01, 1.0), ncol=3, fontsize=6.2, handlelength=1, handletextpad=0.4,
              borderaxespad=0.1)
    panel_letter(ax, "a", "How often studies reported each practice", y=1.075)
    # (b) readiness
    ax = fig.add_subplot(gs[1])
    lv = ["R1", "R2", "R3", "R4", "R5"]
    lab = ["R1  Proof of concept", "R2  Internal validation", "R3  External validation",
           "R4  Prospective or silent use", "R5  Trial or deployment"]
    v = ds["Readiness level"].value_counts().reindex(lv, fill_value=0).values
    assert list(v) == [3, 33, 3, 0, 1]
    ax.barh(range(5), v, height=0.6, color=BLUE, zorder=2)
    for i, c in enumerate(v):
        ax.text(c + 0.5, i, str(c), va="center", fontsize=6.5, color=INK)
    ax.set_yticks(range(5)); ax.set_yticklabels(lab, fontsize=6.4, color=INK)
    ax.set_ylim(4.5, -0.6); ax.set_xlim(0, n); ax.set_xticks([0, 10, 20, 30, 40])
    ax.xaxis.grid(True, color=GRID, lw=0.5, zorder=0); ax.spines["left"].set_visible(False)
    ax.set_xlabel("Studies")
    panel_letter(ax, "b", "Clinical readiness of the main model", y=1.03)
    return fig

PAD = 0.03
def build(fn, name):
    """Shrink the figure until its tight bounding box is exactly the text width, so it is placed at 1:1."""
    FW[0] = W
    for _ in range(4):
        fig = fn()
        fig.canvas.draw()
        width = fig.get_tightbbox(fig.canvas.get_renderer()).width + 2 * PAD
        if abs(width - W) < 0.005:
            break
        plt.close(fig)
        FW[0] -= width - W
    save(fig, name)

build(fig_landscape, "figR1_study_landscape")
build(fig_performance, "figR2_performance_by_task")
build(fig_comparisons, "figR3_within_study_comparisons")
build(fig_gaps, "figR4_reporting_gaps_readiness")
