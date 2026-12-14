title: 
reviewed: no
generated: 4a896f389f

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

# Balkan Botevgrad vs BC Roma

{{ header }}

{{ more_analysis }}

[The story version of this analysis: the main findings, one screen at a time](story.html)

## Key points

Based on the data only: EuroCup, 9 games each (Synergy pull of 14 Dec 2026, ranks over the 32 EuroCup teams; official EuroCup box scores and play-by-play for the automatic tables). Balkan's domestic league games are not in the numbers.

- ==Balkan is 2-7, last of the group==, one win behind BC Roma (3-6): [standings](#eurocup-so-far-results-and-standings).
- ==The lowest-scoring offense of the EuroCup== (32nd of 32 in points per possession): [team comparison](#bc-roma-and-balkan-compared).
- ==One three in four goes in== (25.7%, 31st): [shot selection](#shot-selection).
- ==McCoy scores 20 points a game, twice the next player==; he did not play the first game in Rome: [key players](#key-players).
- ==The defense stops the pick-and-roll ball handler (3rd) and pays on the pass behind him==: [defense](defense_tendencies.html#what-they-allow).
- ==Edge has not played since 13 Oct, Mathon missed the last two games==: [roster](#roster-starting-five-and-bench).
- BC Roma won the first game 77-72 in Rome on 13 Oct. Where this one is decided: [what to expect](#what-to-expect).

## EuroCup so far: results and standings

- Balkan is 2-7 (8th of 8 in the group); BC Roma is 3-6 (7th).
- The two wins: at Bosna 78-70 (4 Nov) and Ulm at home 86-78 (17 Nov). At home 1-4, away 1-3.
- Three losses by 20 or more: Bahcesehir 61-100 at home and 68-108 away (8 Dec, the last game), PAOK 56-79 at home.
- Point difference -123 (627-750).

<!-- more -->

Balkan's last EuroCup game in the data is of 8 Dec (at Bahcesehir), BC Roma's of 9 Dec.

- All results: at Ulm 84-98, Bahcesehir 61-100, at BC Roma 72-77, Lietkabelis 57-64, Manresa 65-76, at Bosna 78-70, PAOK 56-79, Ulm 86-78, at Bahcesehir 68-108.

{{ standings }}

{{ figure: 01_results_timeline }}

## BC Roma and Balkan compared

- **Offense**: Balkan scores 0.82 points per possession (32nd of 32), BC Roma 0.95 (18th). Effective field-goal percentage 46.8% (31st) against 53.6% (12th).
- **Defense**: close in points allowed per possession (0.98, 24th, and 0.98, 21st). Balkan allows 36.5% from three (24th), BC Roma 33.0% (10th).
- **Turnovers**: the two teams that lose the ball most in the EuroCup (BC Roma 32nd, Balkan 31st) and the two with the most steals (BC Roma 9.1 a game, Balkan 8.8).
- **Rebounds**: Balkan takes 74.5% of the defensive rebounds (4th), BC Roma 66.7% (31st).
- **Pace**: Balkan plays slower, 85 possessions a game (28th) against 89 (9th).

<!-- more -->

Synergy, EuroCup, 9 games each; rank over the 32 teams, 1 = best for the team unless the row says otherwise.

| | Balkan | Rank (32) | BC Roma | Rank (32) |
|---|---:|---:|---:|---:|
| Points per 100 possessions | 81.7 | 32 | 94.5 | 18 |
| Effective field-goal % | 46.8% | 31 | 53.6% | 12 |
| Three-point % | 25.7% | 31 | 31.1% | 25 |
| Catch-and-shoot three-point % | 25.5% | 32 | 33.1% | 20 |
| Share of shots from three (1 = highest) | 36.2% | 26 | 46.8% | 2 |
| At the rim % | 59.2% | 24 | 65.1% | 9 |
| Turnovers per 100 possessions | 18.6 | 31 | 19.8 | 32 |
| Free-throw attempts per 100 shots | 24.9 | 31 | 37.5 | 6 |
| Free-throw % | 72.7% | 23 | 81.6% | 2 |
| Offensive rebounds, share of the available | 29.2% | 14 | 25.4% | 28 |
| Assisted field goals | 54.0% | 30 | 64.6% | 10 |
| Possessions per game (1 = highest) | 84.8 | 28 | 88.9 | 9 |
| Points allowed per 100 possessions | 98.3 | 24 | 97.6 | 21 |
| Opponents' effective field-goal % | 54.7% | 25 | 52.9% | 17 |
| Opponents' three-point % | 36.5% | 24 | 33.0% | 10 |
| Opponents' at the rim % | 61.9% | 17 | 66.1% | 26 |
| Turnovers forced per 100 possessions | 16.0 | 15 | 14.1 | 24 |
| Defensive rebounds, share of the available | 74.5% | 4 | 66.7% | 31 |
| Opponents' free-throw attempts per 100 shots | 32.4 | 16 | 30.7 | 10 |
| Steals per game | 8.8 | 2 | 9.1 | 1 |

{{ comparison }}

{{ figure: 09_basic_stats }}

- The automatic table uses the official box scores, the table above Synergy: possessions and a few events are counted differently, so small differences are expected.
- Small sample: 9 games each.

## Roster, starting five and bench

- **Toshkov, McCoy and Chomche** started the last five games; the other two places changed (Okwera, Bonilla, Grozev, Dimitrov).
- **Edge** (12.3 points in 31 minutes) played the first three games and none since 13 Oct. **Mathon** missed the last two.
- **McCoy** missed three of the first four games (3 minutes in all) and has played 30 or more in each of the last five. **Bonilla** has played since 20 Oct (6 games).
- **Okwera**'s minutes went down: 32 and 25 at the end of October, then 6, 10 and 8 in the last three. **Chomche** went up to 27 and 25 in the last two.

<!-- more -->

- Minutes a game: McCoy 29.4 (7 games), Toshkov 29.3, Bonilla 27.3 (6), Stoimenov 21.3, Okwera 18.1, Chomche 17.0, Dimitrov 16.6 (5), Ducas 16.1 (8), Mathon 15.5 (6), Ivanov 15.4 (8).
- Stoimenov (10.0 points) comes off the bench.
- Most used five-man units (Synergy, possessions in attack and points per 100 possessions scored minus allowed): Toshkov, Stoimenov, McCoy, Bonilla, Chomche 25 (-10); Edge, Stoimenov, McCoy, Okwera, Melikyan 23 (0); Toshkov, Stoimenov, McCoy, Okwera, Dimitrov 20 (+9). Balkan has used 146 different fives, so every unit is a small sample.
- With and without (points per 100 possessions, scored minus allowed): with Toshkov on the court -8, without him -38 (542 possessions on). Bonilla +22 between on and off, McCoy +8; Okwera -15, Ducas -16.

{{ roster }}

{{ figure: 02_starters_bench }}

{{ figure: 03_minutes }}

{{ figure: 11_starting_fives }}

{{ figure: 13_rotation_by_minute }}

## Shot selection

- ==Threes are 36% of the shots (26th highest share) and 25.7% go in (31st)==: 52 of 202.
- 38% of the attempts are at the rim (126 of 213, 59%, 24th); 19% are mid-range (39 of 107, 36%).
- Few free throws: 25 attempts per 100 shots (31st).
- Who takes which shots: [individual tendencies](individual_tendencies.html#shot-attempts-3pt-paint-and-mid-range).

<!-- more -->

Synergy shot list, 558 field-goal attempts in 9 EuroCup games.

| Zone | Made / taken | % | Rank (32) | % allowed | Rank (32) |
|---|---:|---:|---:|---:|---:|
| At the rim | 126 / 213 | 59.2% | 24 | 61.9% | 17 |
| Rest of the paint | 18 / 36 | 50.0% | 4 | 33.3% | 7 |
| Mid-range | 39 / 107 | 36.4% | 15 | 39.0% | 19 |
| Corner three | 16 / 57 | 28.1% | 29 | 47.1% | 30 |
| Three above the break | 36 / 145 | 24.8% | 31 | 33.1% | 16 |

- 141 of the 202 threes are catch-and-shoot (25.5%, the lowest of the 32).
- Free throws (Synergy): 105 of 146. McCoy and Stoimenov 23 attempts each (20 and 14 made), Chomche 19 (8 made), Toshkov 18 (16).

{{ figure: 04_scoring_sources }}

{{ figure: 05_shooting }}

{{ figure: 06_hot_spots }}


## Key players

- **McCoy** (20.4 points, 3.7 assists, 29.4 minutes): the scorer, 58% on twos and 7 of 27 from three.
- **Toshkov** (9.3 points, 2.7 assists): the point guard and the only regular who makes threes (12 of 30).
- **Stoimenov** (10.0 points off the bench): high volume, low percentages.
- **Chomche** (6.6 points, 5.7 rebounds in 17 minutes): 26 of 34 from the field, all near the basket; 8 of 19 at the line.
- **Bonilla** (7.3 points, 6.3 rebounds): the forward who runs; 0 of 6 from three.
- Lines per player: [individual tendencies](individual_tendencies.html#key-points).

<!-- more -->

{{ figure: 07_key_players }}

{{ figure: 08_shot_distribution }}

{{ figure: 10_major_factors }}


## What to expect

From the numbers only (9 EuroCup games each, so tendencies, not predictions; ranks over the 32 teams, 1 = best, Synergy leaderboards and defensive pull of 14 Dec):

- **The ball.** The two teams that lose it most and the two that steal it most ([comparison](#bc-roma-and-balkan-compared)). Balkan had 22 turnovers in the first game.
- **BC Roma's shooters.** BC Roma's spot-ups are 27% of its possessions and 24th in points per possession; Balkan's defense on spot-ups is 31st, and from the corners opponents make 47% of their threes (30th).
- **The pick-and-roll, two halves.** Balkan is 3rd against the ball handler and 30th against the roll man; BC Roma's ball handler is 10th, its roll man 14th.
- **The fast break.** Opponents run on 16% of the possessions against Balkan (2nd highest share) for 1.27 points (26th); BC Roma's transition is 16th, on 15% of its possessions.
- **The defensive glass.** Balkan is 4th in defensive rebounds and 2nd against put-backs; BC Roma is 28th in offensive rebounds. The other way, BC Roma allows the most points per put-back of the 32 and Balkan takes 29% of its own misses (14th).

<!-- more -->

- **First game, 13 Oct in Rome (BC Roma 77-72).** BC Roma made 4 of 26 threes and scored 0.79 points per possession, its lowest against Balkan's nine opponents. McCoy did not play; Edge played 30 minutes; Stoimenov scored 16.
- **Isolations.** Balkan's defense is 26th (1.05 on 41 possessions); BC Roma's isolations are 10th. BC Roma's defense on them is 7th, and Balkan isolates a lot (7% of its possessions, 3rd highest share) for 0.76.
- **Post-ups and handoffs.** Balkan's defense is 28th on both; BC Roma is 9th and 7th in attack.
- **Balkan's spot-ups.** The most frequent play (26%) and the least productive of the 32 teams; BC Roma's defense on it is 13th.
- **Balkan's ball handler.** 29th (0.75), a turnover on 26% of the possessions; BC Roma's defense on him is 18th.
- **Free throws.** BC Roma goes to the line often (6th) and makes 82% (2nd); Balkan rarely (31st).
- All the play-type numbers: [offense](offense_tendencies.html#play-types-and-sets) and [defense](defense_tendencies.html#what-they-allow).

### Metrics to check during/after the game

- Turnovers and steals of both teams.
- BC Roma's catch-and-shoot threes, attempts and percentage, and the corner ones.
- Points of BC Roma's roll man against points of its ball handler.
- BC Roma's fast-break possessions and points.
- McCoy's shots at the rim and his pick-and-roll possessions.
- Balkan's three-point percentage and who takes the threes.
- Offensive rebounds and put-back points of both teams.
- Who starts for Balkan, and whether Mathon and Edge play.

### Other checks

- The samples are small (9 EuroCup games); McCoy has 7 games, Bonilla 6, Edge 3.
- Balkan's domestic league games are not in the numbers. Synergy data: `data/synergy/balkan_2026-12-15/README.md`, `data/synergy/defense_balkan_2026-12-15/` and `data/synergy/key_numbers_balkan_2026-12-15/README.md`.
- Synergy and the official box scores count possessions and a few events differently (745 against 750 points allowed by Balkan), so small differences between tables are expected.
- Quick numbers on one page: [key numbers](key_numbers.html).

### Clips suggested

Quarter and time left on the clock, last three games (PAOK 10 Nov, Ulm 17 Nov, at Bahcesehir 8 Dec). From the Synergy shot list, not yet checked on film.

- **McCoy's own shots out of the pick-and-roll** (4 of 15). PAOK: Q1 9:44 (miss), Q2 5:05, Q2 3:07, Q2 2:23, Q3 0:58 (miss). Ulm: Q2 9:48 (miss), Q3 9:37 (miss), Q4 7:51. At Bahcesehir (0 of 7): Q2 9:46, Q3 8:07, Q3 7:35, Q3 4:54, Q3 1:55, Q4 7:52, Q4 1:59.
- **Toshkov's threes** (5 of 10). PAOK: Q2 7:01, Q3 6:49 (miss), Q4 1:28 (miss). Ulm: Q1 2:36, Q2 0:50, Q3 6:20 (miss), Q4 1:20. At Bahcesehir: Q1 1:07, Q2 2:28 (miss), Q2 0:31 (miss).
- **Chomche near the basket** (14 of 14). PAOK: Q1 6:23, Q3 3:54. Ulm: Q1 9:25, Q1 4:30, Q3 2:55, Q4 5:44. At Bahcesehir: Q2 9:39, Q2 7:41, Q2 3:58, Q3 8:38, Q4 3:24, Q4 2:55, Q4 1:58, Q4 0:41.
- What Balkan's defense gives up: [clips on the defense page](defense_tendencies.html#clips).
