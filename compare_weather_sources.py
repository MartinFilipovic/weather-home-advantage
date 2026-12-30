"""Compare two archived weather sources with the primary results from notebook 09."""
from pathlib import Path

import nbformat
import pandas as pd
from nbclient import NotebookClient

OUTPUT = Path("outputs")
REVISIONS = ("a73908c", "01ccbb0")
STEPS = ("setup", "load", "describe", "distributions", "rates", "weather",
         "extremes", "interactions", "tests", "features", "models", "clusters",
         "sensitivity")


def selected_cells(book):
    """Select reviewed steps by tag, ignoring unrelated cells and their positions."""
    cells = {}
    for cell in book.cells:
        if cell.cell_type != "code":
            continue
        for tag in cell.metadata.get("tags", []):
            if tag not in {f"compare-{step}" for step in STEPS}:
                continue
            step = tag.removeprefix("compare-")
            if step in cells:
                raise ValueError(f"Duplicate notebook tag: {tag}")
            cells[step] = cell.source
    missing = [f"compare-{key}" for key in STEPS if key not in cells]
    if missing:
        raise ValueError(f"Missing notebook tags: {missing}")
    return cells


def run_revision(cells, revision):
    """Hold outcomes, team IDs, fixture order and the roof indicator fixed."""
    target = OUTPUT / "validation" / f"csv_{revision}"
    use_csv = f"""
out = Path({str(target)!r})
(out / "tables").mkdir(parents=True, exist_ok=True)
def save(name):
    plt.close(plt.gcf())
changes = pd.read_csv("data/coordinate_corrections.csv")
source = archive("{revision}")
if source is None:
    raise RuntimeError("The sensitivity run requires full Git history.")
source = source.set_index("match_id")
assert source.index.is_unique and source.index.equals(source.index.dropna())
analysis = analysis.set_index("match_id").loc[raw.loc[raw.status=="FINISHED","match_id"]].reset_index()
selected = source.loc[analysis.match_id]
assert selected.resultat.tolist() == analysis.resultat.tolist()
assert selected.status.eq("FINISHED").all()
assert np.isfinite(selected[W]).all().all()
analysis[W] = selected[W].to_numpy()
d = analysis
"""
    sources = [cells["setup"], cells["load"], use_csv]
    sources.extend(cells[key] for key in STEPS if key not in ("setup", "load", "sensitivity"))
    # The historical SQL-only comparison is outside the CSV sensitivity analysis.
    shared, marker, _ = cells["sensitivity"].partition("# Primary source diagnostics")
    if not marker:
        raise ValueError("Missing boundary in compare-sensitivity. Review notebook 09.")
    sources.append(shared + """
checks["CSV"] = checks.pop("Corrected")
table("rain_sensitivity", pd.DataFrame(checks, index=["n","chi2","df","p","min_expected"]).T
      .loc[["CSV","Without closable venues"]])
""")
    run = nbformat.v4.new_notebook(cells=[nbformat.v4.new_code_cell(s) for s in sources])
    NotebookClient(run, kernel_name="python3", timeout=150).execute()
    print("Completed", revision)


def metrics(folder, label):
    def read(name, path=folder):
        return pd.read_csv(path / f"{name}.csv", index_col=0)

    primary = OUTPUT / "tables"
    pd.testing.assert_frame_equal(read("outcomes"), read("outcomes", primary))
    scores = read("scores")
    baseline = read("scores", primary)
    pd.testing.assert_frame_equal(scores.query("Model != 'Weather'"),
                                  baseline.query("Model != 'Weather'"))
    tests = read("tests")
    if not tests[["p", "Holm"]].apply(lambda col: col.between(0, 1)).all().all():
        raise ValueError(f"Invalid p-values for {label}")
    values = dict(zip(tests.Question, tests.p))
    for _, row in scores.query("Model == 'Weather'").iterrows():
        for key in ("Accuracy", "Balanced", "Macro-F1", "Log loss", "AUC"):
            values[f"{row.Task} {key}"] = row[key]
    extremes = read("extremes")
    clusters = read("clusters")
    values.update(harsh_n=extremes.loc[True, "size"],
                  harsh_gap_pp=100 * (extremes.loc[True, "mean"] - extremes.loc[False, "mean"]),
                  wetter_n=clusters.loc[clusters.regen_summe.idxmax(), "size"])
    return pd.Series(values, name=label)


def main():
    cells = selected_cells(nbformat.read("09_final_analysis.ipynb", 4))
    frames = []
    for revision in REVISIONS:
        run_revision(cells, revision)
        frames.append(metrics(OUTPUT / "validation" / f"csv_{revision}" / "tables", revision))
    frames.append(metrics(OUTPUT / "tables", "SQLite"))
    comparison = pd.concat(frames, axis=1)
    comparison.to_csv(OUTPUT / "validation" / "source_comparison.csv")
    print(comparison.round(5))


if __name__ == "__main__":
    main()
