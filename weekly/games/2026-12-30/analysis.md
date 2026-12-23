title: 
reviewed: no
generated: 4595370f80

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

# Bosna Bh Telecom Sarajevo vs BC Roma

{{ header }}

{{ more_analysis }}

## Key points

Based on the data only: EuroCup, 11 games each (Synergy pull of 23 Dec 2026, ranks over the 32 EuroCup teams; official EuroCup box scores and play-by-play for the automatic tables). Bosna's domestic league games are not in the numbers.

- ==Bosna is 4-7, seventh of the group==, one win behind BC Roma (5-6); two of the four wins are against Bahcesehir, the group leader: [standings](#eurocup-so-far-results-and-standings).
- ==The offense is 12th in points per possession, the defense 14th==: [team comparison](#bc-roma-and-bosna-compared).
- ==Half of the shots are at the rim and a third are threes==, the 2nd highest and 2nd lowest shares of the 32: [shot selection](#shot-selection).
- ==The roll man is 2nd of the 32 in points per possession==, with Perry and Popovic: [offense](offense_tendencies.html#play-types-and-sets).
- ==The two teams that lose the ball most in the EuroCup==: [team comparison](#bc-roma-and-bosna-compared).
- ==Perry (17.4 points) and Browne did not play the last game; Pipes missed the one before==: [roster](#roster-starting-five-and-bench).
- Bosna won the first game 85-80 in Rome on 27 Oct. Where this one is decided: [what to expect](#what-to-expect).

## EuroCup so far: results and standings

- Bosna is 4-7 (7th of 8 in the group); BC Roma is 5-6 (3rd, on five wins like Manresa, Lietkabelis and Ulm).
- At home 2-3: wins against Bahcesehir (86-77) and Lietkabelis (91-84); losses to PAOK (72-75), Botevgrad (69-78) and Ulm (84-91).
- Away 2-4: the wins at BC Roma (85-80) and at Bahcesehir (95-93, 22 Dec).
- Last five: lost at Manresa 82-86, beat Lietkabelis 91-84, lost at PAOK 71-92, lost to Ulm 84-91, won at Bahcesehir 95-93.

<!-- more -->

Both teams played their last EuroCup game on 22 Dec (Bosna at Bahcesehir, BC Roma against Manresa, 85-68).

- Bahcesehir is 9-2: its two losses are the two games against Bosna.
- **First game, 27 Oct in Rome: Bosna 85-80.** Perry 25 points (9 of 11 at the line), Pipes 17, Browne 13 in 30 minutes. Bosna shot 28 free throws (25 made), BC Roma 16 (13). BC Roma made 11 of 38 from three and lost the ball 15 times (Bosna 11). For BC Roma: Olynyk 17 points, Mannion and Stevenson 16.
- That game is Bosna's best on defense in the EuroCup: 0.82 points per possession allowed ([defense](defense_tendencies.html#defensive-scheme)).

{{ standings }}

{{ figure: 01_results_timeline }}

## BC Roma and Bosna compared

- **Offense**: Bosna scores 0.97 points per possession (12th of 32), BC Roma 0.95 (18th). Bosna makes 36.4% of its threes (10th) on few attempts; BC Roma 30.9% (26th) on many.
- **Defense**: BC Roma allows 0.93 (8th), Bosna 0.95 (14th). Both hold opponents to low three-point percentages: 29.4% for Bosna (2nd), 31.1% for BC Roma (3rd).
- **Turnovers**: the two highest rates of the 32. BC Roma loses the ball on 18.9% of its possessions, Bosna on 18.7%. Neither forces many (21st and 22nd).
- **Rebounds**: Bosna is 31st in offensive rebounds (22.3% of the available) and 27th in defensive ones; BC Roma 26th and 31st.
- **Free throws**: both in the top five for attempts (38 per 100 shots) and the top three for percentage (81%).
- **Pace**: 84 possessions a game for Bosna (28th), 89 for BC Roma (9th).

<!-- more -->

Synergy, EuroCup, 11 games each; rank over the 32 teams, 1 = best for the team unless the row says otherwise.

| | Bosna | Rank (32) | BC Roma | Rank (32) |
|---|---:|---:|---:|---:|
| Points per 100 possessions | 96.6 | 12 | 94.6 | 18 |
| Effective field-goal % | 54.1% | 11 | 52.8% | 17 |
| Two-point % | 53.8% | 18 | 58.2% | 5 |
| Three-point % | 36.4% | 10 | 30.9% | 26 |
| Catch-and-shoot three-point % | 37.3% | 15 | 33.2% | 22 |
| Share of shots from three (1 = highest) | 33.3% | 31 | 45.6% | 6 |
| At the rim % | 61.1% | 20 | 63.7% | 10 |
| Turnovers per 100 possessions | 18.7 | 31 | 18.9 | 32 |
| Free-throw attempts per 100 shots | 38.3 | 5 | 38.5 | 4 |
| Free-throw % | 80.5% | 3 | 80.7% | 1 |
| Offensive rebounds, share of the available | 22.3% | 31 | 26.6% | 26 |
| Assisted field goals | 67.3% | 5 | 66.9% | 7 |
| Possessions per game (1 = highest) | 84.1 | 28 | 88.5 | 9 |
| Points allowed per 100 possessions | 94.9 | 14 | 92.9 | 8 |
| Opponents' effective field-goal % | 50.7% | 7 | 50.5% | 6 |
| Opponents' three-point % | 29.4% | 2 | 31.1% | 3 |
| Opponents' at the rim % | 64.0% | 22 | 62.3% | 17 |
| Turnovers forced per 100 possessions | 14.4 | 22 | 14.4 | 21 |
| Defensive rebounds, share of the available | 68.5% | 27 | 65.8% | 31 |
| Opponents' free-throw attempts per 100 shots | 26.9 | 4 | 29.2 | 7 |
| Steals per game | 6.2 | 25 | 5.7 | 28 |

{{ comparison }}

{{ figure: 09_basic_stats }}

- The automatic table uses the official box scores, the table above Synergy: possessions and a few events are counted differently, so small differences are expected.
- Small sample: 11 games each. Half of the 32 teams have played 10 games, the other half 11.

## Roster, starting five and bench

- **Gholston and Hawkins** started all 11 games; **Atic, Talic and Perry** 8 each.
- **Perry and Browne did not play the last game** (22 Dec, at Bahcesehir): Popovic started at center and Talic at point guard.
- **Pipes did not play on 16 Dec**; he is the second scorer and has come off the bench in his last seven games.
- **Ten players between 15 and 24 minutes a game.**
- Check who is available.

<!-- more -->

- Minutes a game (official box scores): Perry 24.3 (10 games), Pipes 24.3 (10), Gholston 22.2, Talic 21.9, Atic 21.4, Vrabac 19.9, Hawkins 19.5, Browne 17.2 (10), Popovic 16.9 (9), Domask 15.0 (10), Banks 11.5 (6).
- Browne started the three games before the last one (18 Nov, 8 and 16 Dec); Pipes started the first three of the season.
- Without Perry (22 Dec): Popovic 22 minutes, Banks 18, Domask 18, Vrabac 19.
- Most used five-man units (Synergy, possessions in attack and points per 100 possessions scored minus allowed): Atic, Hawkins, Gholston, Talic, Perry 69 (+6); the same with Browne for Talic 63 (-18); Hawkins, Popovic, Gholston, Talic, Pipes 54 (-2).
- With and without (points per 100 possessions, scored minus allowed): with Pipes on the court +8, without him -5 (503 possessions on, 420 off). With Perry -8, without him +15 (511 on, 412 off). With Gholston -8, without him +14 (524 on, 399 off).

{{ roster }}

{{ figure: 02_starters_bench }}

{{ figure: 03_minutes }}

{{ figure: 11_starting_fives }}

{{ figure: 13_rotation_by_minute }}

## Shot selection

- ==48% of the shots are at the rim (2nd highest share of the 32)==: 187 of 306, 61% (20th).
- ==Threes are a third of the shots (31st in share) and 36.4% go in (10th)==: 78 of 214. From the corners 48% (4th), on 50 attempts.
- 38 free-throw attempts per 100 shots (5th), made at 81% (3rd).
- Who takes which shots: [individual tendencies](individual_tendencies.html#shot-attempts-3pt-paint-and-mid-range).

<!-- more -->

Synergy shot list, 643 field-goal attempts in 11 EuroCup games.

| Zone | Made / taken | % | Rank (32) | % allowed | Rank (32) |
|---|---:|---:|---:|---:|---:|
| At the rim | 187 / 306 | 61.1% | 20 | 64.0% | 22 |
| Rest of the paint | 10 / 30 | 33.3% | 26 | 35.7% | 11 |
| Mid-range | 34 / 93 | 36.6% | 19 | 44.5% | 30 |
| Corner three | 24 / 50 | 48.0% | 4 | 34.1% | 11 |
| Three above the break | 54 / 164 | 32.9% | 18 | 27.7% | 2 |

- 153 of the 214 threes are catch-and-shoot (37.3%, 15th); the ones tagged as open go in at 37% (25 of 68, 19th).
- Free throws (Synergy): 200 of 248. Perry 58 attempts (46 made), Pipes 37 (35), Popovic 32 (24), Gholston 26 (24), Talic 24 (19).

{{ figure: 04_scoring_sources }}

{{ figure: 05_shooting }}

{{ figure: 06_hot_spots }}


## Key players

- **Perry** (17.4 points, 6.5 rebounds, 24 minutes): roll man and post; 58 free throws in 10 games. He did not play the last game.
- **Pipes** (13.0 points, 3.0 assists): the pick-and-roll scorer off the bench, 19 of 44 from three, 35 of 37 at the line.
- **Popovic** (11.3 points in 17 minutes): 63% on twos, almost all as roll man or on cuts.
- **Gholston** (8.8 points) and **Atic** (7.6 points, 4.1 rebounds, 2.9 assists): the wings who also handle the ball.
- **Talic** (3.7 assists) and **Browne** (2.3): the point guards, both below 0.80 points per possession.
- **Hawkins** (6.4 points): 12 of 26 from three, 12 steals.
- Lines per player: [individual tendencies](individual_tendencies.html#key-points).

<!-- more -->

{{ figure: 07_key_players }}

{{ figure: 08_shot_distribution }}

{{ figure: 10_major_factors }}


## What to expect

From the numbers only (11 EuroCup games each, so tendencies, not predictions; ranks over the 32 teams, 1 = best, Synergy leaderboards and defensive pull of 23 Dec):

- **The 18th offense against the 14th defense**, and the 12th offense against the 8th defense ([comparison](#bc-roma-and-bosna-compared)).
- **Turnovers.** The two teams that lose the ball most; in the first game BC Roma lost it 15 times, Bosna 11.
- **The roll man.** Bosna's is 2nd in points per possession (1.31) on 11% of its possessions (2nd highest share); BC Roma's defense on him is 20th (1.10).
- **BC Roma's threes.** 46% of its shots (6th highest share) at 30.9% (26th), against the 2nd lowest percentage allowed; 11 of 38 in the first game. Bosna's defense on spot-ups is 25th all the same (1.02).
- **Free throws.** Both teams get to the line (4th and 5th) and both defenses keep opponents off it (4th and 7th); in the first game Bosna shot 28, BC Roma 16.
- **Second chances.** Bosna allows 1.27 points per put-back (28th) on the 3rd highest share of possessions; BC Roma is 26th in offensive rebounds.

<!-- more -->

- **Bosna's ball handler.** 27th in points per possession (0.75), with a turnover on 26% of the possessions (3rd highest rate); BC Roma's defense on him is 11th and forces a turnover on 23%.
- **BC Roma's ball handler.** 13th (0.87); Bosna's defense on him is 14th (0.84).
- **The fast break.** Bosna loses the ball on 24% of its transition possessions (the highest rate of the 32) and is 28th in points; BC Roma's transition defense is 6th. The other way: BC Roma 16th, Bosna's defense 17th.
- **Spot-ups.** BC Roma's most frequent play (25% of the possessions), 23rd in points per possession, with the highest turnover rate of the 32 on it (13%).
- **At the rim.** Bosna takes the 2nd highest share of its shots there; BC Roma allows 62% (17th).
- **Post-ups.** Bosna posts up on 6% of its possessions and is 30th (0.59).
- **Cuts.** Bosna's defense is 1st (0.81); BC Roma's cuts are 28th.
- **Rebounds.** Bosna is 31st on the offensive glass, BC Roma 31st on the defensive one.
- All the play-type numbers: [offense](offense_tendencies.html#play-types-and-sets) and [defense](defense_tendencies.html#what-they-allow).

### Metrics to check during/after the game

- Turnovers of both teams, and the points that follow.
- Points per possession of Bosna's roll man; Perry's and Popovic's shots at the rim.
- BC Roma's three-point attempts and percentage; open or guarded.
- Free-throw attempts on both sides.
- BC Roma's offensive rebounds and put-back points.
- Bosna's turnovers out of the pick-and-roll and in transition.
- Whether Perry, Browne and Pipes play, and who starts at center.

### Other checks

- The samples are small (11 games); Popovic has 9 games, Banks 6.
- Synergy data: `data/synergy/bosna_2026-12-30/README.md`, `data/synergy/defense_bosna_2026-12-30/` and `data/synergy/key_numbers_bosna_2026-12-30/README.md`. The pull before the first game is `data/synergy/bosna_2026-10-27/` (4 games).
- Synergy and the official box scores count possessions and a few events differently, so small differences between tables are expected.
- Quick numbers on one page: [key numbers](key_numbers.html).

### Clips suggested

Quarter and time left on the clock, last three games (at PAOK 8 Dec, Ulm 16 Dec, at Bahcesehir 22 Dec). From the Synergy shot list, not yet checked on film.

- **Perry, every shot** (13 of 22; he did not play on 22 Dec). At PAOK: Q1 8:11 (miss), Q1 5:10, Q1 3:40, Q2 4:38, Q3 3:52, Q3 2:23 (miss), Q4 5:04, Q4 3:50 (miss), Q4 3:04, Q4 0:51. Ulm: Q1 8:16 (miss), Q1 7:41, Q1 5:10 (miss), Q1 3:32, Q1 2:38, Q1 2:02 (miss), Q2 5:18 (miss), Q2 4:38 (miss), Q2 4:34, Q2 3:31 (miss), Q3 2:32, Q4 4:54.
- **Popovic, every shot** (16 of 23). At PAOK: Q1 0:17, Q2 9:22, Q2 7:41, Q2 3:05 (miss), Q2 0:25, Q3 8:38, Q3 7:19, Q4 6:27. Ulm: Q2 9:48 (miss), Q2 9:35, Q2 7:32 (miss), Q2 6:40 (miss), Q3 9:40, Q3 7:39, Q3 6:03, Q4 9:23. At Bahcesehir: Q1 7:57 (miss), Q1 7:17, Q2 5:33 (miss), Q2 4:56, Q2 4:04, Q2 3:01, Q3 5:49 (miss).
- **Pipes's own shots out of the pick-and-roll** (4 of 8; he did not play on 16 Dec). At PAOK: Q2 5:30, Q2 2:44 (miss), Q3 7:54 (miss), Q3 0:33 (miss). At Bahcesehir: Q1 1:51, Q2 8:31, Q4 7:04, Q4 2:58 (miss).
- What Bosna's defense gives up: [clips on the defense page](defense_tendencies.html#clips).
