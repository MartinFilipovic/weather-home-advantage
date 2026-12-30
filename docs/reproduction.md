# Reproducing the analysis

Use a full Git clone and the virtual environment from the [README](../README.md). The dependencies target the analysis only. The original collection scripts and database writers are unnecessary. In particular, `fix_coords.py` writes to the input CSV. Use `fix_coords_preview.py` for an in-memory comparison of the logged positions.

## Run from the repository root

The following commands target Linux and Codespaces. The checksum files describe the published inputs and reference results. Review any differences before updating those references.

```bash
source .venv/bin/activate
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLBACKEND=Agg
sha256sum -c outputs/validation/data.sha256
python fix_coords_preview.py
python - <<'PY'
import nbformat
from nbclient import NotebookClient
book = nbformat.read("09_final_analysis.ipynb", 4)
NotebookClient(book, kernel_name="python3", timeout=150).execute()
PY
python compare_weather_sources.py
sha256sum -c outputs/validation/tables.sha256
sha256sum -c outputs/validation/data.sha256
```

The command-line run leaves notebook 09 unchanged. It regenerates the PNG and SVG figures and result tables. Use a clean working copy if you have local output edits. Only PNGs, primary tables and the comparison summary are included in this selection. The full comparison also generates two sets of diagnostic tables in `outputs/validation/csv_*/tables/`. Small floating-point or dependency differences can change hashes. Inspect numerical differences before interpreting them.

## Historical sources

The main analysis reads `data/football.db` without write access. Notebook 09 uses Git snapshots 37320c2 and 64b460d to check earlier corrections. The source update compares a73908c and 01ccbb0. A shallow clone or ZIP may lack these objects. The [saved comparison](../outputs/validation/source_comparison.csv) remains available without rerunning the historical checks.

## Adding work

- Add explanations or separate code cells in 09. The comparison selects only the named `compare-*` tags in the order specified by `STEPS`. Each tag must occur once. When copying a cell, remove its comparison tag from the copy.
- If a new step should also run on historical weather, review its inputs and side effects and add its tag to the script. Keep the primary-source boundary in the sensitivity cell. The comparison replaces the weather fields only and checks that outcomes and baseline scores still match.
- Work on a personal branch, review the changed outputs and coordinate notebook edits to limit merge conflicts. Keep local credentials and generated presentation material out of commits.
