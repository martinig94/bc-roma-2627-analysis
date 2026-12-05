title: 
reviewed: no
generated: b8341eb20b

<!--
HOW TO EDIT THIS PAGE (this comment is not shown on the site)
- This file is yours: it is never overwritten. Reorder, delete or add sections and text freely.
- The lines like {{ comparison }} or {{ figure: 07_key_players }} are automatic blocks: they are filled in when the site is built
  and keep refreshing when the data changes. Delete a line to remove its block, move it to move the block.
- {{ pending }} is a grey box saying "This section will be filled when the game is reviewed". Replace it with your text (or your
  plots) when you write the section; a section without text and without a box is left out of the page.
- Your own plots and images: put the file in this folder (weekly/games/<date>/) and write ![caption](file.png).
  The Synergy plots (python notebooks/synergy_scouting_plots.py data/synergy/<folder>) go here by name:
  01b_team_radar_zscore_competition_only, 02_opponent_playtypes, 03_playtype_ppp_ref_vs_opp, 06_players_playtype_mix,
  04_players_volume_efficiency, 05_player_<name>_shot_profile (one per player), 07_lineups_usage_vs_ppp,
  08_lineups_offense_vs_defense, 09_lineups_style_profile.
- Highlight with ==text==. When you are done, set "reviewed: yes" at the top of the file.
Blocks of this page: {{ header }} {{ standings }} {{ comparison }} {{ roster }} {{ assists }} {{ turnovers }} {{ lineups }} {{ pending }} and
{{ figure: name }} for any generated image (01_results_timeline, 02_starters_bench, 03_minutes, 04_scoring_sources, 05_shooting,
06_hot_spots, {{ shot_charts }} (06b: one chart per player), 07_key_players, 08_shot_distribution, 09_basic_stats, 10_major_factors, 11_starting_fives, 13_rotation_by_minute: who is on the court at each minute, with the next options).
The three pages that go deeper (individual_tendencies.md, defense_tendencies.md, offense_tendencies.md, same folder) are linked at the top of this page ({{ more_analysis }}) when they exist: shot charts are on the individual page, play types, assists and turnovers on the offense page, what the team allows on the defense page.
- Every section has a short summary ("In short") and a "Details" drop-down: put an HTML comment holding the word more on its own line between the two. Each fact lives in one section; elsewhere link to it.
THE STRUCTURE OF THIS PAGE IS THE STANDARD FOR EVERY ANALYSIS (same sections, same order, summary then Details); only the content changes. Rules: .claude/skills/opponent-analysis/SKILL.md
-->

# BC Roma vs Napoli Basketball

{{ header }}

{{ more_analysis }}

[The story version of this analysis: the main findings, one screen at a time](story.html)

## Key points

Based on the data only: 9 LBA games each (Synergy and LBA box scores; ranks are within the LBA, 16 teams) plus Napoli's 8 EuroCup games (Synergy, pulled on 5 Dec 2026).

**The numbers stop at Serie A round 9 (22-23 Nov 2026).** Before 12 Dec both teams play again: Napoli has Serie A round 10 (home against Verona, 6 Dec) and a EuroCup game in the week of 9 Dec; BC Roma plays Trento (6 Dec) and Lietkabelis (9 Dec). This page has to be refreshed after those games.

