# Synergy pull: APU Udine (Serie A 2026-27), before Serie A round 12, away, Sat 19 Dec 2026

Pulled on 14 Dec 2026 from the Synergy Sports web app with `synergy/webapp_pull.js` (cumulative box: team page, Cumulative Box tab),
filtered to the **Italian Serie A** competition (Udine 11 games, BC Roma 11; last Udine game 13 Dec against Virtus Bologna). Input for

    python notebooks/synergy_scouting_plots.py data/synergy/udine_2026-12-19
    python -m synergy.story_data udine 2026-12-19 --roster "APU Old Wild West Udine"

Same columns and conventions as `data/synergy/napoli_2026-12-12/` (see `data/synergy/varese_2026-10-20/README.md` for every file).

* Synergy abbreviation `APU`, team id `54457df0300969b132fd0dc1`.
* `context_all_games.csv`: all non-exhibition games (Udine 11, BC Roma 20).
* `shots.csv`: the 741 field-goal attempts of Udine in the competition.
* `opp_players_cumulative_box.csv`: 13 players plus the `TEAM TOTAL` row (the label of that row is added here: the app leaves it empty).
* Key numbers: `data/synergy/key_numbers_udine_2026-12-19/`; defense: `data/synergy/defense_udine_2026-12-19/`.
* Play-type ranks: `data/synergy/leaderboards_2026-12-14/` (Serie A, 11 games a team).
