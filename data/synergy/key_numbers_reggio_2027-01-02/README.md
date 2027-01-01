# Synergy pull for the Key numbers tab: UNA Hotels Reggio Emilia (Serie A 2026-27), before Serie A round 14, away, Sat 2 Jan 2027

Pulled on 1 Jan 2027 with `synergy/key_numbers_pull.js` (Synergy web app API, logged in), **Serie A games only**: 898 field-goal attempts of Reggio Emilia, 16 teams of the competition, 13 games for Reggio Emilia; last game in the pull 2026-12-27. `box.csv` is the cumulative box of the team page, `box_games.csv` the player box scores of every game (`/api/games/<id>/playerboxscores/extended`, with assists, steals, blocks, field goals made, threes, free throws made and `home`).

    python notebooks/key_numbers.py data/synergy/key_numbers_reggio_2027-01-02

writes `weekly/games/2027-01-02/key_numbers.md`.

Files: see `data/synergy/key_numbers_virtus-bologna_2026-11-22/README.md`.
