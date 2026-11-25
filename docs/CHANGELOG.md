# Changelog

Dated record of decisions and changes to data, code and outputs. Newest first. Use ISO dates (YYYY-MM-DD).

## 2026-11-25 — Synthesis, verification against full texts, repository set-up

**Repository**
- Created this repository structure; mirrored all 13 workbook sheets as CSV; made the synthesis code run with
  repository-relative paths (outputs reproduced byte-identical).

**Synthesis outputs added**
- Figures 1–13 (selection, methods, performance, RQ1–RQ4), Figures 14–15 (geography), Figures 16–17 (NDD coverage
  and gaps). Tables and figures written as CSV / PNG.

**Verification against the 40 included-study PDFs**
- Mapped PDFs to studies by paper title (one-to-one; 21 file names differ from the workbook *Source PDF* column).
- Located all 121 plotted values in context. Corrections:
  - S036 Mao et al.: F1 range across sites and windows is 0.27–0.68 (was 0.44–0.68; WCM 6-month F1 = 0.269). Fig. 7.
  - S040 Wei et al.: strict cross-site AUROC is 0.95–0.98 (was 0.92–0.98; 0.92 is pooled training tested on BIDMC). Fig. 7.
  - S094 Shen et al.: Fig. 5 now shows physical activity and diet as separate tasks with each task's own values;
    diet best classic ML = random forest 0.86 added.
  - Fig. 10b modality counts recomputed from the workbook (were typed by hand): coded data 8, demographics 9,
    standardised assessments 4, labs / vitals 2.
  - S090 Crema et al.: ChatGPT-3.5 exact match is 68.9% (workbook says 69.9%; not plotted). **To fix in the workbook.**
- Paper-internal inconsistencies, handled as noted: S027 abstract AUC 0.85 vs table 0.84 (table used);
  S035 zero-shot F1 printed as 0.63 and 0.68 for one configuration (plotted as a range).
- Not verifiable: secondary reports S053 and S055 (PDFs not supplied). Two of the four "external validation"
  studies (S054, S081) rely on them.

## 2026-11-17 — Scope decision (from workbook Legend)
- Original protocol reaffirmed: only clinician-written free text from routine care (D1, D2) is eligible.
- Re-review of full-text exclusions restored S094 and S095; S054 restored and moved to extraction.