- ==Napoli is second with 7-2 (+37)==, its losses at home to Milano and at Trento: [standings](#lba-so-far-results-and-standings).
- ==A top-three offense with the 11th defense of the league==: [team comparison](#bc-roma-and-napoli-compared).
- ==The best three-point shooting team in both its competitions==: [shot selection](#shot-selection).
- ==The defense forces the most turnovers and allows the most free throws in the LBA==: [defense](defense_tendencies.html#key-points).
- ==The most efficient transition offense in the LBA==: [offense](offense_tendencies.html#key-points).
- ==Half of the points come from the bench==, and Brown and Jakimovski have not played for weeks: [roster](#roster-starting-five-and-bench).
- Where the game is decided: [what to expect](#what-to-expect).

## LBA so far: results and standings

Napoli is 2nd with 7-2, two points behind Virtus Bologna; BC Roma is 14th with 2-7. Napoli won its first three games, lost 82-98 at home to Milano in round 4, won the next four (three of them by one or two points: 92-90 at Tortona, 91-89 at Scafati, 90-89 against Trieste) and lost 86-100 at Trento in round 9.

In the EuroCup Napoli is 7-1: seven wins in a row, then 79-91 at Bourg on 18 Nov.

<!-- more -->

In the LBA Napoli is 3-1 at home and 4-1 away.

{{ standings }}

{{ figure: 01_results_timeline }}

## BC Roma and Napoli compared

- Offense: the two are close and both in the top three in points per possession (BC Roma 2nd, Napoli 3rd; Synergy count), with the two best effective field-goal percentages of the league.
- Defense is the gap: Napoli is 11th in points allowed per possession, BC Roma 16th.
- Napoli's defense forces a turnover on 17.5% of the possessions (1st) and sends opponents to the line more than any other team (30.4 free-throw attempts a game).
- Pace: Napoli plays fewer possessions (87.6 a game, 13th) than BC Roma (92.6, 2nd).
- In the EuroCup Napoli's offense is 4th of 32 and its defense 12th.

<!-- more -->

Napoli in its two competitions (Synergy; rank within each competition, 1 = best):

| | Serie A, 9 games | Rank (16) | EuroCup, 8 games | Rank (32) |
|---|---:|---:|---:|---:|
| Points per possession | 1.05 | 3 | 1.03 | 4 |
| Effective field-goal % | 58.1% | 2 | 60.0% | 1 |
| Turnovers per possession | 14.3% | 10 | 16.8% | 24 |
| Three-point % | 39.8% | 1 | 41.7% | 1 |
| Free-throw % | 75.8% | 8 | 65.8% | 31 |
| Offensive rebounds, share of own misses | 32% | 7 | 24% | 30 |
| Points allowed per possession | 1.01 | 11 | 0.95 | 12 |
| Opponents' effective field-goal % | 54.3% | 11 | 52.7% | 17 |
| Turnovers forced per possession | 17.5% | 1 | 16.1% | 16 |
| Opponents' free-throw attempts per game | 30.4 | 16 | 21.9 | 20 |
| Defensive rebounds, share of opponents' misses | 70% | 8 | 71% | 18 |

BC Roma in Serie A, 9 games, same source: 1.07 points per possession (2nd), 59.1% effective field-goal percentage (1st), turnovers on 13.8% of the possessions (6th), 1.07 points allowed per possession (16th), opponents' effective field-goal percentage 57.6% (15th), turnovers forced on 13.0% (13th).

The automatic table below counts the LBA and the EuroCup together (17 games for each team).

{{ comparison }}

{{ figure: 09_basic_stats }}

## Roster, starting five and bench

LBA games only (9).

- Fixed starters: Dowtin and Tarczewski (9 of 9 games), Seljaas (8), then Faggian (6) and Ramsey (5 of the 7 games he has played, the first in round 3).
- Tarczewski starts and plays 10' a game; White (24'), Caruso (14') and, from round 6, Totè take the rest of the frontcourt minutes.
- ==The bench scores 49% of the points== (45 a game): Spissu (22' a game, never a starter), White (1 start), Caruso (never a starter).
- Dowtin and Seljaas play the most (27' a game each), then Ramsey (26').
- Brown (5 LBA games, 2 starts) last played on 28 Oct and Jakimovski (2 LBA games, both as starter) on 6 Oct, both in the EuroCup: check the availability before the game.

<!-- more -->

Brown has missed the last four LBA games and the last three EuroCup games; Jakimovski the last seven LBA games and the last six EuroCup games.

Minutes in the last two games (at Bourg in the EuroCup, 18 Nov / at Trento in the LBA, 21 Nov): Dowtin 30 / 27, Ramsey 30 / 28, White 27 / 21, Petrucelli 27 / 23, Spissu 24 / 24, Seljaas 17 / 21, Tarczewski 16 / 10, Faggian 9 / 18, Caruso 7 / 13, Totè 7 / 3, Sankare 5 / 12.

The automatic roster table below counts the LBA and the EuroCup together (17 games); the figures under it are LBA only.

{{ roster }}

{{ figure: 02_starters_bench }}

{{ figure: 03_minutes }}

{{ figure: 11_starting_fives }}

{{ figure: 13_rotation_by_minute }}

## Shot selection

Serie A, 9 games, 590 attempts (Synergy).

- ==Napoli makes 39.8% of its threes, the best mark of the league==; threes are 43% of its attempts (7th highest share).
- About 4 shots in 10 are taken at the rim (5th highest share) and 65% of them go in (4th).
- Mid-range is the weak zone: 14% of the attempts, 36% made (13th).
- Free throws: 0.32 attempts per field-goal attempt (12th), 76% made (8th).
- Who takes which shots: [individual tendencies](individual_tendencies.html#shot-charts-by-player).

<!-- more -->

Threes by area of the floor (Serie A): 29 of 66 from the corners (44%), 28 of 65 from the top (43%), 44 of 123 from the wings (36%).

Same shot mix in the EuroCup (8 games, 508 attempts), with a few more threes: 38% of the attempts at the rim (66% made), 12% mid-range (35%), 46% threes (41.7%, the best of the 32 teams). Free throws are made at 66% there (31st of 32).

The samples are small: 254 threes in Serie A, 235 in the EuroCup.

{{ figure: 04_scoring_sources }}

{{ figure: 05_shooting }}

{{ figure: 06_hot_spots }}


## Key players

Dowtin runs the offense (most possessions, 5.3 assists a game, almost half of his plays as pick-and-roll ball handler); Ramsey is the leading scorer (17.7 points in his 7 games); Spissu is the second creator, from the bench (5.0 assists); White and Caruso finish at the rim on cuts and rolls; Seljaas takes the most threes (49). Lines per player: [individual tendencies](individual_tendencies.html#key-points).

<!-- more -->

{{ figure: 07_key_players }}

{{ figure: 08_shot_distribution }}

{{ figure: 10_major_factors }}


## What to expect

From the numbers only (9 Serie A games each, so tendencies, not predictions):

- **Threes, both ways.** Napoli has the best three-point percentage of the league and BC Roma's defense allows the highest (39.6%); BC Roma's offense is 3rd in three-point percentage and Napoli's defense 11th.
- **BC Roma's spot-ups against Napoli's spot-up defense.** BC Roma is 2nd in points per possession on spot-ups; Napoli allows the second most (15th) and the highest percentage on catch-and-shoot jumpers.
- **Turnovers and pressure.** Napoli forces the most turnovers and presses more than any other team; BC Roma loses the ball on 13.8% of its Serie A possessions (6th lowest) but on 19.8% in the EuroCup (the highest of the 32 teams).
- **Free throws.** Napoli's defense allows the most free throws of the league; BC Roma's offense has the lowest free-throw rate (16th).
- **Transition.** Napoli is 1st in points per transition possession; BC Roma's defense is 14th against transition.
- **Pick-and-roll ball handler.** Napoli's ball handlers are 5th in points per possession; BC Roma's defense allows the most on that play (16th).

<!-- more -->

Other pairs of ranks (Serie A, play-type leaderboards of 5 Dec 2026):

- Isolations: BC Roma's offense is 1st in points per possession, Napoli's defense 12th. Both on few possessions (28 for BC Roma, 39 against Napoli).
- Cuts: Napoli's offense is 5th and uses them a lot (3rd highest share); BC Roma's defense is 3rd best against cuts.
- Put-backs: Napoli's offense is last in points per possession (16th), and BC Roma's defense is last against them (16th).
- Roll man: BC Roma's offense is 6th, Napoli's defense 10th; Napoli's offense is 5th, BC Roma's defense 7th.

### Metrics to check during/after the game

- Three-point attempts and percentage of both teams, and how many of BC Roma's catch-and-shoot threes are open.
- BC Roma's turnovers, above all against the press, and Napoli's points off them.
- Free-throw attempts of both teams.
- Napoli's transition possessions and points.
- Points of Napoli's bench (Spissu, White, Caruso).
- Whether Brown and Jakimovski play.

### Clips suggested

Quarter and time left on the clock, from the Synergy shot lists (Serie A), not yet checked on film. More clips by theme: [Napoli's offense](offense_tendencies.html#clips), [Napoli's defense](defense_tendencies.html#clips).

- **Napoli's transition scores.** At Scafati (8 Nov), fourth quarter: 6:02, 5:47 and 3:56 Ramsey, 2:04 Dowtin, 1:03 White, 0:28 Spissu. At Trento (21 Nov): Q2 5:47 and 3:39 Ramsey, Q2 5:10 Dowtin.
- **Napoli's threes off a pick-and-roll pass.** At Scafati: Q1 4:22 Ramsey, Q4 3:27 Spissu. Against Trieste (15 Nov): Q2 0:28 White, Q3 2:09 Seljaas, Q4 0:20 Spissu. At Trento: Q1 1:35 Petrucelli.
- **Open catch-and-shoot threes made against Napoli.** Against Trieste: Q1 4:20 and 3:44 Galloway, Q1 3:06 DeAngeli, Q1 2:35 Candussi, Q3 7:42 Galloway. At Trento: Q2 1:42 and Q3 4:21 Olivari, Q4 5:59 and 4:57 C. Brown (in transition). At Scafati: Q3 5:34 Offurum, Q3 1:37 McGruder, Q3 0:24 Moore.

### Other checks

- The samples are small (9 Serie A games, 8 EuroCup games). Serie A Synergy counts: pull of 5 Dec 2026, last game 21 Nov (`data/synergy/key_numbers_napoli_2026-12-12/README.md`); EuroCup, ranks over the 32 teams: `data/synergy/key_numbers_napoli_eurocup_2026-12-12/README.md`. The opposition is different, so the two competitions are shown side by side and never added together in the ranks.
- Synergy spells Seljaas "Seljas" and counts possessions its own way: its totals differ by a few units from the official LBA box scores (for example 254 three-point attempts against 255).
- The Key numbers tab ([key numbers](key_numbers.html)) covers Serie A only.
