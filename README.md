# Weather Conditions and Home Advantage
*A Comparative Analysis of European Football Leagues*

ZHAW · Data Analytics · Group 38 · Benjamin Anderegg, Martin Filipović and Hebron Dawit

**Research question**
How are weather conditions during matches associated with match outcomes (home win, draw or away win) in the Premier League, Bundesliga and La Liga, and do these associations differ across the three leagues?

## Data and findings

We matched [football-data.org](https://www.football-data.org/) fixtures with [Open-Meteo](https://open-meteo.com/) weather at home locations across 2023/24–2025/26. Excluding one awarded fixture left **3,197 finished matches and 72 clubs**. Three hourly observations starting in the kick-off hour approximate match conditions.

Home wins outnumbered away wins in all three leagues. Home-win rates were 43.5% in harsh and 43.9% in mild conditions. Weather did not consistently improve classification beyond league and team information.

## Run or extend the analysis

Start with [notebook 09](09_final_analysis.ipynb). Run the following from the repository root in a Codespace with Python 3.14.2.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-analysis.txt
```

Select the `.venv` kernel in VS Code and run notebook 09 in order. It reads the corrected SQLite database in read-only mode. No API credentials or new data collection are needed. See the [reproduction guide](docs/reproduction.md) before changing tagged cells.

| Resource | Purpose |
|---|---|
| Scripts and notebooks 01–08 | Collection, integration, SQLite, geography, earlier analysis, corrections and PostgreSQL |
| [Figures](outputs/figures/) and [tables](outputs/tables/) | EDA, statistical tests, logistic regression, evaluation and K-Means |
| [Source comparison](docs/upstream_01ccbb0.md) | Coordinate checks and sensitivity to alternative weather records |
| [Research questions](docs/research_questions.md) and [AI usage](docs/ai_usage.md) | Scope, contributions and checks |
