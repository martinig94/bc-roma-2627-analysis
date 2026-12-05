# Synergy pull: Trento (Italian Serie A 2026-27), before Serie A round 10, home, Sun 6 Dec 2026

Pulled on 5 Dec 2026 from the Synergy Sports web app with `synergy/webapp_pull.js` (cumulative box: team page, Cumulative Box tab),
filtered to the **Italian Serie A** competition (Trento 9 games, BC Roma 9). Input for

    python notebooks/synergy_scouting_plots.py data/synergy/trento_2026-12-06

Same columns and conventions as `data/synergy/virtus-bologna_2026-11-22/` (see `data/synergy/varese_2026-10-20/README.md` for every file).

* Synergy abbreviation `TRE`, team id `54457df3300969b132fd0f2d`.
* `context_all_games.csv`: all non-exhibition games (Trento 17, BC Roma 17).
* `shots.csv`: the 569 field-goal attempts of Trento in the competition.
* `opp_players_cumulative_box.csv`: 13 players plus the `TEAM TOTAL` row (the label of that row is added here: the app leaves it empty).
* In the two `league_team_*.csv` Treviso is `TVB` and Reggio Emilia `REG` (changed here): Synergy gives `TRE` to both and to Trento.
* Key numbers: `data/synergy/key_numbers_trento_2026-12-06/`; defense: `data/synergy/defense_trento_2026-12-06/`.
* Charlie Brown and Darius Brown are written `Charlie C.Brown` and `Darius D.Brown` in every CSV of the Trento folders (changed here): the scripts key players by the last word of the name. Their rows of `opp_players_fg_by_zone_and_playtype.csv` and `opp_players_shottype_within_playtype.csv` are rebuilt from `shots.csv` (the pull script had merged the two).
* Synergy writes Charlie Brown both with and without `Jr.`: one spelling here (`Charlie C.Brown`), his play-type rows summed.
