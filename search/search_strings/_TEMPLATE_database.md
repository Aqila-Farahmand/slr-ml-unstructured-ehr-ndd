# Search strategy

1. Search logic (across all databases)

   1. Population / Condition (C1)
- neurodegenerative diseases (NDDs).

Neurodegenerative, Alzheimer, Parkinson, Dementia, MCI, FTD, DLB, vascular dementia, MSA, PSP, CBD, ALS, MND, Huntington, spinocerebellar ataxia, prion disease, CJD, etc.

  2. Data source (C2)

- Unstructured electronic health records (EHRs), routinely collected clinical notes

“electronic health record*”, “electronic medical record*”, EHR, EMR, “clinical note*”, “clinical text”, “unstructured text”, “real-world data”, “routinely collected”.

   3. Method (C3) — adapted per RQ

RQ1: machine learning on unstructured EHR text (including LLMs, phenotyping, risk models, CDS).
RQ2: data harmonization / standardization / interoperability / OMOP / FHIR / CDM.
RQ3: federated, distributed, hybrid, agentic AI architectures, system/pipeline design.
RQ4: ethical / trustworthy / explainable AI, fairness, bias, explainability, privacy.

Each database query is an implementation of:

C1 (NDDs) AND C2 (unstructured EHR text) AND C3 (RQ-specific concept block), adapted to the database’s syntax and indexing.

2. Search strategy

    2.1 PubMed
       - Database: PubMed

       - Coverage: MEDLINE and related biomedical literature

       - Fields used: MeSH, Title/Abstract (tiab)

        - Limits: Humans; English; 2018–2026; peer reviewed articles and conference paper

2.1.1 PubMed – Core NNDs block (C1)

(
  "Neurodegenerative Diseases"[Mesh]
  OR dementia[Mesh]
  OR "Alzheimer Disease"[Mesh]
  OR "Parkinson Disease"[Mesh]
  OR "Amyotrophic Lateral Sclerosis"[Mesh]
  OR "Huntington Disease"[Mesh]
  OR "Frontotemporal Dementia"[Mesh]
  OR "Lewy Body Disease"[Mesh]
  OR neurodegenerative[tiab]
  OR neurodegeneration[tiab]
  OR "neurodegenerative disease*"[tiab]
  OR "neurodegenerative disorder*"[tiab]
  OR dementia[tiab]
  OR "Alzheimer*"[tiab]
  OR "Parkinson*"[tiab]
  OR "mild cognitive impairment"[tiab]
  OR MCI[tiab]
  OR "frontotemporal dementia"[tiab]
  OR FTD[tiab]
  OR "frontotemporal lobar degeneration"[tiab]
  OR "vascular dementia"[tiab]
  OR "Lewy body dementia"[tiab]
  OR "dementia with Lewy bodies"[tiab]
  OR DLB[tiab]
  OR "multiple system atrophy"[tiab]
  OR MSA[tiab]
  OR "progressive supranuclear palsy"[tiab]
  OR PSP[tiab]
  OR "corticobasal degeneration"[tiab]
  OR "corticobasal syndrome"[tiab]
  OR CBD[tiab]
  OR "amyotrophic lateral sclerosis"[tiab]
  OR ALS[tiab]
  OR "motor neuron disease*"[tiab]
  OR MND[tiab]
  OR "Huntington*"[tiab]
  OR "spinocerebellar ataxia*"[tiab]
  OR SCA[tiab]
  OR "Friedreich ataxia"[tiab]
  OR "prion disease*"[tiab]
  OR "Creutzfeldt-Jakob"[tiab]
  OR CJD[tiab]
)

2.1.2 PubMed – unstructured EHR text block (C2)

(
  "electronic health record*"[tiab]
  OR EHR[tiab]
  OR EMR[tiab]
  OR "electronic medical record*"[tiab]
  OR "clinical note*"[tiab]
  OR "medical note*"[tiab]
  OR "unstructured text"[tiab]
  OR "clinical text"[tiab]
  OR "routinely collected"[tiab]
  OR "real-world data"[tiab]
)

