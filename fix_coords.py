from pathlib import Path
import pandas as pd

DATA_DIR = Path("data")
COORDS_CSV = DATA_DIR / "spiele_roh_with_coords.csv"
CORRECTIONS_CSV = DATA_DIR / "coordinate_corrections.csv"

DEFAULT_OVERRIDES = {
    "RCD Mallorca": (39.56960, 2.65020),
    "Real Sociedad de Fútbol": (43.31830, -1.98120),
}


def load_overrides() -> dict[str, tuple[float, float]]:
    overrides = dict(DEFAULT_OVERRIDES)
    if CORRECTIONS_CSV.exists():
        corr = pd.read_csv(CORRECTIONS_CSV)
        if {"heim_team", "latitude", "longitude"}.issubset(corr.columns):
            for _, row in corr.dropna(subset=["heim_team", "latitude", "longitude"]).iterrows():
                overrides[str(row["heim_team"]).strip()] = (
                    float(row["latitude"]),
                    float(row["longitude"]),
                )
    return overrides


def main():
    overrides = load_overrides()
    df = pd.read_csv(COORDS_CSV)

    updated = 0
    for team, (lat, lon) in overrides.items():
        mask = df["heim_team"] == team
        count = int(mask.sum())
        if count:
            df.loc[mask, "latitude"] = lat
            df.loc[mask, "longitude"] = lon
            updated += count

    df.to_csv(COORDS_CSV, index=False)
    print(f"Updated {updated} rows in {COORDS_CSV}")


if __name__ == "__main__":
    main()
