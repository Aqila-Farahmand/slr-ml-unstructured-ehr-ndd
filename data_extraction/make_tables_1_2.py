# python make_tables_1_2.py ROWS_T1 ROWS_T2   (7 7 fits sn-jnl single column at \footnotesize)
# Table 1 (baseline characteristics) and Table 2 (data, methods, harmonization, evaluation, readiness)

D = r"\footnotemark[2]"
GROUPS = ["Information extraction", "Case detection and phenotyping", "Severity staging and score estimation",
          "Risk prediction and prognosis", "Representation learning and subtyping"]
# ---- Table 1: Study, Country, Design, Setting, Sample size, Age, Female %, Non-White %, Cognitive status, Comorbidities
T1 = {
"Information extraction": [
 ("Zhou et al.\\ 2019 (S003)","USA","Retrospective case--control","Mayo Clinic primary care, MN","520 patients (64,672 notes)","82.3 (9.5) AD; 81.1 (7.8) controls",f"50.6{D}",f"2.1{D}","AD 260; controls 260","NR"),
 ("Langnickel et al.\\ 2021 (S076)","Germany","Retrospective NLP development","Memory clinic, University Hospital Bonn","4,834 patients (200 test reports)","68 (12)","NR","NR","Memory-clinic patients (AD, MCI, other dementias)","NR"),
 ("Shen et al.\\ 2022 (S094)","USA","Retrospective NLP development","University of Minnesota data repository","12,972 sentences (patients NR)","NR","NR","NR","Patients with AD","NR"),
 ("Chen et al.\\ 2023 (S039)","USA","Retrospective cohort","UF Health data repository, FL","48,912 patients (681 annotated notes)","66.4 (22.4) without, 73.9 (13.4) with severity data",f"52.9{D}",f"32.6{D}","AD/ADRD; severity normal 3,079, mild 2,009, moderate 1,774, severe 3,143","Anxiety 40.7\\%, CVD 48.3\\% (with severity data)"),
 ("Oh et al.\\ 2023 (S060)","USA","Retrospective NLP development","WashU / BJC HealthCare, MO","2,680 patients (100 annotated notes)","Median 79.1 (IQR 73.6--84.5)","61.3",f"17.5{D}","Patients with AD","Hypertension, depression (extraction targets)"),
 ("Segura et al.\\ 2023 (S068)","Spain","Retrospective multicentre cohort","SESCAM network, 5 hospitals","250 patients","64.7 (12.7) at diagnosis","38.4","NR","ALS: spinal 159, bulbar 91","Hypertension 44.0\\%; dyslipidaemia 20.8\\%"),
 ("Pasceri et al.\\ 2023 (S084)","Italy","Retrospective methods development","Neurogenetic centre, Calabria","100 records (243 pages)","NR","59.5 (archive)","NR","Patients with AD","NR"),
 ("Wu et al.\\ 2023 (S095)","USA","Retrospective NLP development","Michigan Medicine, ED and inpatient","231 patients (1,000 notes)","NR","NR","NR","Patients with ADRD","NR"),
 ("Sivarajkumar et al.\\ 2024 (S054)","USA","Retrospective NLP development","UPMC, PA","482 patients (570 annotated documents)","84.7","64.1",f"10.8{D}","Patients with AD","NR"),
 ("Ryvicker et al.\\ 2024 (S065)","USA","Retrospective cohort","VNS Health home care, NY","24,874 patients","76.6 (11.7)","65.2",f"33.6{D}","No ADRD at baseline; 8,901 incident ADRD","Anxiety 19.6\\%; depression or apathy 10.1\\% (NLP-derived)"),
 ("Crema et al.\\ 2024 (S090)","Italy","Multicentre system development","15 IRCCS research hospitals","$\\sim$20,500 QA examples (patients NR)","NR","NR","NR","Memory-clinic patients (dementia spectrum)","NR"),
 ("Wang KY et al.\\ 2025 (S016)","USA","Retrospective cohort","Mass General Brigham, MA","7,419 patients","80.1 (7.3)","60",f"9{D}","Older adults with MDS or OASIS cognitive assessments","NR"),
 ("Vithanage et al.\\ 2025 (S035)","Australia","Retrospective experimental NLP study","40 aged-care facilities, NSW","5,850 labelled notes (residents NR)","NR","NR","NR","Aged-care residents (agitation in dementia; malnutrition)","NR"),
 ("Mayers et al.\\ 2025 (S051)","UK","Retrospective NLP development","SLaM CRIS, London","4,007 radiology reports","NR","NR","NR","Brain-imaging reports in ADRD care","NR"),
 ("Heybe et al.\\ 2025 (S072)","UK","Retrospective cross-sectional","SLaM CRIS, London","14,329 patients","80.5 (8.6) at first referral","63.4","27.8","DLB 617; AD 13,712","NR"),
 ("Zhang et al.\\ 2026 (S083)","Australia","Retrospective comparative evaluation","40 aged-care facilities, NSW","416 test records (residents NR)","NR","NR","NR","Aged-care residents with dementia (agitation)","NR"),
],
"Case detection and phenotyping": [
 ("Wang et al.\\ 2021 (S033)","USA","Retrospective diagnostic study","Mass General Brigham, MA","2,166 patients (6,950 note sections)","76.0 (13.3) dev.; 76.5 (10.2) test","53.1 dev.; 53.3 test","NR","Cognitive decline in 29.4\\% (dev.) and 3.5\\% (test) of sections","NR"),
 ("Penfold et al.\\ 2022 (S030)","USA","Retrospective diagnostic prediction","Kaiser Permanente Washington","3,864 patients","NR (47.3\\% aged ${\\geq}$85 in ACT)",f"61.4{D}",f"10.1{D}","MCI 29.8\\% in validation set","NR"),
 ("Liu et al.\\ 2023 (S078)","Australia","Retrospective diagnostic classification","Peninsula Health, Frankston, VIC","954 patients","NR","NR","NR","Dementia 245 vs normal cognition 196 (binary set)","NR"),
 ("Maclagan et al.\\ 2023 (S087)","Canada","Retrospective cohort","EMRPC primary care, Ontario","44,674 patients","80.3 (6.7) dementia; 74.6 (7.0) no dementia",f"55.4{D}","NR","Dementia 526; no dementia 44,148","Hypertension 53.8\\% vs 41.8\\%; ${\\geq}$5 comorbidities 11.6\\% vs 7.8\\%"),
 ("Du et al.\\ 2024 (S008)","USA","Retrospective diagnostic model development","Mass General Brigham, MA","2,166 patients (6,945 note sections)","76.0 (13.3) dev.; 76.5 (10.2) test","53.1 dev.; 53.3 test","NR","Cognitive decline in 29.4\\% (dev.) and 3.5\\% (test) of sections","NR"),
 ("Guan et al.\\ 2025 (S006)","USA","Retrospective model development","Mass General Brigham, MA","2,166 patients (6,945 note sections)","76.0 (13.3) dev.; 76.5 (10.2) test","53.1 dev.; 53.3 test","NR","Cognitive decline in 29.4\\% (dev.) and 3.5\\% (test) of sections","NR"),
 ("Knox et al.\\ 2025 (S011)","USA","Retrospective cross-sectional","MUSC, Charleston, SC","1,576 patients","75.7 (7.8)","54.7",f"31.0{D}","ADRD 784; non-ADRD 792","NR"),
 ("Wei et al.\\ 2025 (S040)","USA","Retrospective cohort","MGH and BIDMC, Boston, MA","3,626 patients (5,612 visits)","67.6 (16.7)","53",f"29.5{D}","MCI or ADRD 1,106 (30.5\\%)","NR"),
 ("Zolnoori et al.\\ 2025 (S041)","USA","Cross-sectional","VNS Health home care, NY","47 patients","NR (all ${>}$60)","51.1",f"70.2{D}","Cognitive decline 19; none 28","Anxiety 46.8\\%; incontinence 27.7\\%"),
 ("Cheng et al.\\ 2025 (S069)","USA","Retrospective cross-sectional","MGH memory clinic, Boston, MA","1,712 patients","77.5 (8.3)","49.4",f"23.1{D}","AD 1,117; FTD 195; DLB 143; VCI 115; PPA 89; PD 53","NR"),
 ("Shao et al.\\ 2026 (S074)","USA","Retrospective case--control","US Veterans Health Administration","1,200 labelled patients (100,000 pre-training)","NR","NR","NR","ADRD 149 of 1,200","NR"),
],
"Severity staging and score estimation": [
 ("Leng et al.\\ 2025 (S037)","USA","Retrospective diagnostic accuracy","Mass General Brigham, MA","814 patients (165,926 notes)","76.9 (7.5)","59.2",f"6.9{D}","CU 528; MCI 62; dementia 224","NR"),
 ("Idnay, Zhang et al.\\ 2025 (S089)","USA","Retrospective cross-sectional","Columbia University memory clinic, NY","1,000 patients (1,654 notes)","76.4 (8.9)","54.7",f"45.3{D}","AD and MCI (mean MMSE 20)","NR"),
 ("Zhang et al.\\ 2026 (S014)","Taiwan\\footnotemark[3]","Retrospective model development","Not stated","698 patients","NR","NR","NR","CDR 0.5, 1, 2 and 3","NR"),
],
"Risk prediction and prognosis": [
 ("Fouladvand et al.\\ 2019 (S049)","USA","Retrospective cohort","Mayo Clinic Study of Aging, MN","3,265 patients","NR","NR","NR","Incident MCI 558; cognitively unimpaired 2,707","NR"),
 ("Hane et al.\\ 2020 (S027)","USA","Retrospective matched case--control","OptumLabs claims and EHR (national)","2.18 million patients (year 0)","74.3 (10.5) training; 62.3 (11.3) test","61.3 (training)","NR","Incident ADRD: 20\\% of training, 4.2--11.0\\% of test sets","NR"),
 ("Ben Miled et al.\\ 2020 (S081)","USA","Retrospective matched case--control","INPC, Indiana (20+ institutions)","13,717 patients (1-year horizon)","NR",f"66{D} cases; 64{D} controls",f"37{D} cases; 34{D} controls","Dementia 2,159; controls 11,558","NR"),
 ("Mao et al.\\ 2023 (S036)","USA","Retrospective cohort","Northwestern and Weill Cornell","6,220 MCI patients","76.8 (9.0) converters; 71.6 (15.8) non-converters (NMEDW)",f"52.3{D} at NMEDW",f"27.1{D} at NMEDW","MCI to AD: 396 of 3,657 (NMEDW), 548 of 2,563 (WCM)","NR"),
 ("Zolnoori et al.\\ 2023 (S070)","USA","Retrospective cohort","VNS Health home care, NY","24,874 patients","76.6 (11.7)","65.2",f"33.6{D}","Incident ADRD 8,901; none 15,973","Anxiety 19.6\\%; depression or apathy 11.4\\% (NLP-derived)"),
 ("Li et al.\\ 2024 (S052)","USA","Retrospective matched case--control","INPC, Indiana (19 hospitals)","9,592 patients","74.4 cases; 72.8 controls","63 cases; 64 controls","33 cases; 30 controls","Dementia 4,796; controls 4,796","NR"),
 ("McCoy and Perlis 2025 (S012)","USA","Retrospective cohort","Mass General Brigham, 2 hospitals","9,872 patients","83 (9)",f"55.5{D}",f"17{D}","Hospitalised patients with dementia","Charlson index reported"),
 ("Li et al.\\ 2025 (S042)","USA","Retrospective matched case--control","US Veterans Health Administration","82,179 patients (evaluation 4,627)","79.0 (8.4) cases; 78.6 (8.6) controls",f"1.6{D}",f"19.9{D}","AD 17,488; controls 64,691","NR"),
],
"Representation learning and subtyping": [
 ("Landi et al.\\ 2020 (S050)","USA","Retrospective cohort","Mount Sinai Health System, NY","1.6 million patients","48.3 (23.8), whole cohort","NR","NR","Disease cohorts including AD and PD","NR"),
 ("Gan et al.\\ 2025 (S038)","USA","Methods development with retrospective validation","VA (national); MGB; UPMC","12.6 million (VA); AD cohort 38,267","82 (AD cohort)","64.7 (AD cohort)",f"9.7{D}","AD cohort; two subtypes identified","NR"),
],
}
# ---- Table 2: Study, Outcome, Text source, ML method, Harmonisation, Validation, Performance, XAI, Bias/privacy, Readiness
T2 = {
"Information extraction": [
 ("Zhou et al.\\ 2019 (S003)","Lifestyle exposures and interventions","Clinical notes (EN)","MetaMap + UMLS dictionaries (rule)","UMLS CUIs","Manual review, 50 documents","Precision 0.74","Transparent rules","Not assessed / IRB","R1"),
 ("Langnickel et al.\\ 2021 (S076)","Diagnoses, symptoms, CERAD scores","Reports and letters (DE)","UIMA Ruta rules + NegEx (rule)","UMLS-linked terminology","Held-out annotated test sets (100 + 100)","F1 0.969 (diagnoses); 0.45--0.99","Transparent rules","Not assessed / anonymised; synthetic samples released","R2"),
 ("Shen et al.\\ 2022 (S094)","Physical activity and diet","Mixed notes (EN)","UMLS BERT, Bio-clinical BERT (encoder)","UMLS (term retrieval)","Weak-label training; hand-annotated gold standard","wF1 0.92 (activity), 0.93 (diet)","Error analysis","Not assessed / IRB","R2"),
 ("Chen et al.\\ 2023 (S039)","Cognitive test scores and severity","Mixed notes (EN)","Regex rule engine (rule)","Unified severity scale (MMSE, MoCA, CDR)","Double-annotated gold standard; 4:1 split","Micro-F1 0.906","Transparent rules","Gaps in score recording by race and payer / IRB","R2"),
 ("Oh et al.\\ 2023 (S060)","Ten AD phenotypes","Progress notes (EN)","Linguamatics I2E rules (rule)","Local phenotype schema","100 double-annotated notes","F1 0.65--1.00","Transparent rules","Not assessed / IRB; internal server","R2"),
 ("Segura et al.\\ 2023 (S068)","ALS symptoms, interventions, timeline","Mixed, ED and primary-care notes (ES)","EHRead NLP pipeline (rule)","SNOMED CT","Physician gold-standard annotation","F1 0.89","None","Not assessed / de-identified; ethics approval","R2"),
 ("Pasceri et al.\\ 2023 (S084)","AD symptoms","Handwritten records via HTR (IT)","BiLSTM-CRF (DL)","Local expression lists","Random 70/30 split, 3 runs","F1 0.24--0.31","Tagged-span visualisation","Not assessed / ethics approval","R1"),
 ("Wu et al.\\ 2023 (S095)","Social determinants (7 domains)","Social-work and ED notes (EN)","$n$-gram rules vs NN, lasso (rule)","Local lexicon","Patient-disjoint 700/300 split","F1 0.46--1.00","Transparent rules; lasso terms","Not assessed / NR","R2"),
 ("Sivarajkumar et al.\\ 2024 (S054)","Sleep concepts (7)","Discharge, progress, specialist notes (EN)","nlp4sleep rules vs LLaMA 2, classic ML (rule)","UMLS; i2b2/ENACT CDM (S053)","70/30 hold-out; external sites (S053)","wF1 0.91--1.00","Transparent rules","Not assessed / IRB; de-identified; local LLM","R3\\footnotemark[3]"),
 ("Ryvicker et al.\\ 2024 (S065)","ADRD risk constructs; association with onset","Home-care nursing notes (EN) + OASIS","NimbleMiner lexicon + Cox model (rule)","UMLS and SNOMED CT seeds","Precision review, 30 notes per construct","Precision 0.945","Transparent lexicon; hazard ratios","Not assessed / IRB; CMS data use agreement","R2"),
 ("Crema et al.\\ 2024 (S090)","eCRF variables","Memory-clinic reports (IT)","BioBIT extractive QA (encoder)","Consensus eCRF (REDCap)","Random example-level split","F1 0.847","Error analysis","Not assessed / local VMs; GDPR; no external APIs","R2"),
 ("Wang KY et al.\\ 2025 (S016)","Cognitive test scores (MoCA, MMSE)","Clinical notes (EN)","Regex score extractor (rule)","Linked to MDS and OASIS instruments","Chart review; criterion validity vs MDS, OASIS","Accuracy 0.97 (MoCA)","Transparent rules","Who has scores (standardised differences) / IRB; CMS agreement","R2"),
 ("Vithanage et al.\\ 2025 (S035)","Agitation and malnutrition entities","Nursing notes (EN)","Llama 3.1-8B, few-shot + LoRA (LLM)","Local entity schema","Random 80/10/10 split, 3 repeats","F1 0.90","None","Not assessed / de-identified; local LLM","R2"),
 ("Mayers et al.\\ 2025 (S051)","Brain atrophy and volumetric findings","Radiology reports (EN)","spaCy transformer span categoriser (encoder)","Local span schema","80/20 hold-out; 5-fold CV","F1 0.89","Span inspection","Not assessed / REC; de-identified","R2"),
 ("Heybe et al.\\ 2025 (S072)","DLB core features","Mental-health records (EN)","GATE keywords + ML classifiers (rule)","ICD-10 diagnosis groups","Gold standard, 100 unseen documents per app","P 0.83--0.91; R 0.84--1.00","Keyword-anchored concepts","Not assessed / anonymised CRIS; REC","R2"),
 ("Zhang et al.\\ 2026 (S083)","Agitation symptoms and triggers","Nursing notes (EN)","Llama 3.1-8B + RAG (LLM)","Local entity schema (JSON)","Held-out gold standard, 208 per task","F1 0.946","Retrieved evidence; faithfulness scoring","Not assessed / HREC; local LLM","R2"),
],
"Case detection and phenotyping": [
 ("Wang et al.\\ 2021 (S033)","Cognitive decline in note sections","Mixed notes (EN)","Hierarchical attention CNN-RNN (DL)","None","5-fold CV; independent random test set","AUROC 0.997 (0.994--0.999)","Attention weights","Not assessed / IRB","R2"),
 ("Penfold et al.\\ 2022 (S030)","MCI diagnosis","All note types (EN) + demographics","pyTAKES concepts + LASSO (ML)","Local concept dictionary","Split sample (40\\% held out)","AUROC 0.670 (0.638--0.702)","LASSO coefficients","Not assessed / IRB; HIPAA waiver","R2"),
 ("Liu et al.\\ 2023 (S078)","Dementia vs normal cognition","Inpatient notes (EN)","Clinical\\-BioBERT (encoder)","UMLS concept filter (baseline)","10-fold CV, 10 runs","F1 0.814","None (t-SNE only)","Not assessed / NR","R2"),
 ("Maclagan et al.\\ 2023 (S087)","Dementia in primary care","GP notes and letters (EN)","Lexicon + LASSO (ML)","Local lexicon","5-fold CV","F1 0.772","Performance by feature theme","Not assessed / ICES; PHIPA","R2"),
 ("Du et al.\\ 2024 (S008)","Cognitive decline in note sections","Mixed notes (EN)","GPT-4 + DNN + XGBoost ensemble (LLM)","None","Independent random test set; bootstrap CIs","F1 0.921 (0.868--0.964)","LLM keywords; attention; gain","Not assessed / HIPAA-compliant cloud; IRB","R2"),
 ("Guan et al.\\ 2025 (S006)","Cognitive decline in note sections","Mixed notes (EN)","GatorTron fine-tuned, CD-Tron (encoder)","None","Independent random test set; 5 runs","F1 0.929; AUROC 0.999","SHAP (local and global)","Not assessed / IRB; de-identified","R2"),
 ("Knox et al.\\ 2025 (S011)","ADRD (patient level)","Progress and telephone notes (EN)","Me-LLaMA 13B zero-shot (LLM)","ICD-10 for labels","Clinician gold standard, 164 patients; bootstrap CIs","AUROC 0.953 (0.915--0.984)","None","Not assessed / de-identified; IRB exempt","R2"),
 ("Wei et al.\\ 2025 (S040)","MCI or ADRD at visit","Outpatient notes (EN) + ICD + medications","TF-IDF + L1 logistic regression (ML)","ICD groups (structured inputs)","Nested 5-fold CV; cross-site (MGH, BIDMC)","AUROC 0.97; cross-site 0.95--0.98","LR coefficients","Strata by data availability / IRB","R3"),
 ("Zolnoori et al.\\ 2025 (S041)","Early cognitive decline","Nursing notes (EN) + visit speech + EHR","LR / SVM, late fusion (ML)","UMLS CUIs","Leave-one-out CV ($n$ = 47)","AUROC 0.902","Feature importance","Not assessed / IRB; consent","R2"),
 ("Cheng et al.\\ 2025 (S069)","Symptom domains; 6-way NDD diagnosis","Memory-clinic notes (EN)","BioBERT symptom models + L1 LR (encoder)","Local symptom schema","80/20 hold-out; 5-fold CV; MRI validation","AUROC 0.83 (0.77--0.89)","L1 coefficients by diagnosis","Not assessed / IRB; within MGB firewall","R2"),
 ("Shao et al.\\ 2026 (S074)","ADRD phenotype and risk","All note types (EN) + codes","Hybrid value-aware transformer (DL)","Local topic features","10-fold CV; risk-decile survival","AUROC 0.832","None","Not assessed / NR","R2"),
],
"Severity staging and score estimation": [
 ("Leng et al.\\ 2025 (S037)","CU / MCI / dementia stage; CDR","Mixed and memory-clinic notes (EN)","GPT-4o summarise-then-stage (LLM)","NACC UDS CDR template","Nested 10-fold CV; second dataset","Weighted $\\kappa$ 0.95","Rationales; confidence","Sex-stratified $\\kappa$ / private Azure; IRB","R2"),
 ("Idnay, Zhang et al.\\ 2025 (S089)","MMSE score","Memory-clinic notes (EN)","TF-IDF + XGBoost / MLP (ML)","None","Patient-level hold-out; 5-fold CV","RMSE 5.85; 4-class F1 0.534","Top $n$-grams; topics","Not assessed / IRB; names removed","R2"),
 ("Zhang et al.\\ 2026 (S014)","CDR stage (pairwise)","Longitudinal notes (language NR)","Chain-of-thought LLMs, Qwen and Phi-3 (LLM)","None","80/20 split per task","F1 0.53--0.56; AUROC 0.45--0.58","Reasoning traces","Not assessed / NR","R1"),
],
"Risk prediction and prognosis": [
 ("Fouladvand et al.\\ 2019 (S049)","Incident MCI","Notes (EN) + demographics + ADL","LSTM (DL)","Local variables","70/10/20 split","AUROC 0.75; F1 0.46","RF feature importance","Not assessed / NR","R2"),
 ("Hane et al.\\ 2020 (S027)","Incident ADRD, 0--8 years ahead","NLP-derived note terms (EN) + claims","LightGBM (ML)","ICD and CPT codes; term clusters","Separate training, validation, test sets","AUROC 0.94 (year 0) to 0.58 (year 8)","Gain-based importance","Not assessed / de-identified NLP output only","R2"),
 ("Ben Miled et al.\\ 2020 (S081)","Dementia 1 and 3 years ahead","All note types (EN) + Rx + Dx","Random forest (ML)","ICD codes; keyword clusters","5-fold CV; held-out cases; RCT (S055)","Accuracy 0.774 (1 year)","Feature importance","Not assessed / NR","R5\\footnotemark[3]"),
 ("Mao et al.\\ 2023 (S036)","MCI-to-AD progression","Progress notes (EN)","AD-BERT (encoder)","None","80/20 split per site; bootstrap","AUROC 0.849 and 0.883 (2 sites)","Attention","Not assessed / Philter de-identification","R2"),
 ("Zolnoori et al.\\ 2023 (S070)","ADRD within 1--4 years","Home-care notes (EN) + OASIS","Lexicon and topic features + classic ML (ML)","UMLS synonyms","Stratified 10-fold CV","AUROC 0.76 (4 years)","Odds ratios","Not assessed / IRB","R2"),
 ("Li et al.\\ 2024 (S052)","Incident dementia (1 year)","All note types (EN)","Longformer + sentence selection (encoder)","None","Balanced 67/33 split; 3-fold CV","AUROC 0.784","None","Not assessed / IRB","R2"),
 ("McCoy and Perlis 2025 (S012)","6-month mortality","Discharge summaries (EN)","GPT-4o zero-shot (LLM)","None","Two sites, no training; calibration","AUROC 0.79 (0.78--0.80)","Topic model (post hoc)","Errors by sex, race, payer / secure GPT-4o; IRB","R3"),
 ("Li et al.\\ 2025 (S042)","AD up to 10 years before diagnosis","All note types (EN)","Multi-agent Llama, CARE-AD (LLM)","None","Random held-out set; bootstrap CIs","Accuracy 0.53 at 10 years (baselines 0.26--0.45)","Agent reasoning traces","Not assessed / VINCI enclave; local LLM","R2"),
],
"Representation learning and subtyping": [
 ("Landi et al.\\ 2020 (S050)","Patient subtypes (AD, PD, others)","All note types (EN) + codes","word2vec-CNN autoencoder + clustering (DL)","ICD, RxNorm, LOINC, SNOMED CT","2-fold CV; expert review","Entropy 2.61; purity 0.31","Concept enrichment","Not assessed / IRB; de-identified","R2"),
 ("Gan et al.\\ 2025 (S038)","Knowledge graph; AD subtypes","All note types (EN) + codes","Knowledge-graph embeddings + $k$-means (ML)","UMLS CUIs; codified concepts","Transfer to MGB and UPMC","Concept-relation AUROC 0.861 (NLP)","Feature-difference word clouds","Not assessed / summary-level data sharing","R2"),
],
}
H1 = ["Study (ID)","Country","Design","Setting","Sample size","Age, mean (SD), years","Female, \\%","Non-White, \\%\\footnotemark[1]","Cognitive status","Comorbidities"]
W1 = [0.10,0.062,0.085,0.095,0.095,0.10,0.067,0.067,0.11,0.094]
G1 = [("Study",2,5),("Participants",6,10)]
H2 = ["Study (ID)","Outcome","EHR text source","ML method (family)","Harmonisation","Validation","Performance\\footnotemark[1]","Explain\\-ability","Bias / privacy","Readi\\-ness\\footnotemark[2]"]
W2 = [0.09,0.085,0.10,0.105,0.097,0.095,0.095,0.08,0.088,0.052]
G2 = [("Task and data",2,3),("Methods",4,5),("Evaluation and translation",6,10)]
ABBR = ("AD, Alzheimer's disease; ADRD, AD and related dementias; ALS, amyotrophic lateral sclerosis; CU, cognitively "
        "unimpaired; DLB, dementia with Lewy bodies; FTD, frontotemporal dementia; MCI, mild cognitive impairment; PD, "
        "Parkinson's disease; PPA, primary progressive aphasia; VCI, vascular cognitive impairment; CDR, Clinical Dementia "
        "Rating; MMSE, Mini-Mental State Examination; MoCA, Montreal Cognitive Assessment; ADL, activities of daily living; "
        "CVD, cardiovascular disease; ED, emergency department; MDS, Minimum Data Set; OASIS, Outcome and Assessment "
        "Information Set; MGB, Mass General Brigham; MGH, Massachusetts General Hospital; BIDMC, Beth Israel Deaconess "
        "Medical Center; NMEDW, Northwestern Medicine Enterprise Data Warehouse; WCM, Weill Cornell Medicine; INPC, Indiana "
        "Network for Patient Care; SLaM CRIS, South London and Maudsley Clinical Record Interactive Search; VA, US Veterans "
        "Health Administration; dev., development set; NR, not reported.")
