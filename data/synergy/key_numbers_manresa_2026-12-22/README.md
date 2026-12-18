# Synergy pull for the Key numbers tab: Kids&Us Manresa (EuroCup 2026-27), before EuroCup, home, Tue 22 Dec 2026

Pulled on 18 Dec 2026 with `synergy/key_numbers_pull.js` (Synergy web app API, logged in), **EuroCup games only**: 651 field-goal attempts of Manresa, 32 teams of the competition, 10 games each; last game in the pull 2026-12-15. `box.csv` is the cumulative box of the team page, `box_games.csv` the player box scores of every game (`/api/games/<id>/playerboxscores/extended`, with assists, steals, blocks, field goals made, threes, free throws made and `home`).

    python notebooks/key_numbers.py data/synergy/key_numbers_manresa_2026-12-22

writes `weekly/games/2026-12-22/key_numbers.md`.

Files: see `data/synergy/key_numbers_virtus-bologna_2026-11-22/README.md`.
