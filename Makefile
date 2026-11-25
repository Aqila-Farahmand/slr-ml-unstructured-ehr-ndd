# make synthesis   -> regenerate all figures and tables in 08_synthesis/outputs
# make csv         -> re-mirror the extraction workbook sheets as CSV (run after editing the .xlsx)
# make verify      -> re-run the automated PDF checks (needs PDFs in 05_full_texts/pdfs and poppler)
# make all         -> csv + synthesis
PY ?= python3
.PHONY: all csv synthesis verify
all: csv synthesis
csv:
	$(PY) scripts/export_extraction_csv.py
synthesis:
	$(PY) 08_synthesis/code/slr_synthesis.py
verify:
	$(PY) 08_synthesis/code/verify_against_pdfs.py
