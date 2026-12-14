# Synergy pull for the Key numbers tab: Balkan Botevgrad (EuroCup 2026-27), before EuroCup, away, Tue 15 Dec 2026

Pulled on 14 Dec 2026 with `synergy/key_numbers_pull.js` (Synergy web app API, logged in), **EuroCup games only**: 558 field-goal attempts of Balkan, 32 teams of the competition, 9 games each; last game in the pull 2026-12-08. `box.csv` is the cumulative box of the team page, `box_games.csv` the player box scores of every game (`/api/games/<id>/playerboxscores/extended`; from this pull on it also has assists, steals, blocks, field goals made, threes, free throws made and `home`).

    python notebooks/key_numbers.py data/synergy/key_numbers_balkan_2026-12-15

writes `weekly/games/2026-12-15/key_numbers.md`.

Files: see `data/synergy/key_numbers_virtus-bologna_2026-11-22/README.md`.
