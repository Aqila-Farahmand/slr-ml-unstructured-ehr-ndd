# Numeric values extracted from the included studies and used in the synthesis (Figures 5-8 and the text),
# each with the keywords expected near it in the study's PDF. verify_against_pdfs.py uses them to locate
# every value in the full text (source-data verification).
# Fields: figure(s), study ID, quantity, value, keywords
EXTRACTED_VALUES = [
# ---- S006 Guan (CD-Tron)
("F5,F6,F7","S006","CD-Tron F1",0.929,["CD-Tron","F1"]),
("F7","S006","CD-Tron AUROC",0.999,["AUC","ROC"]),
("F5,F6","S006","GPT-4 F1",0.803,["GPT"]),
# ---- S008 Du
("F5,F6,F7","S008","Ensemble F1",0.921,["ensemble","Ensemble"]),
("F7","S008","Ensemble F1 CI low",0.868,["0.921"]),
("F7","S008","Ensemble F1 CI high",0.964,["0.921"]),
("F5,F6","S008","GPT-4 alone F1",0.803,["GPT-4"]),
# ---- S011 Knox
("F5,F7,F8","S011","Me-LLaMA AUC",0.953,["Me-LLaMA","MeLLama","Me-LLaMa"]),
("F7","S011","Me-LLaMA AUC CI low",0.915,["Me"]),
("F7","S011","Me-LLaMA AUC CI high",0.984,["Me"]),
("F7","S011","Me-LLaMA F1",0.857,["Me"]),
("F5","S011","CNNr AUC",0.924,["CNNr"]),
("F5,F8","S011","ICD-10 CCW AUC",0.848,["ICD-10"]),
# ---- S012 McCoy
("F7","S012","GPT-4o AUC",0.79,["AUC"]),
("F7","S012","AUC CI low",0.78,["AUC"]),
("F7","S012","AUC CI high",0.80,["AUC"]),
# ---- S014 Zhang CoT
("F7","S014","best F1 (0.5 vs 2, Phi-3)",0.56,["Phi"]),
("F7","S014","F1 0.5 vs 3",0.53,["F1"]),
("F7","S014","best AUC",0.58,["AUC"]),
("F7","S014","best AUC 0.5 vs 1 (Qwen2-7B CoT)",0.56,["AUC"]),
("F7","S014","best AUC 0.5 vs 3 (Qwen3-4B CoT)",0.55,["AUC"]),
("F7","S014","best AUC 1 vs 3 (Qwen2-7B CoT)",0.57,["AUC"]),
# ---- S027 Hane
("F7,F8","S027","year 0 AUC with notes",0.94,["AUC"]),
("F8","S027","year 0 AUC baseline",0.84,["AUC"]),
("F8","S027","year 3 AUC baseline",0.67,["AUC"]),
("F8","S027","year 3 AUC with notes",0.70,["AUC"]),
("F8","S027","year 8 AUC baseline",0.59,["AUC"]),
("F7,F8","S027","year 8 AUC with notes",0.58,["AUC"]),
("F8","S027","year 4 AUC baseline",0.66,["AUC"]),
("F8","S027","year 4 AUC with notes",0.69,["AUC"]),
("F8","S027","year 5 AUC baseline",0.61,["AUC"]),
("F8","S027","year 5 AUC with notes",0.68,["AUC"]),
("F8","S027","year 6 AUC baseline",0.62,["AUC"]),
("F8","S027","year 6 AUC with notes",0.63,["AUC"]),
("F8","S027","year 7 AUC baseline",0.62,["AUC"]),
("F8","S027","year 7 AUC with notes",0.68,["AUC"]),
# ---- S030 Penfold
("F7,F8","S030","validation AUC",0.670,["AUC"]),
("F7","S030","AUC CI low",0.638,["AUC"]),
("F7","S030","AUC CI high",0.702,["AUC"]),
("F8","S030","demographics-only AUC",0.598,["demographic"]),
# ---- S033 Wang 2021
("F7","S033","AUROC data set II",0.997,["AUROC"]),
("F7","S033","AUROC CI low",0.994,["AUROC"]),
("F7","S033","AUROC CI high",0.999,["AUROC"]),
# ---- S035 Vithanage (figure values)
("F6,F7","S035","few-shot+PEFT F1",0.90,["F1"]),
("F6","S035","zero-shot F1 (0.63-0.68)",0.68,["zero"]),
# ---- S036 Mao
("F7","S036","NMEDW no-restrict AUC",0.849,["AUC"]),
("F7","S036","WCM no-restrict AUC",0.883,["AUC"]),
("F7","S036","WCM 2-year AUC (range low)",0.644,["AUC"]),
("F7","S036","NMEDW F1",0.440,["F1"]),
("F7","S036","WCM F1",0.680,["F1"]),
# ---- S037 Leng
("F5","S037","GPT-4o kappa",0.95,["kappa","κ"]),
("F5","S037","Hybrid kappa",0.90,["Hybrid"]),
("F5","S037","DementiaBERT kappa",0.85,["DementiaBERT"]),
("F5","S037","USE kappa",0.82,["USE"]),
# ---- S039 Chen
("F7","S039","micro F1",0.906,["F1"]),
# ---- S040 Wei
("F7,F8","S040","ICD+MED+Note AUROC",0.97,["AUROC"]),
("F8","S040","Note-only AUROC",0.94,["AUROC"]),
("F8","S040","ICD-only AUROC",0.54,["AUROC","ICD"]),
("F8","S040","MED-only AUROC",0.56,["AUROC","MED"]),
("F7","S040","combined F1",0.90,["F1"]),
("F7","S040","cross-site AUROC low",0.92,["site","MGH","BIDMC"]),
("F7","S040","cross-site AUROC high",0.98,["site","MGH","BIDMC"]),
# ---- S041 Zolnoori 2025
("F7","S041","combined SVM AUROC",0.9023,["AUROC","AUC"]),
("F7","S041","combined F1",0.8889,["F1"]),
# ---- S042 Li CARE-AD
("F5,F8","S042","CARE-AD acc -10y",0.53,["accuracy","Accuracy"]),
("F5,F8","S042","structured RF acc",0.40,["RF","random forest","Random"]),
("F8","S042","CARE-AD acc -1 day",0.83,["accuracy","Accuracy"]),
("F8","S042","structured RF acc -1 day",0.75,["Random forest","random forest","structured"]),
("F8","S042","CARE-AD acc -3y",0.67,["accuracy","Accuracy"]),
("F8","S042","structured RF acc -3y",0.53,["Random forest","random forest","structured"]),
("F8","S042","CARE-AD acc -7y",0.58,["accuracy","Accuracy"]),
("F8","S042","structured RF acc -7y",0.45,["Random forest","random forest","structured"]),
("F5","S042","baseline acc low",0.26,["accuracy","Accuracy"]),
("F5","S042","baseline acc high",0.45,["accuracy","Accuracy"]),
("F7","S042","AD F1 at -1 day",0.65,["F1"]),
# ---- S049 Fouladvand (garbled text; check from page images)
("F5,F7","S049","LSTM AUC",0.75,["AUC"]),
("F5","S049","RF AUC",0.73,["AUC"]),
("F7","S049","LSTM F1",0.46,["F1"]),
# ---- S051 Mayers
("F7","S051","overall F1",0.89,["F1"]),
# ---- S052 Li 2024
("F7","S052","AUC L=1024",0.7843,["AUC"]),
("F7","S052","F1 L=1024",0.702,["F1"]),
# ---- S054 Sivarajkumar (Table 7)
("F5,F6,F7","S054","rule F1 range low",0.91,["F1"]),
("F5","S054","LLaMA2-SFT F1 low",0.78,["F1"]),
("F5","S054","LLaMA2-CoT F1 low",0.39,["F1"]),
("F5","S054","DT F1 low (bad sleep quality)",0.58,["F1"]),
# ---- S060 Oh
("F7","S060","infarct F1",0.65,["infarct","Infarct"]),
("F7","S060","family history F1",0.66,["family","Family"]),
# ---- S068 Segura
("F7","S068","ALS F1",0.89,["F1"]),
# ---- S069 Cheng
("F5,F7","S069","diagnosis AUROC (symptom counts)",0.83,["AUROC"]),
("F5","S069","regex diagnosis AUROC",0.59,["AUROC","regex","Regex"]),
("F7","S069","diagnosis AUROC CI low",0.77,["AUROC"]),
("F7","S069","diagnosis AUROC CI high",0.89,["AUROC"]),
("F7","S069","stage I F1",0.98,["F1"]),
# ---- S070 Zolnoori 2023
("F7","S070","4-year AUC",0.76,["AUC"]),
("F7","S070","first-year AUC, best model (Table 4)",0.75,["AUC"]),
("F7","S070","4-year F1",0.63,["F1"]),
("F8","S070","year-1 AUC without NLP",0.73,["AUC"]),
("F8","S070","year-1 AUC with NLP",0.75,["AUC"]),
# ---- S072 Heybe (P/R used to derive F1)
("F7","S072","VH precision",0.91,["hallucination"]),
("F7","S072","VH recall",0.96,["hallucination"]),
("F7","S072","dreams recall",1.00,["dream","nightmare"]),
("F7","S072","tremor precision",0.83,["tremor"]),
# ---- S074 Shao (figure)
("F5,F7","S074","fine-tuned AUC",0.832,["AUC"]),
("F5","S074","SVM AUC",0.745,["SVM"]),
# ---- S076 Langnickel
("F7","S076","diagnosis F1",0.969,["diagnos"]),
("F7","S076","planning deficit F1",0.449,["planning","Planning"]),
# ---- S078 Liu
("F5,F7","S078","ClinicalBioBERT F1",0.814,["F1"]),
("F5","S078","keyword F1",0.475,["keyword","Keyword"]),
# ---- S081 Ben Miled
("F8","S081","combined accuracy 1y",77.4,["ccuracy"]),
("F8","S081","notes accuracy 1y",74.1,["ccuracy"]),
("F8","S081","Rx accuracy 1y",70.4,["ccuracy"]),
("F8","S081","Dx accuracy 1y",65.2,["ccuracy"]),
# ---- S083 Zhang 2026
("F6,F7","S083","dense+rerank answer F1",0.946,["F1"]),
("F6","S083","no-RAG answer F1",0.702,["F1"]),
# ---- S084 Pasceri
("F7","S084","F1 low",0.24,["F1"]),
("F7","S084","F1 high",0.31,["F1"]),
# ---- S087 Maclagan
("F7","S087","LASSO F1",77.2,["F1","LASSO"]),
# ---- S089 Idnay
("F7","S089","4-class F1",0.534,["F1"]),
# ---- S090 Crema
("F5,F6,F7","S090","BioBIT F1",84.7,["F1"]),
("F5,F6","S090","ChatGPT F1",52.5,["ChatGPT","GPT"]),
# ---- S094 Shen
("F5,F7","S094","UMLS BERT PA F1",0.92,["F1","BERT"]),
("F5,F7","S094","Bio-clinical BERT diet F1",0.93,["F1","BERT"]),
("F5","S094","best classic ML F1",0.89,["F1"]),
("F5","S094","rule PA F1",0.62,["rule","Rule"]),
("F5","S094","rule diet F1",0.87,["rule","Rule"]),
# ---- S095 Wu
("F5,F7","S095","rule housing F1",0.46,["housing","Housing"]),
("F5,F7","S095","rule medication F1",0.57,["medication","Medication"]),
("F5","S095","NN financial F1",0.16,["financ","Financ"]),
]
