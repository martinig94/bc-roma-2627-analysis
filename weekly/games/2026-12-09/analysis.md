title: 
reviewed: no
generated: 8ffee7e4b2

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

# Lietkabelis Panevezys vs BC Roma

{{ header }}

{{ more_analysis }}

[The story version of this analysis: the main findings, one screen at a time](story.html)

## Key points

Based on the data only: EuroCup, 8 games each (official EuroCup box scores and play-by-play; Synergy pull of 5 Dec 2026, ranks over the 32 EuroCup teams). Lietkabelis's domestic league games are not in the numbers.

- ==Lietkabelis is 3-5 like BC Roma, with four losses in a row==: [standings](#eurocup-so-far-results-and-standings).
- ==One of the lowest-scoring offenses of the EuroCup== (29th of 32 in points per possession): [team comparison](#bc-roma-and-lietkabelis-compared).
- ==Opponents shoot 39% from three against it, the highest of the 32 teams==, but it forces many turnovers: [defense](defense_tendencies.html#what-they-allow).
- ==The pick-and-roll ball handler is the offense==, and it does not score much: [offense](offense_tendencies.html#play-types-and-sets).
- ==No team in the EuroCup takes a larger share of its shots from mid-range==: [shot selection](#shot-selection).
- ==The starting five changed in the last two games; Fevrier has missed three games and Sy has played only three==: [roster](#roster-starting-five-and-bench).
- BC Roma won the first game 92-87 in Rome on 7 Oct. Where this one is decided: [what to expect](#what-to-expect).

## EuroCup so far: results and standings

- Lietkabelis is 3-5 (7th of 8 in the group), level on 6 points with BC Roma (4th), Ulm and Bosna; the order inside that group of four is provisional.
- It won three of the first four (Bosna 75-72, PAOK 95-86, at Botevgrad 64-57; lost 87-92 at BC Roma), then lost four in a row: Ulm 68-86 and Manresa 66-80 at home, at Bahcesehir 61-99, at Bosna 84-91.
- Point difference -63 (600-663), against BC Roma's -47. At home 2-2, away 1-3.

<!-- more -->

Lietkabelis's last EuroCup game in the data is of 18 Nov (at Bosna), BC Roma's of 17 Nov.

{{ standings }}

{{ figure: 01_results_timeline }}

## BC Roma and Lietkabelis compared

- **Offense**: Lietkabelis scores 0.88 points per possession (29th of 32 in the EuroCup), BC Roma 0.93 (20th). Lietkabelis makes 48.6% of its twos (30th), BC Roma 58.4% (6th).
- **Defense**: the two are close in points allowed per possession (27th and 22nd); the difference is the three-point line, 39.2% allowed by Lietkabelis (the highest of the 32) against 32.6% by BC Roma (8th lowest).
- **Turnovers**: both lose the ball a lot (BC Roma the most of the 32, Lietkabelis 5th most); Lietkabelis also forces a lot (5th most), BC Roma does not (25th).
- **Pace**: Lietkabelis plays slower, 85 possessions a game (24th) against 90 (5th).

<!-- more -->

Synergy, EuroCup, 8 games each; rank over the 32 teams, 1 = best for the team unless the row says otherwise.

| | Lietkabelis | Rank (32) | BC Roma | Rank (32) |
|---|---:|---:|---:|---:|
| Points per possession | 0.88 | 29 | 0.93 | 20 |
| Effective field-goal % | 49.3% | 29 | 52.9% | 17 |
| Two-point % | 48.6% | 30 | 58.4% | 6 |
| Three-point % | 33.5% | 21 | 31.0% | 26 |
| Share of shots from three (1 = highest) | 39.2% | 22 | 45.8% | 4 |
| Turnovers per possession | 17.7% | 28 | 19.8% | 32 |
| Free-throw attempts per 100 shots | 37.5 | 5 | 37.1 | 8 |
| Free-throw % | 71.1% | 24 | 80.9% | 3 |
| Possessions per game (1 = highest) | 85.2 | 24 | 89.6 | 5 |
| Points allowed per possession | 1.00 | 27 | 0.97 | 22 |
| Opponents' effective field-goal % | 57.4% | 30 | 52.7% | 16 |
| Opponents' three-point % | 39.2% | 32 | 32.6% | 8 |
| Turnovers forced per possession | 18.4% | 5 | 14.0% | 25 |
| Opponents' free-throw attempts per 100 shots | 31.7 | 14 | 30.6 | 12 |

{{ comparison }}

{{ figure: 09_basic_stats }}

- Rebounds (official box scores, table above): the two teams take about the same share of the available offensive rebounds (34.1% and 33.5%) and of the defensive ones (64.9% and 66.7%).
- Free throws: both go to the line often; Lietkabelis makes 71%, BC Roma 81%.
- The turnover rate in the automatic table (per 100 possessions of the box score) and the one in the Synergy table (per Synergy possession) differ in how a possession is counted.
- Small sample: 8 games each.

## Roster, starting five and bench

- **The five changed in the last two games**: Jaramaz, Radzius, Kennedy, Sy and Ilic started at Bahcesehir and at Bosna, with Schumacher and Baslyk off the bench.
- The first five games had the same five: Schumacher, Jaramaz, Baslyk, Fevrier, Ilic. Only Jaramaz and Ilic have started all eight.
- **Fevrier** (13.2 points in 5 games) played 6 minutes against Ulm on 27 Oct and has not played since. **Sy** has played only the last three games (26.5 minutes, 15.0 points). Check who is available.
- The bench scores 43% of the points (about 32 of the 75 a game): Kennedy came off it in six games, Valinskas and Maldunas in all eight.

<!-- more -->

- Fives: Schumacher, Jaramaz, Baslyk, Fevrier, Ilic (rounds 1 to 5); Schumacher, Jaramaz, Baslyk, Nemeiksa, Ilic (Manresa, 4 Nov); Jaramaz, Radzius, Kennedy, Sy, Ilic (at Bahcesehir and at Bosna).
- Minutes a game: Schumacher 27.6, Sy 26.5 (3 games), Kennedy 25.2, Jaramaz 25.0, Fevrier 23.0 (5 games), Baslyk 21.0, Maldunas 20.4, Ilic 18.7, Valinskas 16.4, Radzius 11.0 (7 games), Nemeiksa 10.1, Simonis 7.3 (2 games).
- Jaramaz's minutes went down in the last two games (21 and 14, after 24 to 30 in the first six).
- Most used five-man units (Synergy): Schumacher, Jaramaz, Baslyk, Fevrier, Ilic, 57 possessions (0.86 points per possession scored, 1.17 allowed); the same with Maldunas for Ilic, 54 possessions (0.89 scored, 0.81 allowed). Both include Fevrier; the units with Sy have 26 possessions at most.

{{ roster }}

{{ figure: 02_starters_bench }}

{{ figure: 03_minutes }}

{{ figure: 11_starting_fives }}

{{ figure: 13_rotation_by_minute }}

## Shot selection

- ==Mid-range is 22% of the shots, the highest share of the 32 EuroCup teams== (106 of 480 attempts, 39% made).
- 39% of the attempts are in the paint (54% made) and 39% are threes (33.5%); at the rim Lietkabelis makes 58% (27th of 32).
- 72 of the 188 threes are taken off the dribble.
- It goes to the line a lot (181 free throws, 5th highest rate) and makes 71%.
- Who takes which shots: [individual tendencies](individual_tendencies.html#shot-attempts-3pt-paint-and-mid-range).

<!-- more -->

Synergy shot list, 480 field-goal attempts in 8 EuroCup games; free throws from the official box scores.

- Threes by zone: corners 16 of 47 (34%), wings 33 of 104 (32%), top 14 of 37 (38%).
- Mid-range: Schumacher and Valinskas 23 attempts each, Kennedy 18, Jaramaz and Fevrier 11.
- Free throws: Kennedy 36 attempts (31 made), Schumacher 23 (22), Maldunas 20 (5 made), Baslyk 19 (16), Jaramaz 18 (10), Valinskas 16 (11).
- Share of threes by game: between 34% (Manresa) and 45% (Ulm); the three wins are at 36%, 37% and 44%, so no link with the results.
- Synergy's shot quality (points expected from the place and the type of each shot) is the lowest of the 32 teams: 0.99 a shot.

{{ figure: 04_scoring_sources }}

{{ figure: 05_shooting }}

{{ figure: 06_hot_spots }}


## Key players

- **Schumacher** (12.6 points, 3.5 assists, 27.6 minutes): the main ball handler, off the bench in the last two games.
- **Kennedy** (12.9 points): the top scorer over the eight games and the most efficient of the high-volume players, a starter only in the last two.
- **Sy** (15.0 points in 3 games) and **Fevrier** (13.2 in 5) are the forwards who score; they have not played in the same game.
- **Jaramaz** (7.6 points, 3.0 assists): the second ball handler, on low percentages.
- **Valinskas** (8.0 points in 16.4 minutes): the scorer off the bench, mostly from mid-range.
- Lines per player: [individual tendencies](individual_tendencies.html#key-points).

<!-- more -->

{{ figure: 07_key_players }}

{{ figure: 08_shot_distribution }}

{{ figure: 10_major_factors }}


## What to expect

From the numbers only (8 EuroCup games each, so tendencies, not predictions; ranks over the 32 teams, 1 = best, offense from the leaderboards of 5 Dec, defense from the Synergy defensive pull of the same day):

- **Turnovers on both sides.** BC Roma loses the ball more than any EuroCup team and Lietkabelis forces the 5th most; Lietkabelis loses it the 5th most, against a BC Roma defense that forces few (25th).
- **BC Roma's threes.** BC Roma takes 46% of its shots from three (4th highest share) and makes 31% (26th); Lietkabelis allows the highest three-point percentage of the 32.
- **The pick-and-roll ball handler, both ways.** It is Lietkabelis's main play (2nd highest share of the 32, 22nd in points per possession) against BC Roma's 11th defense on it. BC Roma's own ball handler is 6th in points per possession but loses the ball on 24% of the possessions, and Lietkabelis forces a turnover on 26% (3rd most).
- **Second chances.** Lietkabelis has put-backs on 6% of its possessions (7th highest share) but scores little on them (29th); BC Roma's defense allows the most points per put-back of the 32.

<!-- more -->

- **First game, 7 Oct in Rome (BC Roma 92-87).** BC Roma: 12 of 30 from three, 20 of 23 free throws, 17 turnovers. Lietkabelis: 10 of 27 from three, 15 offensive rebounds, 9 turnovers. Fevrier played 28 minutes (15 points); Sy and Radzius did not play.
- **Spot-ups.** One of BC Roma's weakest plays by rank (27th, 0.83 points per possession) and its most frequent (26% of the possessions, 4th highest share); Lietkabelis's defense on it is 18th.
- **Isolations.** Lietkabelis's defense is 28th (1.06 on 31 possessions); BC Roma's isolations are 11th (0.93 on 30).
- **Cuts.** Lietkabelis faces cuts on 9% of the possessions (2nd highest share) and is 21st on them; BC Roma's cuts are 26th.
- **Transition.** BC Roma runs more (15% of the possessions, 12th; Lietkabelis 12%, 24th). BC Roma's transition is 19th in points per possession against the 17th defense; Lietkabelis's is 27th against the 9th.
- **Post-ups and off-screen plays.** Lietkabelis's best plays by rank (4th and 5th, on 28 and 22 possessions); BC Roma's defense is 27th and 28th on them.
- **Roll man.** Lietkabelis is last of the 32 (0.70, with 28% turnovers); BC Roma's defense on it is 22nd.
- All the play-type numbers: [offense](offense_tendencies.html#play-types-and-sets) and [defense](defense_tendencies.html#what-they-allow).

### Metrics to check during/after the game

- Turnovers of both teams, and BC Roma's on pick-and-roll ball-handler possessions.
- BC Roma's three-point attempts and percentage, catch-and-shoot against off the dribble.
- Points per possession of Schumacher and Jaramaz as pick-and-roll ball handlers.
- Lietkabelis's offensive rebounds and put-back points.
- Lietkabelis's mid-range attempts (about 13 a game so far) and who takes them.
- Free-throw attempts of both teams.
- Who starts for Lietkabelis, and whether Fevrier and Sy play.

### Other checks

- The samples are small (8 EuroCup games); Sy has 3 games and Fevrier 5.
- Lietkabelis's domestic league games are not in the numbers. Synergy data: `data/synergy/lietkabelis_2026-12-09/README.md`, `data/synergy/defense_lietkabelis_2026-12-09/` and `data/synergy/key_numbers_lietkabelis_2026-12-09/README.md`.
- Synergy and the official box scores count possessions and a few events differently (for example 601 against 600 points for Lietkabelis), so small differences between tables are expected.
- Quick numbers on one page: [key numbers](key_numbers.html).

### Clips suggested

Quarter and time left on the clock, from the Synergy shot list; not yet checked on film.

- **Schumacher's threes off the dribble out of the high pick** (3 of 9 in the last three games). Manresa (4 Nov): Q3 0:38 (miss), Q4 5:25 (miss), Q4 4:38. At Bahcesehir (11 Nov): Q3 6:11, Q3 0:03, Q4 2:17 (all missed). At Bosna (18 Nov): Q1 1:05 (miss), Q4 7:30, Q4 6:51.
- **Kennedy off screens** (6 of 9 in the eight games). At BC Roma (7 Oct): Q2 6:18, Q3 5:27, Q4 8:58. At Botevgrad (20 Oct): Q3 1:46, Q4 5:24. At Bosna (18 Nov): Q3 3:52.
- **Sy: cuts, rolls and post-ups.** Manresa (4 Nov): Q3 4:46, Q4 8:36, Q4 7:26, Q4 6:20. At Bahcesehir (11 Nov): Q1 4:56. At Bosna (18 Nov): Q3 8:56, Q4 5:32 (miss), Q4 4:15.
- **Valinskas's mid-range jumpers out of the pick-and-roll** (6 of 13). At BC Roma (7 Oct): Q1 3:18, Q2 7:19 (miss), Q4 7:52. PAOK (13 Oct): Q3 1:10, Q4 7:15. At Bosna (18 Nov): Q2 8:48.
- **Put-backs.** At Bahcesehir (11 Nov): Q4 8:46 Nemeiksa, Q4 2:16 Ilic. At Bosna (18 Nov): Q1 5:29 Ilic, Q2 2:39 Baslyk, Q4 1:44 Maldunas.