2.1.3 PubMed – RQ1 (ML-based methods)

(
  "natural language processing"[tiab]
  OR NLP[tiab]
  OR "language model*"[tiab]
  OR "large language model*"[tiab]
  OR LLM[tiab]
  OR "machine learning"[tiab]
  OR "artificial intelligence"[tiab]
  OR "deep learning"[tiab]
  OR "federated learning"[tiab]
  OR "clinical decision support"[tiab]
  OR "decision-support system*"[tiab]
  OR "decision support system*"[tiab]
  OR "risk prediction"[tiab]
  OR "risk model*"[tiab]
  OR phenotyping[tiab]
  OR "electronic phenotyping"[tiab]
  OR "computable phenotype*"[tiab]
  OR "retrieval augmented generation"[tiab]
  OR RAG[tiab]
  OR chatbot[tiab]
)

- PubMed RQ1 full query:

    (C1) AND (C2) AND (RQ1 block) with filters as above.

 2.1.4 PubMed – RQ2 (harmonization / standards)

 (
  "data harmonization"[tiab]
  OR "data harmonisation"[tiab]
  OR harmoniz*[tiab]
  OR "data standard*"[tiab]
  OR "data normaliz*"[tiab]
  OR "data integration"[tiab]
  OR interoperability[tiab]
  OR "interoperable data"[tiab]
  OR "data mapping"[tiab]
  OR "terminology mapping"[tiab]
  OR "code mapping"[tiab]
  OR "semantic mapping"[tiab]
  OR ontology[tiab]
  OR "common data model"[tiab]
  OR CDM[tiab]
  OR OMOP[tiab]
  OR "Observational Medical Outcomes Partnership"[tiab]
  OR FHIR[tiab]
  OR "Fast Healthcare Interoperability Resources"[tiab]
  OR HL7[tiab]
  OR LOINC[tiab]
  OR "SNOMED CT"[tiab]
  OR "ICD-10"[tiab]
  OR "ICD-9"[tiab]
)

PubMed RQ2 query: (C1) AND (C2) AND (RQ2 block)

2.1.5 PubMed – RQ3 (federated / hybrid / agentic AI architectures)

(
  "federated learning"[tiab]
  OR "distributed learning"[tiab]
  OR "federated analytics"[tiab]
  OR "multi-center learning"[tiab]
  OR "multi-model learning"[tiab]
  OR "privacy-preserving"[tiab]
  OR "secure aggregation"[tiab]
  OR "hybrid AI"[tiab]
  OR "hybrid model*"[tiab]
  OR "ensemble model*"[tiab]
  OR "ensemble learning"[tiab]
  OR "multi-agent system*"[tiab]
  OR "agent-based model*"[tiab]
  OR "agent based model*"[tiab]
  OR "agentic AI"[tiab]
  OR architecture[tiab]
  OR "system architecture"[tiab]
  OR "system design"[tiab]
  OR framework[tiab]
  OR platform[tiab]
  OR pipeline[tiab]
  OR "clinical decision support"[tiab]
  OR "decision-support system*"[tiab]
  OR "decision support system*"[tiab]
)

PubMed RQ3 query: (C1) AND (C2) AND (RQ3 block)

2.1.6 PubMed – RQ4 (privacy principles, explainable and trustworthy AI)

(
  "ethical AI"[tiab]
  OR ethics[tiab]
  OR ethical[tiab]
  OR "responsible AI"[tiab]
  OR "trustworthy AI"[tiab]
  OR fairness[tiab]
  OR bias[tiab]
  OR "algorithmic bias"[tiab]
  OR accountability[tiab]
  OR transparency[tiab]
  OR explainability[tiab]
  OR "explainable AI"[tiab]
  OR XAI[tiab]
  OR interpretability[tiab]
  OR "interpretable model*"[tiab]
  OR "human oversight"[tiab]
  OR "human-in-the-loop"[tiab]
  OR "human in the loop"[tiab]
  OR "clinical safety"[tiab]
  OR "patient safety"[tiab]
  OR privacy[tiab]
  OR "data protection"[tiab]
  OR GDPR[tiab]
  OR "informed consent"[tiab]
  OR "data governance"[tiab]
  OR "model governance"[tiab]
  OR "risk management"[tiab]
)
AND
("artificial intelligence"[tiab] OR "machine learning"[tiab] OR "deep learning"[tiab] OR "natural language processing"[tiab] OR NLP[tiab])

