# Synergy pull: Kids&Us Manresa (EuroCup 2026-27), before EuroCup, home, Tue 22 Dec 2026

Pulled on 18 Dec 2026 from the Synergy Sports web app with `synergy/webapp_pull.js` (cumulative box: team page, Cumulative Box tab),
filtered to the **EuroCup** competition (Manresa 10 games, BC Roma 10; last Manresa game 15 Dec against Bahcesehir, last BC Roma game 15 Dec at Balkan). Input for

    python notebooks/synergy_scouting_plots.py data/synergy/manresa_2026-12-22
    python -m synergy.story_data manresa 2026-12-22

Same columns and conventions as `data/synergy/balkan_2026-12-15/` (see `data/synergy/varese_2026-10-20/README.md` for every file).

* Synergy abbreviation `CBM`, team id `54457df0300969b132fd0daf`.
* `context_all_games.csv`: all non-exhibition games (Manresa 22, BC Roma 21).
* `shots.csv`: the 651 field-goal attempts of Manresa in the competition.
* `opp_players_cumulative_box.csv`: 19 players plus the `TEAM TOTAL` row (the label of that row is added here: the app leaves it empty).
* Key numbers: `data/synergy/key_numbers_manresa_2026-12-22/`; defense: `data/synergy/defense_manresa_2026-12-22/`.
* Play-type ranks: computed from the 32 teams of this pull (`key_numbers_manresa_2026-12-22/teams.csv`); the leaderboard folder of the same day is `data/synergy/leaderboards_2026-12-18/` (10 games a team).
