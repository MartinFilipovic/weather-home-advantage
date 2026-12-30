# Impact of the Mallorca and Real Sociedad update

Commit 01ccbb0 changes the coordinate CSV, weather CSV and HTML map and adds fix_coords.py. The SQLite database is unchanged. The two revised locations cover 57 fixtures each. Rainfall totals changed in 63 rows, temperature and wind in 114 each relative to a73908c. The new CSV and HTML still locate Villarreal at the original position. Its logged position is 39.9441, −0.1036. The other two clubs now have alternative coordinates close to the logged pairs. See outputs/tables/coordinate_audit.csv.

The original script looks for heim_team, latitude and longitude in the correction log. Its actual fields are team, new_lat and new_lon. The fallback covers only two teams. The preview checks the log, team coverage, match IDs and coordinate ranges before applying all three entries to a copy. It cannot verify the weather provider or repair measurements by moving points.

## Comparable results

Only the weather measurements vary between runs. Team IDs, row order, outcomes, 2,131 training matches, 1,066 test matches and model settings remain fixed. Quantiles and cluster assignments are recalculated for each exposure source. Rain p-values are nominal. All seven Holm-adjusted tests remain inconclusive in each run.

Measure | CSV a73908c | CSV 01ccbb0 | SQLite primary
---|---:|---:|---:
Rain occurrence p | .043 | .062 | .063
Wind rank p | .291 | .285 | .194
Joint interaction p | .526 | .494 | .517
Harsh matches | 999 | 1,012 | 1,009
Harsh minus mild (pp) | −1.23 | +0.12 | −0.41
Weather H/D/A accuracy | .461 | .459 | .459
Weather H/D/A macro-F1 | .453 | .451 | .450
Weather binary accuracy | .640 | .643 | .640
Weather binary AUC | .689 | .689 | .688
Wetter cluster size | 378 | 371 | 372

The historical comparison in 09 uses 37320c2 versus corrected SQLite. The newer comparison uses a73908c versus 01ccbb0. Both earlier rain tests round to .043. These comparisons do not represent independent replications. The three sources give small, inconsistent predictive increments. The harsh contrast changes sign. No source was chosen by p-value.

## Verification
Of 24 previous primary tables, 22 are byte-identical. The source-difference table reflects the new CSV and the robustness table adds a row without changing earlier estimates. Two new audit tables document location status and upstream changes. Figure 13 adds the updated CSV, figure 17 compares the remaining 14 rain, 2,183 temperature and 57 wind discrepancies across 3,198 records. Large discrepancy counts need not imply large individual differences. Running compare_weather_sources.py generates full diagnostic tables under outputs/validation/csv_*/tables. The earlier geographic and temperature discrepancies have different scopes.
