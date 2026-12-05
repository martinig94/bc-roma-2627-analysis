# Synergy pull: Napoli Basket (Italian Serie A 2026-27), before Serie A round 11, home, Sat 12 Dec 2026

Pulled on 5 Dec 2026 from the Synergy Sports web app with `synergy/webapp_pull.js` (cumulative box: team page, Cumulative Box tab),
filtered to the **Italian Serie A** competition (Napoli Basket 9 games, BC Roma 9). Input for

    python notebooks/synergy_scouting_plots.py data/synergy/napoli_2026-12-12

Same columns and conventions as `data/synergy/virtus-bologna_2026-11-22/` (see `data/synergy/varese_2026-10-20/README.md` for every file).

* Synergy abbreviation `CNB`, team id `54457def300969b132fd0d54`.
* `context_all_games.csv`: all non-exhibition games (Napoli Basket 17, BC Roma 17).
* `shots.csv`: the 590 field-goal attempts of Napoli Basket in the competition.
* `opp_players_cumulative_box.csv`: 14 players plus the `TEAM TOTAL` row (the label of that row is added here: the app leaves it empty).
* In the two `league_team_*.csv` Treviso is `TVB` and Reggio Emilia `REG` (changed here): Synergy gives `TRE` to both and to Trento.
* Key numbers: `data/synergy/key_numbers_napoli_2026-12-12/`; defense: `data/synergy/defense_napoli_2026-12-12/`.
