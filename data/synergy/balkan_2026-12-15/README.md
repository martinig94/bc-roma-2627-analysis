# Synergy pull: Balkan Botevgrad (EuroCup 2026-27), before EuroCup, away, Tue 15 Dec 2026

Pulled on 14 Dec 2026 from the Synergy Sports web app with `synergy/webapp_pull.js` (cumulative box: team page, Cumulative Box tab),
filtered to the **EuroCup** competition (Balkan 9 games, BC Roma 9; last Balkan game 8 Dec at Bahcesehir, last BC Roma game 9 Dec at Lietkabelis). Input for

    python notebooks/synergy_scouting_plots.py data/synergy/balkan_2026-12-15
    python -m synergy.story_data balkan 2026-12-15

Same columns and conventions as `data/synergy/lietkabelis_2026-12-09/` (see `data/synergy/varese_2026-10-20/README.md` for every file).

* Synergy abbreviation `BAL`, team id `54457df4300969b132fd0f6d`.
* `context_all_games.csv`: all non-exhibition games (Balkan 18, BC Roma 20).
* `shots.csv`: the 558 field-goal attempts of Balkan in the competition.
* `opp_players_cumulative_box.csv`: 16 players plus the `TEAM TOTAL` row (the label of that row is added here: the app leaves it empty).
* Key numbers: `data/synergy/key_numbers_balkan_2026-12-15/`; defense: `data/synergy/defense_balkan_2026-12-15/`.