ABBR2 = ("Model family in parentheses: rule, rule-based or lexicon NLP; ML, classical machine learning; DL, deep learning; "
         "encoder, fine-tuned BERT-family transformer; LLM, generative large language model. Bias / privacy gives the "
         "fairness or bias analysis, then the privacy safeguards described. Language: EN, English; DE, German; ES, "
         "Spanish; IT, Italian. CDM, common data model; CUI, concept unique identifier; CV, cross-validation; HTR, "
         "handwritten text recognition; QA, question answering; RAG, retrieval-augmented generation; RCT, randomised "
         "controlled trial; Rx, prescriptions; Dx, diagnoses; wF1, weighted F1; P, precision; R, recall; IRB, "
         "institutional review board; REC / HREC, (human) research ethics committee; NR, not reported. Other "
         "abbreviations as in Table~\\ref{tab:baseline-a}.")
FN = {
 "t1_note": "Acronyms are defined in the list of abbreviations.",
 "t1_2": "Calculated by the reviewers from reported counts.",
 "t1_1": "100 minus \\% White; unknown race counted as non-White.",
 "t2_note": "Model family in parentheses; rule, rule-based or lexicon \\acrshort{nlp}; encoder, fine-tuned BERT-family model. Language given if not English.",
 "t2_1": "Best model, primary task; ranges across concepts, sites or horizons; 95\\% \\acrshortpl{ci} in parentheses.",
 "t2_2": "R1, concept; R2, internal validation; R3, external validation; R4, prospective; R5, deployed.",
 "fn3": "Via secondary reports S053 and S055.",
 "fn4": "Data source not stated; Taiwanese clinical co-authors.",
}



