# Synergy pull for the Key numbers tab: Acqua S.Bernardo Cantù (Serie A 2026-27), before Serie A round 13, home, Sun 27 Dec 2026

Pulled on 23 Dec 2026 with `synergy/key_numbers_pull.js` (Synergy web app API, logged in), **Serie A games only**: 755 field-goal attempts of Cantu, 16 teams of the competition, 12 games for Cantu; last game in the pull 2026-12-19. `box.csv` is the cumulative box of the team page, `box_games.csv` the player box scores of every game (`/api/games/<id>/playerboxscores/extended`, with assists, steals, blocks, field goals made, threes, free throws made and `home`).

    python notebooks/key_numbers.py data/synergy/key_numbers_cantu_2026-12-27

writes `weekly/games/2026-12-27/key_numbers.md`.

Files: see `data/synergy/key_numbers_virtus-bologna_2026-11-22/README.md`.
