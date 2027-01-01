# Synergy pull for the Key numbers tab: PAOK Thessaloniki (EuroCup 2026-27), before EuroCup, home, Wed 6 Jan 2027

Pulled on 1 Jan 2027 with `synergy/key_numbers_pull.js` (Synergy web app API, logged in), **EuroCup games only**: 730 field-goal attempts of PAOK, 32 teams of the competition, 12 games for PAOK; last game in the pull 2026-12-29. `box.csv` is the cumulative box of the team page, `box_games.csv` the player box scores of every game (`/api/games/<id>/playerboxscores/extended`, with assists, steals, blocks, field goals made, threes, free throws made and `home`).

    python notebooks/key_numbers.py data/synergy/key_numbers_paok_2027-01-06

writes `weekly/games/2027-01-06/key_numbers.md`.

Files: see `data/synergy/key_numbers_virtus-bologna_2026-11-22/README.md`.