import re as _re
PROTECT = ["Clinical\\-BioBERT","AD-BERT","UMLS BERT","Bio-clinical BERT","ClinicalBioBERT","BioBERT","GPT-4o","GPT-4","CD-Tron","CARE-AD",
           "BiLSTM-CRF","Me-LLaMA","LLaMA 2","Llama 3.1-8B","Llama","spaCy","XGBoost","LightGBM","REDCap","VNS Health",
           "OptumLabs","WashU","BJC HealthCare","NimbleMiner","EHRead","MetaMap","UIMA Ruta","NegEx","GATE","GatorTron",
           "BioBIT","RxNorm","Linguamatics I2E","pyTAKES","Qwen","Phi-3","word2vec","Longformer","Philter","Mayo Clinic"]
STATES = {", MN":", Minnesota", ", MA":", Massachusetts", ", NY":", New York", ", FL":", Florida", ", MO":", Missouri",
          ", PA":", Pennsylvania", ", SC":", South Carolina", ", VIC":", Victoria", ", NSW":", New South Wales"}
LANG = {" (EN)":"", "(DE)":"(German)", "(ES)":"(Spanish)", "(IT)":"(Italian)"}
TEXT = {"P 0.83--0.91; R 0.84--1.00":"Precision 0.83--0.91; recall 0.84--1.00", "wF1":"Weighted F1",
        "vs NN, lasso":"vs neural network, lasso"}
