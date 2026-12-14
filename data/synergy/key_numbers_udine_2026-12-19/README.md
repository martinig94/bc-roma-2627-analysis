# Synergy pull for the Key numbers tab: APU Udine (Serie A 2026-27), before Serie A round 12, away, Sat 19 Dec 2026

Pulled on 14 Dec 2026 with `synergy/key_numbers_pull.js` (Synergy web app API, logged in), **Serie A games only**: 741 field-goal attempts of Udine, 16 teams of the competition, 11 games each; last game in the pull 2026-12-13. `box.csv` is the cumulative box of the team page, `box_games.csv` the player box scores of every game (`/api/games/<id>/playerboxscores/extended`, with assists, steals, blocks, field goals made, threes, free throws made and `home`).

    python notebooks/key_numbers.py data/synergy/key_numbers_udine_2026-12-19

writes `weekly/games/2026-12-19/key_numbers.md`.

Files: see `data/synergy/key_numbers_virtus-bologna_2026-11-22/README.md`.
