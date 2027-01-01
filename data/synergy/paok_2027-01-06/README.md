# Synergy pull: PAOK Thessaloniki (EuroCup 2026-27), before EuroCup, home, Wed 6 Jan 2027

Pulled on 1 Jan 2027 from the Synergy Sports web app with `synergy/webapp_pull.js` (cumulative box: team page, Cumulative Box tab),
filtered to the **EuroCup** competition (PAOK 12 games, BC Roma 12; last PAOK game 2026-12-29). Input for

    python notebooks/synergy_scouting_plots.py data/synergy/paok_2027-01-06
    python -m synergy.story_data paok 2027-01-06

Same columns and conventions as `data/synergy/bosna_2026-12-30/` (see `data/synergy/varese_2026-10-20/README.md` for every file).

* Synergy abbreviation `PAO`, team id `54457def300969b132fd0d67`.
* `context_all_games.csv`: all non-exhibition games (PAOK 27, with the Greek competitions; BC Roma 25).
* `shots.csv`: the 730 field-goal attempts of PAOK in the competition.
* `opp_players_cumulative_box.csv`: 16 players plus the `TEAM TOTAL` row (the label of that row is added here: the app leaves it empty).
* Key numbers: `data/synergy/key_numbers_paok_2027-01-06/`; defense: `data/synergy/defense_paok_2027-01-06/`.
* Play-type ranks: `data/synergy/leaderboards_2027-01-01/` (EuroCup).
