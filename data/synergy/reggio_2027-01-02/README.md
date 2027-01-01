# Synergy pull: UNA Hotels Reggio Emilia (Serie A 2026-27), before Serie A round 14, away, Sat 2 Jan 2027

Pulled on 1 Jan 2027 from the Synergy Sports web app with `synergy/webapp_pull.js` (cumulative box: team page, Cumulative Box tab),
filtered to the **Italian Serie A** competition (Reggio Emilia 13 games, BC Roma 13; last Reggio Emilia game 2026-12-27). Input for

    python notebooks/synergy_scouting_plots.py data/synergy/reggio_2027-01-02

Same columns and conventions as `data/synergy/cantu_2026-12-27/` (see `data/synergy/varese_2026-10-20/README.md` for every file).

* Synergy abbreviation `TRE`, team id `54457df2300969b132fd0e2c`.
* `context_all_games.csv`: all non-exhibition games (Reggio Emilia 19, with the FIBA Champions League; BC Roma 25).
* `shots.csv`: the 898 field-goal attempts of Reggio Emilia in the competition.
* `opp_players_cumulative_box.csv`: 14 players plus the `TEAM TOTAL` row (the label of that row is added here: the app leaves it empty).
* Key numbers: `data/synergy/key_numbers_reggio_2027-01-02/`; defense: `data/synergy/defense_reggio_2027-01-02/`.
* Play-type ranks: `data/synergy/leaderboards_2026-12-23/` (Serie A), one round older than this pull.
* The FIBA Champions League games of Reggio Emilia are not pulled.
