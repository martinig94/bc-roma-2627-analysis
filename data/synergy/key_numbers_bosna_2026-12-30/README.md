# Synergy pull for the Key numbers tab: Bosna Bh Telecom Sarajevo (EuroCup 2026-27), before EuroCup, away, Wed 30 Dec 2026

Pulled on 23 Dec 2026 with `synergy/key_numbers_pull.js` (Synergy web app API, logged in), **EuroCup games only**: 643 field-goal attempts of Bosna, 32 teams of the competition, 11 games for Bosna; last game in the pull 2026-12-22. `box.csv` is the cumulative box of the team page, `box_games.csv` the player box scores of every game (`/api/games/<id>/playerboxscores/extended`, with assists, steals, blocks, field goals made, threes, free throws made and `home`).

    python notebooks/key_numbers.py data/synergy/key_numbers_bosna_2026-12-30

writes `weekly/games/2026-12-30/key_numbers.md`.

Files: see `data/synergy/key_numbers_virtus-bologna_2026-11-22/README.md`.
