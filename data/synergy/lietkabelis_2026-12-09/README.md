# Synergy pull: Lietkabelis (EuroCup 2026-27), before EuroCup, away, Wed 9 Dec 2026

Pulled on 5 Dec 2026 from the Synergy Sports web app with `synergy/webapp_pull.js` (cumulative box: team page, Cumulative Box tab),
filtered to the **EuroCup** competition (Lietkabelis 8 games, BC Roma 8). Input for

    python notebooks/synergy_scouting_plots.py data/synergy/lietkabelis_2026-12-09

Same columns and conventions as `data/synergy/virtus-bologna_2026-11-22/` (see `data/synergy/varese_2026-10-20/README.md` for every file).

* Synergy abbreviation `Lie`, team id `54457df2300969b132fd0e98`.
* `context_all_games.csv`: all non-exhibition games (Lietkabelis 19, BC Roma 17).
* `shots.csv`: the 480 field-goal attempts of Lietkabelis in the competition.
* `opp_players_cumulative_box.csv`: 12 players plus the `TEAM TOTAL` row (the label of that row is added here: the app leaves it empty).
* In the two `league_team_*.csv` Treviso is `TVB` and Reggio Emilia `REG` (changed here): Synergy gives `TRE` to both and to Trento.
* Key numbers: `data/synergy/key_numbers_lietkabelis_2026-12-09/`; defense: `data/synergy/defense_lietkabelis_2026-12-09/`.