MULTI = [("TF-IDF","\\acrshort{tfidf}"),("SNOMED CT","\\acrshort{snomedct}"),("SLaM CRIS","\\acrshort{slam} \\acrshort{cris}"),
         ("CNN-RNN","\\acrshort{cnn}-\\acrshort{rnn}"),("i2b2","\\acrshort{i2b2}"),("eCRF","\\acrshort{ecrf}"),("t-SNE","\\acrshort{tsne}"),
         ("CUIs","\\acrshortpl{cui}"),("CIs","\\acrshortpl{ci}"),("LLMs","\\acrshortpl{llm}"),("VMs","\\acrshortpl{vm}"),("APIs","\\acrshortpl{api}")]
SINGLE = ["NR","ADRD","AD","MCI","DLB","FTD","PD","ALS","VCI","PPA","CU","NDD","CDR","MMSE","MoCA","CERAD","ADL","CVD","ED","GP",
          "MDS","OASIS","NACC","UDS","AUROC","RMSE","CV","SD","IQR","NLP","ML","DL","LLM","RAG","QA","HTR","LR","RF","SVM","MLP",
          "DNN","CNN","LSTM","LASSO","SHAP","LoRA","JSON","EHR","UMLS","ICD","CPT","LOINC","CDM","ENACT","IRB","REC","HREC",
          "HIPAA","GDPR","PHIPA","CMS","ICES","VINCI","RCT","MRI","MGB","MGH","BIDMC","UPMC","MUSC","INPC","VA","NMEDW","WCM",
          "UF","SESCAM","IRCCS","EMRPC","ACT","CRIS"]


