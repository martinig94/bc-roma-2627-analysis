title: 
reviewed: no
generated: 7db298804d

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

# BC Roma vs Kids&Us Manresa

{{ header }}

{{ more_analysis }}

[The story version of this analysis: the main findings, one screen at a time](story.html)

## Key points

Based on the data only: EuroCup, 10 games each (Synergy pull of 18 Dec 2026, ranks over the 32 EuroCup teams; official EuroCup box scores and play-by-play for the automatic tables). Manresa's Spanish league games are not in the numbers.

- ==Manresa is 5-5, fourth of the group==, one win ahead of BC Roma (4-6), after three losses in a row: [standings](#eurocup-so-far-results-and-standings).
- ==The offense is 26th in points per possession, the defense 14th==: [team comparison](#bc-roma-and-manresa-compared).
- ==It presses on 28% of the possessions, the highest share of the 32, and forces the 2nd most turnovers==: [defense](defense_tendencies.html#defensive-scheme).
- ==The pick-and-roll ball handler scores 1.03 points per possession against it, the most of the 32==: [defense](defense_tendencies.html#what-they-allow).
- ==Allen scores 21.7 points a game in 6 games==; he did not play the first game with BC Roma: [key players](#key-players).
- ==Notae and Agbo did not play the last game, Tamba the last two, Minchev has not played since 10 Nov==: [roster](#roster-starting-five-and-bench).
- Manresa won the first game 108-88 at home on 20 Oct. Where this one is decided: [what to expect](#what-to-expect).

## EuroCup so far: results and standings

- Manresa is 5-5 (4th of 8 in the group); BC Roma is 4-6 (5th).
- Four wins in a row from 20 Oct to 10 Nov (BC Roma, at Balkan, at Lietkabelis, Bosna), then three losses: PAOK 80-88, at Ulm 73-91, Bahcesehir 65-77.
- At home 3-2, away 2-3. Point difference -4 (835-839).
- In the last two games Manresa scored 73 and 65 points, its two lowest totals.

<!-- more -->

The last EuroCup game in the data is of 15 Dec for both teams (Manresa against Bahcesehir, BC Roma at Balkan).

- All results: at PAOK 78-93, Ulm 101-89, at Bahcesehir 88-100, BC Roma 108-88, at Balkan 76-65, at Lietkabelis 80-66, Bosna 86-82, PAOK 80-88, at Ulm 73-91, Bahcesehir 65-77.

{{ standings }}

{{ figure: 01_results_timeline }}

## BC Roma and Manresa compared

- **Offense**: Manresa scores 0.92 points per possession (26th of 32), BC Roma 0.94 (18th). The two shoot the three alike: 30.6% (26th) and 30.7% (25th), on 44% and 45% of the shots.
- **Defense**: close in points allowed per possession (0.95, 14th, and 0.95, 17th), in different ways. Manresa forces 19.4 turnovers per 100 possessions (2nd) and allows a 54.9% effective field-goal percentage (27th); BC Roma forces 14.3 (22nd) and allows 51.7% (12th).
- **Turnovers**: BC Roma loses the ball most in the EuroCup (19.3 per 100 possessions, 32nd); Manresa is 27th (17.1).
- **Rebounds**: Manresa takes 34.0% of its own misses (2nd), BC Roma 27.9% (22nd). On the defensive glass both are low: 70.0% (23rd) and 66.9% (31st).
- **Pace**: both play fast, 90 possessions a game (5th) and 89 (8th).

<!-- more -->

Synergy, EuroCup, 10 games each; rank over the 32 teams, 1 = best for the team unless the row says otherwise.

| | Manresa | Rank (32) | BC Roma | Rank (32) |
|---|---:|---:|---:|---:|
| Points per 100 possessions | 92.1 | 26 | 94.1 | 18 |
| Effective field-goal % | 52.0% | 20 | 52.9% | 16 |
| Three-point % | 30.6% | 26 | 30.7% | 25 |
| Catch-and-shoot three-point % | 31.2% | 27 | 32.0% | 23 |
| Share of shots from three (1 = highest) | 43.6% | 9 | 45.2% | 7 |
| At the rim % | 65.7% | 7 | 63.2% | 13 |
| Turnovers per 100 possessions | 17.1 | 27 | 19.3 | 32 |
| Free-throw attempts per 100 shots | 32.6 | 20 | 37.7 | 6 |
| Free-throw % | 72.2% | 23 | 81.4% | 2 |
| Offensive rebounds, share of the available | 34.0% | 2 | 27.9% | 22 |
| Assisted field goals | 66.1% | 7 | 65.7% | 8 |
| Possessions per game (1 = highest) | 90.1 | 5 | 88.7 | 8 |
| Points allowed per 100 possessions | 94.9 | 14 | 95.5 | 17 |
| Opponents' effective field-goal % | 54.9% | 27 | 51.7% | 12 |
| Opponents' three-point % | 36.0% | 26 | 31.3% | 6 |
| Opponents' at the rim % | 61.4% | 15 | 65.4% | 25 |
| Turnovers forced per 100 possessions | 19.4 | 2 | 14.3 | 22 |
| Defensive rebounds, share of the available | 70.0% | 23 | 66.9% | 31 |
| Opponents' free-throw attempts per 100 shots | 32.5 | 15 | 29.9 | 7 |
| Steals per game | 7.3 | 10 | 8.7 | 2 |

{{ comparison }}

{{ figure: 09_basic_stats }}

- The automatic table uses the official box scores, the table above Synergy: possessions and a few events are counted differently, so small differences are expected.
- Small sample: 10 games each.

## Roster, starting five and bench

- **Eleven different starters in the last five games.** Allen, Benitez and Ongenda started the last two; with them Scuka and Villar at Ulm, Kolenda and Vila against Bahcesehir.
- **Allen** (26.7 minutes) played the first three games, missed five (13 Oct to 10 Nov) and is back since 18 Nov: 24, 25 and 15 points.
- **Notae** played 7 minutes at Ulm and did not play against Bahcesehir. **Agbo** did not play the last game, **Tamba** the last two; **Beaufort** did not enter the last one.
- **Minchev** has not played since 10 Nov. **Mobley** has played 3 games since 10 Nov, **Scuka** 4 since 4 Nov. **Villar** missed five games and is back in the last two (16 and 22 minutes).

<!-- more -->

- Minutes a game: Allen 26.7 (6 games), Benitez 22.6 (7), Ongenda 21.7, Notae 19.9 (9), Agbo 19.2 (6), Villar 18.8 (5), Mobley 18.7 (3), Oriola 17.9 (8), Vila 17.3 (9), Kolenda 17.0, Bassas 17.0 (8), Scuka 15.8 (4). No player averages 27 minutes.
- Ongenda and Kolenda are the only two who played all 10 games.
- Most used five-man units (Synergy, possessions in attack and points per 100 possessions scored minus allowed): Villar, Notae, Allen, Agbo, Ongenda 35 (+37, the starting five of the first two games); Benitez, Notae, Allen, Vila, Oriola 16 (+72); Bassas, Kolenda, Vila, Tamba, Ongenda 13 (-46). Manresa has used 246 different fives, so every unit is a small sample.
- With and without (points per 100 possessions, scored minus allowed): Oriola +9 on the court, -10 off (335 possessions on); Vila +6 and -9; Notae +3 and -9. At the other end Bassas -16 on, +3 off; Kolenda -12 and +4. Tamba has the largest gap (+17 and -9) on 206 possessions.

{{ roster }}

{{ figure: 02_starters_bench }}

{{ figure: 03_minutes }}

{{ figure: 11_starting_fives }}

{{ figure: 13_rotation_by_minute }}

## Shot selection

- ==Threes are 44% of the shots (9th highest share) and 30.6% go in (26th)==: 87 of 284.
- 41% of the attempts are at the rim (174 of 265, 66%, 7th); 11% are mid-range (24 of 74, 32%, 27th).
- Free throws: 33 attempts per 100 shots (20th), 72% made (23rd).
- Who takes which shots: [individual tendencies](individual_tendencies.html#shot-attempts-3pt-paint-and-mid-range).

<!-- more -->

Synergy shot list, 651 field-goal attempts in 10 EuroCup games.

| Zone | Made / taken | % | Rank (32) | % allowed | Rank (32) |
|---|---:|---:|---:|---:|---:|
| At the rim | 174 / 265 | 65.7% | 7 | 61.4% | 15 |
| Rest of the paint | 10 / 28 | 35.7% | 22 | 37.1% | 13 |
| Mid-range | 24 / 74 | 32.4% | 27 | 45.4% | 31 |
| Corner three | 21 / 71 | 29.6% | 28 | 44.7% | 27 |
| Three above the break | 66 / 213 | 31.0% | 23 | 33.7% | 19 |

- 215 of the 284 threes are catch-and-shoot (67 made, 31.2%, 27th).
- Free throws (Synergy): 153 of 212. Allen 46 attempts (34 made) in 6 games, Ongenda 40 (30), Oriola 33 (23), Kolenda 21 (16).

{{ figure: 04_scoring_sources }}

{{ figure: 05_shooting }}

{{ figure: 06_hot_spots }}


## Key players

- **Allen** (21.7 points, 3.8 rebounds, 26.7 minutes in 6 games): the scorer, 12 of 28 from three and 7.7 free throws a game.
- **Benitez** (12.1 points, 4.9 assists): the point guard; 24 points in the first game with BC Roma.
- **Notae** (11.9 points, 2.9 assists): the guard who shoots most threes (17 of 58) and steals most balls (17). Did not play the last game.
- **Ongenda** (11.2 points, 5.7 rebounds, 1.8 blocks): the center, 41 of 64 from the field, all twos.
- **Oriola** (10.9 points in 17.9 minutes): 27 of 33 on twos, the roll man; 19 points in the first game.
- Lines per player: [individual tendencies](individual_tendencies.html#key-points).

<!-- more -->

{{ figure: 07_key_players }}

{{ figure: 08_shot_distribution }}

{{ figure: 10_major_factors }}


## What to expect

From the numbers only (10 EuroCup games each, so tendencies, not predictions; ranks over the 32 teams, 1 = best, Synergy pulls of 18 Dec):

- **The ball against the press.** Manresa presses on 28% of the possessions (the highest share of the 32) and forces 19.4 turnovers per 100 possessions (2nd); BC Roma loses 19.3 (32nd). BC Roma had 24 turnovers in the first game.
- **BC Roma's ball handler.** Manresa allows 1.03 points per possession to the pick-and-roll ball handler (32nd of 32), on 23% of the possessions it defends; BC Roma's ball handler is 7th (0.90). The roll man is the other half: Manresa is 3rd against him, BC Roma's is 14th.
- **Cuts and the rim.** Manresa allows 1.44 points per cut (29th) and opponents take 43% of their shots at the rim against it (5th highest share); BC Roma's cuts are 26th.
- **The open three.** Opponents shoot few threes against Manresa (36% of the shots, the lowest share of the 32) and make 36.0% (26th); 46% when the catch-and-shoot three is tagged as open (30th). BC Roma takes 45% of its shots from three (7th) and makes 30.7% (25th).
- **Manresa's offensive rebounds.** Manresa takes 34.0% of its own misses (2nd); BC Roma takes 66.9% of the defensive rebounds (31st) and allows 1.40 points per put-back, the most of the 32.

<!-- more -->

- **First game, 20 Oct at Manresa (108-88).** Manresa scored 1.20 points per possession, its highest of the ten games, with 13 of 34 from three and 26 assists. BC Roma lost the ball 24 times, the most by a Manresa opponent in the ten games. Allen did not play; Benitez scored 24, Ongenda 20, Oriola 19.
- **Manresa's ball handler.** The second most frequent play (19%) is 31st (0.68), with a turnover on 31% of the possessions, the highest rate of the 32; BC Roma's defense on it is 13th.
- **Manresa's spot-ups.** The most frequent play (24%), 28th (0.80); BC Roma's defense on it is 9th.
- **The fast break.** Manresa runs on 15% of the possessions (11th highest share) for 1.20 (14th); BC Roma's transition defense is 4th (1.05). The other way, BC Roma's transition is 22nd and Manresa's defense 12th.
- **Handoffs.** Manresa uses them more than all but one team (5% of the possessions) for 1.00 (7th), losing the ball on 28%; BC Roma's defense on them is 9th.
- **Off-screen plays.** BC Roma's defense is 31st (1.28 on 46 possessions); Manresa runs few (3%) for 0.93 (17th).
- **Free throws.** BC Roma goes to the line often (6th) and makes 81% (2nd); Manresa is 20th and 23rd.
- All the play-type numbers: [offense](offense_tendencies.html#play-types-and-sets) and [defense](defense_tendencies.html#what-they-allow).

### Metrics to check during/after the game

- BC Roma's turnovers, and how many against the press.
- Points of BC Roma's pick-and-roll ball handler, and of its roll man.
- BC Roma's cuts and shots at the rim.
- BC Roma's catch-and-shoot threes: attempts, percentage, open or guarded.
- Manresa's offensive rebounds and put-back points.
- Turnovers of Manresa's ball handlers (Benitez, Bassas, Notae, Allen).
- Allen's free throws and fast-break points.
- Who starts for Manresa, and whether Notae, Agbo and Tamba play.

### Other checks

- The samples are small (10 EuroCup games); Allen has 6 games, Agbo 6, Benitez 7, Villar 5, Scuka 4, Mobley 3.
- Manresa's Spanish league games are not in the numbers. Synergy data: `data/synergy/manresa_2026-12-22/README.md`, `data/synergy/defense_manresa_2026-12-22/` and `data/synergy/key_numbers_manresa_2026-12-22/README.md`.
- Synergy and the official box scores count possessions and a few events differently (830 against 835 points scored by Manresa), so small differences between tables are expected.
- The play-type ranks are those of the 32 teams after 10 games each, as in the Leaderboard tab of the site (pulled 18 Dec).
- Quick numbers on one page: [key numbers](key_numbers.html).

### Clips suggested

Quarter and time left on the clock, last three games (PAOK 18 Nov, at Ulm 9 Dec, Bahcesehir 15 Dec). From the Synergy shot list, not yet checked on film.

- **Allen to the basket and in transition** (17 of 26). PAOK: Q1 6:48 (miss), Q2 6:59 (miss), Q2 3:33, Q2 3:05, Q3 9:30, Q3 8:58 (miss), Q3 4:37 (miss), Q4 3:26 (miss), Q4 2:08. At Ulm: Q1 6:33 (miss), Q2 7:18, Q2 6:26, Q2 5:17, Q2 0:32, Q2 0:09 (miss), Q3 9:45, Q3 7:19, Q3 6:50, Q3 1:44, Q3 0:43, Q4 8:10. Bahcesehir: Q2 8:18 (miss), Q2 0:22 (miss), Q3 8:48, Q3 6:49, Q3 2:40.
- **Benitez's own shots out of the pick-and-roll** (3 of 11). PAOK: Q2 6:44 (miss), Q4 8:42 (miss). At Ulm: Q2 3:00, Q3 7:35 (miss), Q4 6:27. Bahcesehir: Q1 6:40 (miss), Q1 5:08 (miss), Q2 2:07 (miss), Q2 1:24, Q3 4:06 (miss), Q4 8:52 (miss).
- **Ongenda near the basket** (9 of 15). PAOK: Q1 6:27, Q1 1:34, Q4 0:24 (miss). At Ulm: Q1 0:22, Q2 2:18 (miss), Q3 4:43 (miss), Q4 6:55 (miss), Q4 5:54 (miss), Q4 4:57. Bahcesehir: Q1 8:03, Q1 6:09 (miss), Q1 6:07, Q3 2:11, Q4 4:13, Q4 3:29.
- What Manresa's defense gives up: [clips on the defense page](defense_tendencies.html#clips).
