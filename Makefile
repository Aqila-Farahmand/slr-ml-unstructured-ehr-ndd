# make synthesis -> synthesis/synthesis_dataset.csv, synthesis/outputs/synthesis_tables and exploratory figures
# make figures   -> the four paper figures in synthesis/figures (runs make synthesis first)
# make verify    -> automated checks against the PDFs (needs the PDFs in full_texts/pdfs and poppler)
# make csv       -> re-export the workbook as CSV (overwrites data_extraction/*.csv, sheets_csv/ and the Rayyan CSVs)
# make all       -> synthesis + figures
# Use the project's virtual environment with:  make all PY=.venv/bin/python
PY ?= python3
.PHONY: all csv synthesis figures verify
all: figures
csv:
	$(PY) data_extraction/export_extraction_csv.py
synthesis:
	$(PY) synthesis/slr_synthesis.py
figures: synthesis
	$(PY) synthesis/make_results_figures.py
verify:
	$(PY) synthesis/verify_against_pdfs.py
