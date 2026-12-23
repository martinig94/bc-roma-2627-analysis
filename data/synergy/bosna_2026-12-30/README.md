# Synergy pull: Bosna Bh Telecom Sarajevo (EuroCup 2026-27), before EuroCup, away, Wed 30 Dec 2026

Pulled on 23 Dec 2026 from the Synergy Sports web app with `synergy/webapp_pull.js` (cumulative box: team page, Cumulative Box tab),
filtered to the **EuroCup** competition (Bosna 11 games, BC Roma 11; last Bosna game 2026-12-22). Input for

    python notebooks/synergy_scouting_plots.py data/synergy/bosna_2026-12-30
    python -m synergy.story_data bosna 2026-12-30

Same columns and conventions as `data/synergy/manresa_2026-12-22/` (see `data/synergy/varese_2026-10-20/README.md` for every file).

* Synergy abbreviation `BOS`, team id `54457df0300969b132fd0d8d`.
* `context_all_games.csv`: all non-exhibition games (Bosna 21, BC Roma 23).
* `shots.csv`: the 643 field-goal attempts of Bosna in the competition.
* `opp_players_cumulative_box.csv`: 12 players plus the `TEAM TOTAL` row (the label of that row is added here: the app leaves it empty).
* Key numbers: `data/synergy/key_numbers_bosna_2026-12-30/`; defense: `data/synergy/defense_bosna_2026-12-30/`.
* Play-type ranks: `data/synergy/leaderboards_2026-12-23/` (EuroCup).