PubMed RQ4 query: (C1) AND (C2) AND (RQ4 block [+ AI sub-block]).

2.2 Scopus

Database: Scopus

Fields: TITLE-ABS-KEY

Limits: English; 2018–2026; article and conference paper

2.2.1 Scopus – Core dementia/NDs block (C1)

(
  neurodegenerative OR neurodegeneration
  OR dementia OR alzheimer* OR parkinson*
  OR "mild cognitive impairment" OR "frontotemporal dementia" OR FTD
  OR "Lewy body dementia" OR "dementia with Lewy bodies" OR DLB
  OR "vascular dementia"
  OR "multiple system atrophy" OR MSA
  OR "progressive supranuclear palsy" OR PSP
  OR "corticobasal degeneration" OR "corticobasal syndrome" OR CBD
  OR "amyotrophic lateral sclerosis" OR ALS
  OR "motor neuron disease*" OR MND
  OR huntington*
  OR "spinocerebellar ataxia*" OR SCA
  OR "Friedreich ataxia"
  OR "prion disease*" OR "Creutzfeldt-Jakob" OR CJD
)

2.2.2 Scopus – EHR / unstructured text block (C2)

(
  "electronic health record*" OR EHR OR EMR
  OR "electronic medical record*" OR "clinical notes"
  OR "clinical text" OR "unstructured text"
  OR "routinely collected" OR "real-world data"
)

2.2.3 Scopus – RQ1 (ML-based NLP methods)

(
  "natural language processing" OR NLP
  OR "language model*" OR "large language model*" OR LLM
  OR "machine learning" OR "artificial intelligence"
  OR "deep learning"
  OR "federated learning"
  OR "clinical decision support" OR "decision support system*" OR CDSS
  OR "risk prediction" OR "risk model*" OR phenotyping
  OR "electronic phenotyping" OR "computable phenotype*"
  OR "retrieval augmented generation" OR RAG
  OR chatbot
)

Scopus RQ1 query:

TITLE-ABS-KEY(
  ( [C1] )
  AND
  ( [C2] )
  AND
  ( [RQ1 block] )
)

2.2.4 Scopus – RQ2 (harmonization / standards)

TITLE-ABS-KEY(
  ( [C1] )
  AND
  ( [C2] )
  AND
  (
    "data harmonization" OR "data harmonisation"
    OR harmoniz*
    OR "data standardization" OR "data standardisation"
    OR "data integration"
    OR interoperability
    OR "data mapping" OR "terminology mapping"
    OR "common data model" OR CDM
    OR OMOP OR "Observational Medical Outcomes Partnership"
    OR FHIR OR "Fast Healthcare Interoperability Resources"
    OR FHIR OR HL7 OR LOINC OR "SNOMED CT"
    OR "ICD-10" OR "ICD-9" OR ICD
  )
)

2.2.5 Scopus – RQ3 (federated / hybrid / agentic AI architectures)

TITLE-ABS-KEY(
  ( [C1] )
  AND
  ( [C2] )
  AND
  (
    "federated learning" OR "distributed learning"
    OR "federated analytics"
    OR "multi-center learning" OR "multi-centre learning"
    OR "privacy-preserving" OR "privacy preserving"
    OR "secure aggregation"
    OR "hybrid AI" OR "hybrid model*" OR "ensemble model*" OR "ensemble learning"
    OR "multi-agent system*" OR "agent-based model*" OR "agent based model*"
    OR "agentic AI"
    OR architecture OR "system architecture" OR "system design"
    OR framework OR platform OR pipeline
    OR "clinical decision support" OR "decision support system*" OR CDSS
  )
)


