title: 
reviewed: no
generated: 516b885e2f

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

# BC Roma vs Dolomiti Energia Trentino

{{ header }}

{{ more_analysis }}

[The story version of this analysis: the main findings, one screen at a time](story.html)

## Key points

Based on the data only: 9 LBA games each (Synergy and LBA box scores; ranks are within the LBA) plus Trento's 8 EuroCup games (Synergy, pulled on 5 Dec 2026).

- ==Trento is 9th with 4-5 (-21)==, one win in its last five games: [standings](#lba-so-far-results-and-standings).
- ==The best defense of the league by points allowed per possession, with the 13th offense==: [team comparison](#bc-roma-and-trento-compared).
- ==In the EuroCup the defense is 10th of 32 and the offense 26th==: [team comparison](#bc-roma-and-trento-compared).
- ==Half of Trento's shots are threes==: [shot selection](#shot-selection).
- ==It runs more than any team of the league and loses the ball more than any team==: [offense](offense_tendencies.html#key-points).
- ==Olivari is the scorer, Darius Brown the passer==: [key players](#key-players).
- ==Bayehe and Medina Bouza did not play the last game==: [roster](#roster-starting-five-and-bench).
- Where the game is decided: [what to expect](#what-to-expect).

## LBA so far: results and standings

Trento is 9th with 4-5, level on points with Udine, Trieste and Tortona; BC Roma is 14th with 2-7. Trento won three of its first four games (at Reggio Emilia, at Udine, Varese at home), lost the next four (at Scafati, 62-88 at home to Maxima Roma, 86-88 at Milano, 75-88 at home to Virtus Bologna) and beat Napoli 100-86 at home in round 9. It is 2-2 away; BC Roma is 2-2 at home.

In the EuroCup Trento is 3-5 (Synergy game list); its last game there was a 95-83 home win over Neptunas on 18 Nov.

<!-- more -->

{{ standings }}

{{ figure: 01_results_timeline }}

## BC Roma and Trento compared

- Opposite profiles: Trento has the best defense and the 13th offense of the league by points per possession, BC Roma the 2nd offense and the last defense (Synergy count).
- Shooting is the gap on both ends: Trento's opponents have the lowest effective field-goal percentage of the league, BC Roma's offense the highest.
- Trento loses the ball more often than any other team and is last in defensive rebounding.
- Pace: BC Roma plays 92.6 possessions a game (2nd), Trento 88.9 (8th), in Synergy's count.
- Against EuroCup opponents the order is the same with lower ranks: defense 10th of 32, offense 26th.

<!-- more -->

Trento in its two competitions (Synergy; rank within each competition, 1 = best):

| | Serie A, 9 games | Rank (16) | EuroCup, 8 games | Rank (32) |
|---|---:|---:|---:|---:|
| Points per possession | 0.92 | 13 | 0.91 | 26 |
| Effective field-goal % | 51.2% | 12 | 50.4% | 25 |
| Turnovers per possession | 17.6% | 16 | 16.3% | 19 |
| Three-point % | 34.6% | | 34.0% | |
| Offensive rebounds, share of own misses | 29% | 12 | 33% | 5 |
| Points allowed per possession | 0.91 | 1 | 0.95 | 10 |
| Opponents' effective field-goal % | 49.2% | 1 | 51.6% | 9 |
| Turnovers forced per possession | 14.1% | 10 | 16.0% | 17 |
| Defensive rebounds, share of opponents' misses | 65% | 16 | 70% | 21 |

{{ comparison }}

{{ figure: 09_basic_stats }}

## Roster, starting five and bench

- Olivari has started all 9 games and plays the most (28' a game); Darius Brown and Charlie Brown have started 8 each, Mawugbe 7, Bayehe 6 of his 8.
- The last game (Napoli, 21 Nov) had a different five: Bertini and Niang started, Darius Brown came off the bench for the first time and Bayehe did not play.
- Medina Bouza started four games in a row (rounds 4 to 7) and has not played since: check his availability and Bayehe's before the game.
- The bench is Bigelow (21' a game, never a starter), Bertini (19', 7 games), Niang (18') and Forray (10').

<!-- more -->

Trento has two players named Brown: Darius Brown (number 0, point guard) and Charlie Brown (number 4, wing). Both have played all 9 LBA games, 26' a game each. The automatic table and figures below group players by surname, so they show a single Brown: the two added together, or only one of them.

EuroCup minutes a game (8 games, Synergy box): Olivari 29, Charlie Brown 27, Darius Brown 26, Bigelow 25, Bayehe 23 (7 games), Mawugbe 21, Niang 18, Bertini 18 (5 games), Medina Bouza 10 (6 games), Forray 9 (6 games).

{{ roster }}

{{ figure: 02_starters_bench }}

{{ figure: 03_minutes }}

{{ figure: 11_starting_fives }}

{{ figure: 13_rotation_by_minute }}

## Shot selection

- ==Half of the attempts are threes== (50%, 2nd highest share in the LBA), made at 35% (9th).
- About 1 shot in 3 is at the rim (32%, 14th) and it is finished at 59% (13th); mid-range is 12% of the attempts (36% made).
- Corner threes go in (33 of 66); from the wings and the top it is 66 of 220 (30%).
- Free throws: 0.36 attempts per field-goal attempt (8th); Olivari takes the most (44 of the team's 204), then Darius Brown (32) and Charlie Brown (29).
- Who takes which shots: [individual tendencies](individual_tendencies.html#shot-charts-by-player).

<!-- more -->

Same shot mix in the EuroCup (8 games, 548 attempts), with fewer threes: 36% of the attempts at the rim (61% made), 14% mid-range (27%), 45% threes (34%).

{{ figure: 04_scoring_sources }}

{{ figure: 05_shooting }}

{{ figure: 06_hot_spots }}


## Key players

Olivari is the scorer (21.6 points a game; 84 of his 137 attempts are threes); Darius Brown runs the offense (6.1 assists a game); Bigelow, off the bench, and Charlie Brown are the next scorers; Mawugbe (put-backs, rolls) and Bayehe finish inside. Lines per player: [individual tendencies](individual_tendencies.html#key-points).

<!-- more -->

In the figures below the two Browns appear as one player named Brown ([roster](#roster-starting-five-and-bench)).

{{ figure: 07_key_players }}

{{ figure: 08_shot_distribution }}

{{ figure: 10_major_factors }}


## What to expect

From the numbers only (9 LBA games each, so tendencies, not predictions):

- **BC Roma's shooting against the defense that allows the least.** BC Roma is 2nd in points per possession on spot-ups and Trento 6th in defending them; BC Roma's isolations are the best of the league on few possessions, Trento's isolation defense is 2nd.
- **The pick-and-roll ball handler, both ways.** It is Trento's worst play (last in points per possession, a turnover on more than one possession in four) and BC Roma's defense against it is also last. BC Roma's own ball handler is 6th, Trento's defense against it 5th.
- **Transition and turnovers.** Trento has the highest transition share of the league and is 3rd in efficiency; BC Roma's defense is 14th in transition. Trento has the highest turnover rate; BC Roma's defense is 13th in turnovers forced.
- **Threes.** Trento takes the 2nd highest share of threes; BC Roma's opponents make the highest percentage of the league (39.6%).
- **Offensive rebounds.** Trento is last in defensive rebounding and BC Roma 15th in offensive rebounding. On the other basket BC Roma allows the most points per put-back possession; Trento's put-backs are 2nd in efficiency but rare (14th in share).
- **Free throws.** BC Roma's offense is last in free-throw attempts per shot (0.26) and its defense 14th (0.40 allowed); Trento is 8th on offense and 10th on defense.

<!-- more -->

### Metrics to check during/after the game

- BC Roma's spot-up and isolation shots against Trento's defense: attempts, efficiency, who takes them.
- Trento's turnovers by ball handler (Charlie Brown, Darius Brown, Olivari) and BC Roma's points off them.
- Trento's transition possessions and points.
- Trento's three-point attempts and percentage; Olivari's threes off the dribble.
- Offensive rebounds and put-back points on both baskets.
- Free-throw attempts of both teams.
- Who starts for Trento (Darius Brown, Bayehe, Medina Bouza).

### Clips suggested

Game clock from the Synergy shot list (quarter and time remaining), last three LBA games: Napoli (21 Nov), Virtus Bologna (15 Nov), at Milano (8 Nov). Not yet checked on film.

**Trento's transition scores** (18 made of 32 attempts in the three games): vs Napoli Q2 6:53, Q4 5:59 and Q4 4:57 Charlie Brown, Q2 4:22 Mawugbe, Q3 6:31 and Q4 9:28 Olivari, Q4 3:56 Niang, Q4 0:01 Darius Brown; vs Virtus Bologna Q1 8:34 and Q2 9:21 Bayehe, Q2 0:35 Mawugbe, Q4 3:08 Olivari, Q4 1:15 Darius Brown; at Milano Q1 2:08 and Q3 3:56 Charlie Brown, Q4 5:21 Bayehe, Q4 3:34 Darius Brown, Q4 1:56 Olivari.

**Olivari's threes off the dribble** (3 made of 16 in the three games; 14 of 43 in the 9 games): vs Napoli Q1 8:57, Q1 8:48, Q2 7:24, Q3 6:00, Q4 8:11, Q4 0:40 (all missed); vs Virtus Bologna Q1 5:08, Q2 8:28, Q2 0:03 (all missed); at Milano Q1 4:27, Q3 3:07 and Q4 1:56 (made), Q1 5:04, Q2 5:43, Q2 3:02 and Q4 2:56 (missed).

More clips by theme: [Trento's offense](offense_tendencies.html#clips) and [Trento's defense](defense_tendencies.html#clips).

### Other checks

- The samples are small (9 LBA games). Synergy counts are those of the pulls of 5 Dec 2026, games up to 21-22 Nov (ranks over the 16 teams): `data/synergy/trento_2026-12-06/README.md`, `data/synergy/key_numbers_trento_2026-12-06/README.md`.
- EuroCup numbers (8 games, ranks over the 32 teams, last game 18 Nov): `data/synergy/key_numbers_trento_eurocup_2026-12-06/README.md`. The opposition is different, so the two competitions are shown side by side and never added together in the ranks.
- The figures and tables built from LBA box scores (standings, minutes, starters, shot charts, rotation) and the Key numbers tab cover the LBA only, and they do not separate the two Browns.
- Synergy counts turnovers and possessions its own way: its turnover rate (17.6% of possessions) is lower than the one of the automatic comparison table, which uses the LBA box scores. Ranks in the text are Synergy's.