def acr(cell):
    for a, b in {**STATES, **LANG, **TEXT}.items():
        cell = cell.replace(a, b)
    keep = {}
    for i, p in enumerate(PROTECT):                       # shield model / product names
        if p in cell:
            keep[f"@@{i}@@"] = p; cell = cell.replace(p, f"@@{i}@@")
    B, A = r"(?<![A-Za-z0-9_@{\\])", r"(?![A-Za-z0-9_@])"     # word boundaries; skip LaTeX commands and placeholders
    for a, b in MULTI:
        cell = _re.sub(B + _re.escape(a) + A, lambda m, b=b: b, cell)
    cell = _re.sub(B + "lasso" + A, lambda m: "\\acrshort{lasso}", cell)
    for t in sorted(SINGLE, key=len, reverse=True):
        cell = _re.sub(B + _re.escape(t) + A, lambda m, t=t: "\\acrshort{" + t.lower() + "}", cell)
    for k, v in keep.items():
        cell = cell.replace(k, v)
    return cell


def flat(T):
    return [(g, r) for g in GROUPS for r in T[g]]


FONT = "\n\\footnotesize"


def render(T, H, W, G, caption, short, label, per_page, notes):
    rows = flat(T)
    pages = [rows[i:i + per_page] for i in range(0, len(rows), per_page)]
    spec = "@{\\extracolsep\\fill}" + "".join(f">{{\\raggedright\\arraybackslash}}p{{{w}\\textheight}}" for w in W) + "@{}"
    n = len(H); out = []
    for pi, page in enumerate(pages):
        lab = f"{label}-{'abcdefgh'[pi]}"
        if pi == 0:
            capline = f"\\caption{{{caption}}}\\label{{{lab}}}" + FONT
        else:   # continuation page keeps the same table number
            capline = f"\\addtocounter{{table}}{{-1}}\\caption{{{short} (continued)}}\\label{{{lab}}}" + FONT
        L = ["\\begin{sidewaystable}", capline,
             "\\setlength{\\tabcolsep}{3pt}", "\\renewcommand{\\arraystretch}{1.12}",
             f"\\begin{{tabular*}}{{\\textheight}}{{{spec}}}", "\\toprule%"]
        cells, c = [], 1
        starts = {a: (name, b) for name, a, b in G}
        while c <= n:                       # one cell per column; group titles span their columns
            if c in starts:
                name, b = starts[c]
                cells.append(f"\\multicolumn{{{b - c + 1}}}{{@{{}}c@{{}}}}{{{name}}}"); c = b + 1
            else:
                cells.append(""); c += 1
        L.append(" & ".join(cells) + " \\\\" + "".join(f"\\cmidrule{{{a}-{b}}}" for _, a, b in G) + "%")
        L.append(" & ".join(acr(h) for h in H) + " \\\\"); L.append("\\midrule")
        last = None
        for g, r in page:
            if g != last:
                if last is not None: L.append("\\midrule")
                cont = " (continued)" if pi > 0 and page[0][0] == g and g in [x[0] for x in pages[pi - 1]] else ""
                L.append(f"\\multicolumn{{{n}}}{{@{{}}l}}{{\\textit{{{g}{cont}}}}} \\\\[1pt]"); last = g
            L.append(" & ".join(acr(c) for c in r) + " \\\\")
        L += ["\\botrule", "\\end{tabular*}"]
        L += notes(page)
        L.append("\\end{sidewaystable}"); out.append("\n".join(L))
    return "\n\n".join(out), len(pages)


