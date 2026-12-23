# Synergy pull: Acqua S.Bernardo Cantù (Serie A 2026-27), before Serie A round 13, home, Sun 27 Dec 2026

Pulled on 23 Dec 2026 from the Synergy Sports web app with `synergy/webapp_pull.js` (cumulative box: team page, Cumulative Box tab),
filtered to the **Italian Serie A** competition (Cantu 12 games, BC Roma 12; last Cantu game 2026-12-19). Input for

    python notebooks/synergy_scouting_plots.py data/synergy/cantu_2026-12-27
    python -m synergy.story_data cantu 2026-12-27 --roster "Acqua S.Bernardo Cantù"

Same columns and conventions as `data/synergy/udine_2026-12-19/` (see `data/synergy/varese_2026-10-20/README.md` for every file).

* Synergy abbreviation `NGC`, team id `54457df1300969b132fd0dd7`.
* `context_all_games.csv`: all non-exhibition games (Cantu 12, BC Roma 23).
* `shots.csv`: the 755 field-goal attempts of Cantu in the competition.
* `opp_players_cumulative_box.csv`: 16 players plus the `TEAM TOTAL` row (the label of that row is added here: the app leaves it empty).
* Key numbers: `data/synergy/key_numbers_cantu_2026-12-27/`; defense: `data/synergy/defense_cantu_2026-12-27/`.
* Play-type ranks: `data/synergy/leaderboards_2026-12-23/` (Serie A).
* Synergy lists Olisevicius with first and last name swapped (`Olisevicius Osvaldas`); the CSVs of this pull and of the key numbers and defense folders are corrected to `Osvaldas Olisevicius` (short name `Olisevicius`).
* The cumulative box had a thousands separator in the team total (`1,039` possessions), removed here.