2.2.6 Scopus – RQ4 (ethics / trustworthy AI)

TITLE-ABS-KEY(
  ( [C1] )
  AND
  ( [C2] )
  AND
  (
    "ethical AI" OR ethics OR ethical
    OR "responsible AI" OR "trustworthy AI"
    OR fairness OR bias OR "algorithmic bias"
    OR transparency OR explainability OR "explainable AI" OR XAI
    OR interpretability O  R "interpretable model*"
    OR "human-in-the-loop" OR "human in the loop"
    OR "data governance" OR "model governance"
    OR privacy OR "data protection" OR GDPR
    OR "patient safety" OR "clinical safety"
  )
  AND
("artificial intelligence" OR AI OR "machine learning" OR "deep learning" OR "natural language processing" OR NLP)

)

2.3 IEEE Xplore
Database: IEEE Xplore

Fields: All metadata (journals and conferences)

Limits: English; 2018–2026; journals and conferences

Core structure:

(C1) AND (C2) AND (RQ-specific block)

For IEEE RQ1, RQ2, RQ3 and RQ4, add the same architecture and ethics blocks as in Scopus


2.4 ACM Digital Library
Database: ACM Digital Library

Scope: ACM full-text collection

Limits: English; 2018–2026

Same pattern as IEEE:
(C1) AND (C2) AND (RQ-specific block)

combined query: 
[[All: neurodegenerative] OR [All: neurodegeneration] OR [All: dementia] OR [All: alzheimer*] OR [All: parkinson*] OR [All: "mild cognitive impairment"] OR [All: "frontotemporal dementia"] OR [All: ftd] OR [All: "lewy body dementia"] OR [All: "dementia with lewy bodies"] OR [All: dlb]OR [All: "vascular dementia"] OR [All: "multiple system atrophy"] OR [All: msa] OR [All: "progressive supranuclear palsy"] OR [All: psp] OR [All: "corticobasal degeneration"] OR [All: "corticobasal syndrome"] OR [All: cbd] OR [All: "amyotrophic lateral sclerosis"] OR [All: als] OR [All: "motor neuron disease*"] OR [All: mnd] OR [All: huntington*] OR [All: "huntington"] OR [All: "spinocerebellar ataxia*"] OR [All: sca]OR [All: "friedreich ataxia"] OR [All: "prion disease*"] OR [All: "creutzfeldt-jakob"] OR [All: cjd]] AND [[All: "electronic health record"] OR [All: "electronic health records"] OR [All: ehr] OR [All: emr] OR [All: "electronic medical record"] OR [All: "clinical notes"] OR [All: "clinical text"] OR [All: "unstructured text"]] AND [[All: "natural language processing"] OR [All: nlp] OR [All: "language model"] OR [All: "large language model"] OR [All: llm]OR [All: "machine learning"] OR [All: "deep learning"] OR [All: "artificial intelligence"] OR [All: "federated learning"] OR [All: "clinical decision support"] OR [All: "decision support system"]OR [All: cdss] OR [All: "risk prediction"] OR [All: phenotyping] OR [All: "retrieval augmented generation"] OR [All: rag] OR [All: chatbot]]



In this research paper, search strategies combined three core concept blocks:
(1) Neurodegenerative diseases;
(2) Electronic health records with a focus on unstructured clinical text; and
(3) a method block corresponding to the specific RQ (machine learning methods, harmonization and data standards, federated/hybrid/agentic AI architectures, and privacy principles, safeguards and explainable AI).
%
Search strings were conceptually identical but syntactically adapted to each database’s indexing and
search language (e.g., MeSH plus title/abstract terms in PubMed;
TITLE-ABS-KEY in Scopus; keyword-based searches in IEEE Xplore and ACM Digital Library)

All records across databases were deduplicated and then screened using the same inclusion and exclusion criteria.