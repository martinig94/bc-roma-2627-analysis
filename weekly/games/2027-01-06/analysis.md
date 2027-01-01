title: 
reviewed: no
generated: 4a4a37daae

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

# BC Roma vs Paok Thessaloniki

{{ header }}

{{ more_analysis }}

## Key points

Based on the data only: EuroCup, 12 games each (Synergy pulls and leaderboards of 1 Jan 2027, ranks over the 32 EuroCup teams; official EuroCup box scores and play-by-play for the automatic tables). PAOK's Greek league games are not in the numbers.

- ==PAOK is 9-3, second in the group==; six wins in a row ended with the home loss to Bahcesehir on 29 Dec: [standings](#eurocup-so-far-results-and-standings).
- ==The 7th offense and the 19th defense==, against BC Roma's 18th offense and 8th defense: [team comparison](#bc-roma-and-paok-compared).
- ==The best two-point percentage of the EuroCup (61.4%)==, and 70% at the rim: [shot selection](#shot-selection).
- ==Osman (22.2 points) has not played since the first game against BC Roma==; Anderson arrived on 8 Dec: [roster](#roster-starting-five-and-bench).
- ==Tyree scores 18.7 points in 22 minutes==: [key players](#key-players).
- ==Opponents make 37.7% of their threes, the 2nd highest percentage allowed==, on few attempts: [defense](defense_tendencies.html#what-they-allow).
- PAOK won the first game 113-111 on 3 Nov. Where this one is decided: [what to expect](#what-to-expect).

## EuroCup so far: results and standings

- PAOK is 9-3 (2nd of 8 in the group, one win behind Bahcesehir); BC Roma is 6-6, level with Ulm and Manresa.
- At home 5-1: the loss is the last game, 72-83 to Bahcesehir. Away 4-2: lost at Lietkabelis (86-95) and at Bahcesehir (81-84).
- Last five: won at Manresa 88-80, beat Bosna 92-71 and Lietkabelis 88-78, won at Ulm 81-77, lost to Bahcesehir 72-83.

<!-- more -->

PAOK's last EuroCup game is of 29 Dec (Bahcesehir); BC Roma's is of 30 Dec (at Bosna, 80-79), its third win in a row.

- **First game, 3 Nov in Thessaloniki: PAOK 113-111.** Tyree 27 points, Osman 25, Foster 20, Moore 13. PAOK had 25 assists and lost the ball 8 times, its lowest count of the 12 games.
- In that game BC Roma scored 1.34 points per possession, the most PAOK has allowed in the EuroCup ([defense](defense_tendencies.html#defensive-scheme)).
- The 72 points against Bahcesehir are PAOK's lowest score of the 12 games; 7 assists, like against Ulm on 21 Oct.

{{ standings }}

{{ figure: 01_results_timeline }}

## BC Roma and PAOK compared

- **Offense**: PAOK scores 1.01 points per possession (7th of 32), BC Roma 0.95 (18th). PAOK makes 61.4% of its twos (1st); both take 46% of their shots from three (3rd and 2nd highest share) and make few (32.4% and 31.0%).
- **Defense**: BC Roma allows 0.93 (8th), PAOK 0.96 (19th). PAOK allows 37.7% from three (31st), BC Roma 31.3% (3rd).
- **Turnovers**: BC Roma loses the ball on 18.6% of its possessions, the highest rate of the 32; PAOK forces the 3rd most (18.3%).
- **Rebounds**: PAOK is 14th on the offensive glass (29.7%) and 10th on the defensive one (72.1%); BC Roma 27th and 31st.
- **Free throws**: both get to the line (8th and 5th) and make them (79.5% and 81.2%); PAOK's defense allows 39 attempts per 100 shots (30th).
- **Pace**: 84 possessions a game for PAOK (28th), 88 for BC Roma (12th).

<!-- more -->

Synergy, EuroCup, 12 games each; rank over the 32 teams, 1 = best for the team unless the row says otherwise.

| | PAOK | Rank (32) | BC Roma | Rank (32) |
|---|---:|---:|---:|---:|
| Points per 100 possessions | 101.0 | 7 | 94.6 | 18 |
| Effective field-goal % | 55.5% | 8 | 52.7% | 15 |
| Two-point % | 61.4% | 1 | 58.1% | 5 |
| Three-point % | 32.4% | 22 | 31.0% | 26 |
| Catch-and-shoot three-point % | 36.2% | 17 | 32.7% | 22 |
| Share of shots from three (1 = highest) | 46.0% | 3 | 46.1% | 2 |
| At the rim % | 70.1% | 1 | 64.7% | 8 |
| Turnovers per 100 possessions | 15.8 | 17 | 18.6 | 32 |
| Free-throw attempts per 100 shots | 36.0 | 8 | 37.7 | 5 |
| Free-throw % | 79.5% | 6 | 81.2% | 1 |
| Offensive rebounds, share of the available | 29.7% | 14 | 26.3% | 27 |
| Assisted field goals | 55.0% | 31 | 67.2% | 6 |
| Possessions per game (1 = highest) | 84.2 | 28 | 88.1 | 12 |
| Points allowed per 100 possessions | 95.6 | 19 | 93.2 | 8 |
| Opponents' effective field-goal % | 54.8% | 26 | 50.4% | 7 |
| Opponents' three-point % | 37.7% | 31 | 31.3% | 3 |
| Opponents' at the rim % | 60.9% | 14 | 62.0% | 17 |
| Turnovers forced per 100 possessions | 18.3 | 3 | 14.2 | 24 |
| Defensive rebounds, share of the available | 72.1% | 10 | 66.8% | 31 |
| Opponents' free-throw attempts per 100 shots | 39.0 | 30 | 29.1 | 8 |
| Steals per game | 7.8 | 7 | 5.8 | 29 |

{{ comparison }}

{{ figure: 09_basic_stats }}

- The automatic table uses the official box scores, the table above Synergy: possessions and a few events are counted differently, so small differences are expected.
- Small sample: 12 games each, and half of PAOK's games were played with Osman ([roster](#roster-starting-five-and-bench)).

## Roster, starting five and bench

- **Osman** played the first six games (31 minutes, 22.2 points); his last one is the game against BC Roma on 3 Nov.
- **Anderson** arrived on 8 Dec: 4 games, 21 minutes; 29 minutes in the last one, the most of the team.
- **A ten-man rotation**: without Osman nobody averages more than 23 minutes.
- **Last game** (Bahcesehir): Anderson 29 minutes, Foster 27, Tyree 27, Alexander 25, Mitrou-Long 21, Gray 20, Calathes 20, Moore 15, Chougkaz 9, Hudgins 4.
- Check who is available.

<!-- more -->

- Minutes a game (Synergy game box scores): Gray 23.0, Tyree 22.4, Foster 22.1, Calathes 21.5, Anderson 20.8 (4 games), Alexander 20.4, Hudgins 16.8, Moore 16.8, Mitrou-Long 16.2, Chougkaz 14.0. Motiejunas 6.9 in 8 games, the last on 16 Dec.
- Hudgins played 32 minutes at Ulm and 4 against Bahcesehir; Mitrou-Long 4 and 21.
- The only five-man unit above 25 possessions includes Osman (Moore, Tyree, Osman, Gray, Calathes: 32 possessions, +16 points per 100 possessions).
- With and without (points per 100 possessions, scored minus allowed): with Alexander on the court +11, without him 0 (518 possessions on, 489 off). With Tyree +9, without him +1 (560 on, 447 off). With Gray +1, without him +10 (550 on, 457 off).

{{ roster }}

{{ figure: 02_starters_bench }}

{{ figure: 03_minutes }}

{{ figure: 11_starting_fives }}

{{ figure: 13_rotation_by_minute }}

## Shot selection

- ==70% at the rim, the best of the 32==: 197 of 281.
- Threes are 46% of the shots (3rd highest share) and 32.4% go in (22nd): 109 of 336. From the corners 48% (3rd), above the break 29% (27th).
- Mid-range shots are 11% of the attempts (30th in share).
- Free throws: 36 attempts per 100 shots (8th), made at 79.5% (6th).
- Who takes which shots: [individual tendencies](individual_tendencies.html#shot-attempts-3pt-paint-and-mid-range).

<!-- more -->

Synergy shot list, 730 field-goal attempts in 12 EuroCup games.

| Zone | Made / taken | % | Rank (32) | % allowed | Rank (32) |
|---|---:|---:|---:|---:|---:|
| At the rim | 197 / 281 | 70.1% | 1 | 60.9% | 14 |
| Rest of the paint | 15 / 32 | 46.9% | 5 | 45.7% | 25 |
| Mid-range | 30 / 81 | 37.0% | 18 | 40.8% | 24 |
| Corner three | 28 / 58 | 48.3% | 3 | 37.0% | 15 |
| Three above the break | 81 / 278 | 29.1% | 27 | 37.9% | 32 |

- 177 of the 336 threes are catch-and-shoot (36.2%, 17th); the ones tagged as open go in at 38% (41 of 109, 18th).
- Free throws (Synergy): 209 of 263. Osman 64 attempts (52 made) in 6 games, Tyree 58 (50), Foster 32 (23), Alexander 31 (25).
- Threes by game: from 5 of 18 (Ulm, 21 Oct) and 7 of 32 (at Bosna and against Lietkabelis) to 14 of 32 (BC Roma) and 13 of 31 (Bosna). Last three games: 7 of 32, 8 of 27, 7 of 30.

{{ figure: 04_scoring_sources }}

{{ figure: 05_shooting }}

{{ figure: 06_hot_spots }}


## Key players

- **Tyree** (18.7 points in 22 minutes): pick-and-rolls and isolations; 50 of 58 at the line. 27 points in the first game.
- **Foster** (13.1 points): 37 of 58 on twos; the second ball handler.
- **Alexander** (9.5 points, 5.8 rebounds): 42 of 50 on twos, 35 offensive rebounds, 12 blocks.
- **Calathes** (6.7 points, 6.1 assists): the passer; 9 of 33 from three.
- **Anderson** (8.2 points in 4 games): in the team since 8 Dec.
- **Osman** (22.2 points in 6 games): out since 3 Nov.
- Lines per player: [individual tendencies](individual_tendencies.html#key-points).

<!-- more -->

{{ figure: 07_key_players }}

{{ figure: 08_shot_distribution }}

{{ figure: 10_major_factors }}


## What to expect

From the numbers only (12 EuroCup games each, so tendencies, not predictions; ranks over the 32 teams, 1 = best, Synergy leaderboards and pulls of 1 Jan):

- **The 18th offense against the 19th defense**, and the 7th offense against the 8th defense ([comparison](#bc-roma-and-paok-compared)).
- **Turnovers.** BC Roma loses the ball more than any other team of the 32; PAOK forces the 3rd most and has 7.8 steals a game (7th).
- **BC Roma's threes.** PAOK allows the highest percentage of the 32 above the break (37.9%), but opponents take only 38% of their shots from three (5th lowest share); BC Roma takes 46% (2nd highest) and makes 31.0% (26th). 11 of 25 in the first game.
- **At the rim and on twos.** PAOK is 1st in both percentages; BC Roma allows 62% at the rim (17th) on the 5th lowest share of shots.
- **Second chances.** PAOK's put-backs are 1st in points per possession (1.51); BC Roma is 31st on the defensive glass and 29th against put-backs.
- **Free throws.** PAOK's defense allows the 3rd most attempts per shot; BC Roma is 5th in attempts and 1st in percentage (81.2%).

<!-- more -->

- **Isolations.** PAOK uses them more than any other team (9% of its possessions) for 0.92 points per possession (12th); BC Roma's defense on them is 4th (0.64) and forces the most turnovers.
- **PAOK's ball handler.** 24% of the possessions (2nd highest share), 16th in points (0.85), with a turnover on 21%; BC Roma's defense on him is 6th (0.78).
- **BC Roma's ball handler.** 16th (0.85); PAOK's defense on him is 17th (0.87).
- **Spot-ups.** BC Roma's most frequent play (26% of the possessions), 25th in points, with the highest turnover rate of the 32 on it; PAOK's defense on spot-ups is 25th (1.02).
- **Handoffs.** PAOK's defense on them is 31st (1.50, 36 possessions); BC Roma uses them on 4% of its possessions.
- **The fast break.** PAOK scores 1.27 (7th) on 12% of its possessions (22nd in share); BC Roma's transition defense is 5th. The other way: BC Roma 12th, PAOK's defense 4th, with a turnover forced on 18% (the highest rate).
- **Pace.** PAOK's opponents have the fewest possessions of the 32 (82 a game); BC Roma plays 88.
- **Assists.** 55% of PAOK's baskets are assisted (31st), 67% of BC Roma's (6th).
- All the play-type numbers: [offense](offense_tendencies.html#play-types-and-sets) and [defense](defense_tendencies.html#what-they-allow).

### Metrics to check during/after the game

- BC Roma's turnovers, and PAOK's points after them.
- BC Roma's threes: attempts and percentage, above the break.
- PAOK's percentage at the rim; Alexander's shots.
- PAOK's offensive rebounds and put-back points.
- Free-throw attempts on both sides.
- Points per possession of Tyree's pick-and-rolls and isolations.
- Whether Osman plays, and Anderson's minutes.

### Other checks

- The samples are small (12 games); Osman has 6 games, Anderson 4. The team numbers include Osman's six games.
- Synergy data: `data/synergy/paok_2027-01-06/README.md`, `data/synergy/defense_paok_2027-01-06/` and `data/synergy/key_numbers_paok_2027-01-06/README.md`. The pull before the first game is `data/synergy/paok_2026-11-03/` (5 games).
- Minutes come from the Synergy game box scores; starters are in the automatic figures.
- Synergy and the official box scores count possessions and a few events differently, so small differences between tables are expected.
- Quick numbers on one page: [key numbers](key_numbers.html).

### Clips suggested

Quarter and time left on the clock, last three games (Lietkabelis 16 Dec, at Ulm 23 Dec, Bahcesehir 29 Dec). From the Synergy shot list, not yet checked on film.

- **Tyree as pick-and-roll ball handler** (7 of 13). Lietkabelis: Q1 9:41, Q1 8:56, Q3 8:26 (miss). At Ulm: Q1 9:11, Q1 5:05, Q2 6:55 (miss), Q3 1:25 (miss). Bahcesehir: Q2 6:18 (miss), Q2 3:52, Q3 8:06 (miss), Q3 5:21, Q4 9:10, Q4 5:00 (miss).
- **Tyree's isolations** (4 of 9). Lietkabelis: Q2 4:57, Q4 8:21, Q4 6:39 (miss), Q4 5:19 (miss), Q4 2:37 (miss). At Ulm: Q2 3:57 (miss). Bahcesehir: Q1 6:32, Q4 8:29 (miss), Q4 7:50.
- **Alexander, every shot** (17 of 23). Lietkabelis: Q1 6:35, Q1 5:33 (miss), Q1 4:44, Q2 8:12 (miss), Q3 9:02 (miss), Q3 6:42, Q3 5:39, Q4 7:33. At Ulm: Q1 9:37 (miss), Q2 5:55, Q2 2:55, Q3 9:43, Q3 9:09, Q4 8:41, Q4 7:15, Q4 5:09, Q4 3:50 (miss), Q4 3:39. Bahcesehir: Q1 5:45, Q1 4:47 (miss), Q3 6:04, Q3 4:56, Q4 0:09.
- What PAOK's defense gives up: [clips on the defense page](defense_tendencies.html#clips).
