"""Read-only alternative to fix_coords.py. Preview logged positions in memory."""
from pathlib import Path
import pandas as pd
import numpy as np


def preview(coords, log):
    """Return a separate coordinate frame and per-team audit, never write source data."""
    required = {"team", "affected_matches", "old_lat", "old_lon", "new_lat", "new_lon"}
    if not required.issubset(log) or log.empty or log[list(required)].isna().any().any():
        raise ValueError("Incomplete correction log")
    if log.team.duplicated().any() or coords.match_id.duplicated().any() or coords.match_id.isna().any():
        raise ValueError("Duplicate team overrides or invalid match IDs")
    result = coords.copy()
    cols = ["latitude", "longitude"]
    report = []
    for row in log.itertuples():
        mask = coords.heim_team.eq(row.team)
        old = [row.old_lat, row.old_lon]
        new = [row.new_lat, row.new_lon]
        observed = coords.loc[mask, cols].drop_duplicates()
        if not mask.any() or mask.sum() != row.affected_matches or len(observed) != 1:
            raise ValueError(f"Check venue coverage for {row.team}")
        current = observed.iloc[0].tolist()
        pairs = np.asarray([old, current, new], dtype=float)
        if not np.isfinite(pairs).all() or (np.abs(pairs) > [90, 180]).any():
            raise ValueError(f"Invalid coordinate for {row.team}")
        state = "Logged" if current == new else "Original" if current == old else "Alternative"
        result.loc[mask, cols] = new
        report.append([row.team, int(mask.sum()), state, *current, *new])
    return result, pd.DataFrame(report, columns=[
        "Team", "Matches", "CSV status", "CSV latitude", "CSV longitude",
        "Logged latitude", "Logged longitude"])


if __name__ == "__main__":
    data = Path(__file__).resolve().parent / "data"
    _, audit = preview(pd.read_csv(data / "spiele_roh_with_coords.csv"),
                       pd.read_csv(data / "coordinate_corrections.csv"))
    print(audit.to_string(index=False))
