# 03 Deduplication

Store the merged library before and after deduplication and the log of what was removed.

| Path | What to store |
| --- | --- |
| `deduplication_log.csv` | Each pass: tool (e.g. Covidence automatic, Rayyan, EndNote, Zotero, `ASySD`), records in, duplicates removed, records out |
| `merged_library_<date>.ris` | All records from `02_search/exports/` combined, before deduplication |
| `deduplicated_library_<date>.ris` | Records sent to title / abstract screening |

The `records_out` of the last pass is the "records screened" number in `04_screening/prisma_flow_counts.csv`.
