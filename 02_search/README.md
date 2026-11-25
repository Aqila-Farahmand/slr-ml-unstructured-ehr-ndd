# 02 Search

Everything needed to re-run and report the database searches (PRISMA-S).

| Path | What to store |
| --- | --- |
| `search_log.csv` | One row per database per run: date, platform, string file, limits, records retrieved, export file |
| `search_strings/` | The full strategy for each database and run, copied exactly as executed (use `_TEMPLATE_database.md`) |
| `exports/` | Raw exports exactly as downloaded (RIS / BibTeX / CSV / NBIB). Name them `<database>_<YYYY-MM-DD>.<ext>` and never edit them |

Also record here: grey literature and other sources (citation chasing, trial registries, preprint servers),
search update dates, and any database whose terms forbid redistributing exports (then keep only counts and the
string, and add the folder to `.gitignore`).