def notes1(page):
    txt = " ".join(" ".join(r) for _, r in page)
    L = [f"\\footnotetext{{Note: {FN['t1_note']}}}", f"\\footnotetext[1]{{{FN['t1_1']}}}"]
    if "footnotemark[2]" in txt: L.append(f"\\footnotetext[2]{{{FN['t1_2']}}}")
    if "footnotemark[3]" in txt: L.append(f"\\footnotetext[3]{{{FN['fn4']}}}")
    return L


def notes2(page):
    txt = " ".join(" ".join(r) for _, r in page)
    L = [f"\\footnotetext{{Note: {FN['t2_note']}}}", f"\\footnotetext[1]{{{FN['t2_1']}}}", f"\\footnotetext[2]{{{FN['t2_2']}}}"]
    if "footnotemark[3]" in txt: L.append(f"\\footnotetext[3]{{{FN['fn3']}}}")
    return L


assert len(flat(T1)) == 40 and len(flat(T2)) == 40
assert all(len(r) == 10 for _, r in flat(T1)) and all(len(r) == 10 for _, r in flat(T2))
assert [r[0] for _, r in flat(T1)] == [r[0] for _, r in flat(T2)], "row order differs between tables"
import sys
pp1, pp2 = int(sys.argv[1]), int(sys.argv[2])
t1, n1 = render(T1, H1, W1, G1, "Baseline characteristics of the included studies (n = 40)", "Baseline characteristics of the included studies", "tab:baseline", pp1, notes1)
t2, n2 = render(T2, H2, W2, G2, "Unstructured electronic health record data sources, machine-learning methods, harmonisation, evaluation and clinical readiness of the included studies (n = 40)", "Data sources, methods, evaluation and readiness of the included studies", "tab:methods", pp2, notes2)
head = ("% Tables 1 and 2 for the systematic review (Springer Nature sn-jnl format).\n"
        "% Preamble needs \\usepackage{rotating} (loaded by sn-jnl), \\usepackage{array} and glossaries with the acronyms in acronyms_additions.tex.\n"
        f"% Table 1: {n1} sideways pages, labels tab:baseline-a ... ; Table 2: {n2} pages, labels tab:methods-a ...\n"
        "% Continuation pages keep their table number (\\addtocounter{table}{-1}). Cite as Table~\\ref{tab:baseline-a}.\n\n")
open("table1_baseline_characteristics.tex", "w").write(head + "% ===== Table 1 =====\n" + t1 + "\n")
open("table2_methods_evaluation.tex", "w").write(head + "% ===== Table 2 =====\n" + t2 + "\n")
print("pages:", n1, n2)
