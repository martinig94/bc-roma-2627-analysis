title: 
reviewed: no
generated: b2527a7a6a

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

# UNA Hotels Reggio Emilia vs BC Roma

{{ header }}

{{ more_analysis }}

## Key points

Based on the data only: Serie A, 13 games each (Synergy pull of 1 Jan 2027, ranks over the 16 Serie A teams; official LBA box scores and play-by-play for the automatic tables).

- ==Reggio Emilia is 4-9, the same record as BC Roma==; two of the last five games were won, both away: [standings](#lba-so-far-results-and-standings).
- ==The 14th offense and the 7th defense==, against BC Roma's 2nd offense and 16th defense: [team comparison](#bc-roma-and-reggio-emilia-compared).
- ==The lowest effective field-goal percentage of the league (49.7%)== and the most offensive rebounds: [shot selection](#shot-selection).
- ==A different starting five in each of the 13 games==; Severini, Visconti and Edwards did not play the last one: [roster](#roster-starting-five-and-bench).
- ==Barford scores 16.2 points a game==; Caupain, who arrived on 7 Nov, plays the most minutes: [key players](#key-players).
- ==Opponents take 49% of their shots from three, the 2nd highest share of the league==, and the fewest at the rim: [defense](defense_tendencies.html#what-they-allow).
- First game of the season between the two teams. Where it is decided: [what to expect](#what-to-expect).

## LBA so far: results and standings

- Reggio Emilia is 4-9 (14th); BC Roma is 4-9 (13th, ahead on point difference).
- At home 2-5: wins against Tortona (93-86) and Cantù (81-60); a one-point loss to Maxima Roma (89-90) and four losses by 5 to 29 points. Away 2-4: wins at Trieste (94-89) and at Scafati (106-104 after overtime).
- Last five: won at Trieste 94-89, lost to Maxima Roma 89-90, at Milano 64-79, to Virtus Bologna 78-107, won at Scafati 106-104.

<!-- more -->

Reggio Emilia's last game in the data is of 27 Dec (at Scafati), BC Roma's last Serie A game is round 13 (Cantù, 94-89).

- The game is at the PalaBigi, where Reggio Emilia lost the last four: Venezia 78-83, Varese 84-99, Maxima Roma 89-90, Virtus Bologna 78-107.
- The official game sheets list Priftis as head coach in all 13 games.
- Reggio Emilia also plays the FIBA Champions League (6 games in Synergy); those games are not in these numbers.

{{ standings }}

{{ figure: 01_results_timeline }}

## BC Roma and Reggio Emilia compared

- **Offense**: Reggio Emilia scores 0.91 points per possession (14th of 16), BC Roma 1.04 (2nd). Reggio Emilia has the lowest effective field-goal percentage of the league (49.7%), BC Roma the 2nd highest (56.9%).
- **Defense**: Reggio Emilia allows 0.98 (7th), BC Roma 1.05 (16th).
- **Turnovers**: Reggio Emilia forces 16.0 per 100 possessions (3rd most); the two teams lose the ball at the same rate (14.1 and 14.2).
- **Rebounds**: Reggio Emilia takes the largest share of the offensive rebounds of the league (33.4%) and is 4th on the defensive glass (73.9%); BC Roma is 15th (27.2%) and 11th (69.5%).
- **Pace**: 91 possessions a game for both (6th and 5th).

<!-- more -->

Synergy, Serie A, 13 games each; rank over the 16 teams, 1 = best for the team unless the row says otherwise.

| | Reggio Emilia | Rank (16) | BC Roma | Rank (16) |
|---|---:|---:|---:|---:|
| Points per 100 possessions | 91.4 | 14 | 103.6 | 2 |
| Effective field-goal % | 49.7% | 16 | 56.9% | 2 |
| Two-point % | 49.7% | 15 | 58.4% | 3 |
| Three-point % | 33.1% | 13 | 36.8% | 3 |
| Catch-and-shoot three-point % | 36.3% | 10 | 37.6% | 6 |
| Share of shots from three (1 = highest) | 45.1% | 6 | 47.6% | 4 |
| At the rim % | 59.4% | 14 | 66.0% | 2 |
| Turnovers per 100 possessions | 14.1 | 7 | 14.2 | 8 |
| Free-throw attempts per 100 shots | 29.4 | 14 | 28.3 | 15 |
| Free-throw % | 70.8% | 15 | 79.6% | 2 |
| Offensive rebounds, share of the available | 33.4% | 1 | 27.2% | 15 |
| Assisted field goals | 59.4% | 8 | 57.6% | 10 |
| Possessions per game (1 = highest) | 90.8 | 6 | 91.2 | 5 |
| Points allowed per 100 possessions | 97.9 | 7 | 104.9 | 16 |
| Opponents' effective field-goal % | 53.5% | 8 | 56.2% | 15 |
| Opponents' three-point % | 36.0% | 12 | 38.4% | 15 |
| Opponents' at the rim % | 62.9% | 10 | 64.4% | 12 |
| Turnovers forced per 100 possessions | 16.0 | 3 | 13.1 | 13 |
| Defensive rebounds, share of the available | 73.9% | 4 | 69.5% | 11 |
| Opponents' free-throw attempts per 100 shots | 41.5 | 15 | 36.5 | 12 |
| Steals per game | 7.3 | 3 | 6.2 | 11 |

{{ comparison }}

{{ figure: 09_basic_stats }}

- The automatic table uses the official box scores, the table above Synergy: possessions and a few events are counted differently, so small differences are expected.
- Small sample: 13 games each, and Reggio Emilia's roster changed during the season ([roster](#roster-starting-five-and-bench)).

## Roster, starting five and bench

- **No fixed starting five**: 13 games, 13 different fives. Barford started 10 games, Uglietti 8, Severini 7.
- **Last game** (at Scafati, 9 players): Caupain, Barford, Uglietti, Thor and Ogbeide started; Smith (27 minutes), Woldetensae (20), Rossato (20) and Echenique (8) came off the bench.
- **Not in the last game**: Severini (last game 13 Dec), Visconti (20 Dec), Edwards (14 Nov).
- **Arrivals and returns**: Caupain's first game was on 7 Nov; Rossato played on 26 Sep and 3 Oct, then again on 27 Dec.
- Check who is available.

<!-- more -->

- Minutes a game (official box scores): Caupain 30.4 (7 games), Barford 28.2, Severini 24.0 (11), Smith 22.8 (9), Rossato 22.3 (3), Edwards 21.6 (8), Thor 21.5, Uglietti 19.5, Ogbeide 19.3 (12), Visconti 18.6 (12), Woldetensae 17.4 (9), Echenique 14.6 (12).
- The bench scores 35.8 points a game (official box scores); 61 at Trieste on 21 Nov.
- Most used five-man units (Synergy, possessions in attack and points per 100 possessions scored minus allowed): Uglietti, Barford, Caupain, Thor, Ogbeide 33 (+9), the five that started the last game; Barford, Caupain, Severini, Ogbeide, Smith 26 (-4). No other unit has 25 possessions.
- With and without (points per 100 possessions, scored minus allowed): with Visconti on the court +3, without him -13 (497 possessions on, 682 off). With Uglietti -1, without him -12 (584 on, 595 off). With Caupain -13, without him -2 (473 on, 706 off).

{{ roster }}

{{ figure: 02_starters_bench }}

{{ figure: 03_minutes }}

{{ figure: 11_starting_fives }}

{{ figure: 13_rotation_by_minute }}

## Shot selection

- ==45% of the shots are threes (6th highest share) and 33.1% go in (13th)==: 134 of 405.
- At the rim 59.4% (14th): 177 of 298. In the rest of the paint 9 of 40, the lowest percentage of the league.
- Mid-range shots are 17% of the attempts (6th highest share): 59 of 155 (38%, 11th).
- One miss in three comes back: 33.4% of the available offensive rebounds, the highest share of the league.
- Who takes which shots: [individual tendencies](individual_tendencies.html#shot-attempts-3pt-paint-and-mid-range).

<!-- more -->

Synergy shot list, 898 field-goal attempts in 13 Serie A games.

| Zone | Made / taken | % | Rank (16) | % allowed | Rank (16) |
|---|---:|---:|---:|---:|---:|
| At the rim | 177 / 298 | 59.4% | 14 | 62.9% | 10 |
| Rest of the paint | 9 / 40 | 22.5% | 16 | 40.4% | 8 |
| Mid-range | 59 / 155 | 38.1% | 11 | 37.6% | 6 |
| Corner three | 35 / 97 | 36.1% | 12 | 34.7% | 6 |
| Three above the break | 99 / 308 | 32.1% | 10 | 36.4% | 15 |

- 262 of the 405 threes are catch-and-shoot (36.3%, 10th); the ones tagged as open go in at 39% (46 of 118, 10th).
- Free throws (Synergy): 187 of 264 (71%, 15th). Ogbeide 48 attempts (32 made), Visconti 33 (28), Barford 30 (24), Smith 28 (21), Echenique 24 (13), Caupain 23 (17).
- Threes by game: from 4 of 30 (Venezia) and 5 of 33 (at Treviso) to 16 of 38 (at Scafati) and 14 of 38 (Maxima Roma).

{{ figure: 04_scoring_sources }}

{{ figure: 05_shooting }}

{{ figure: 06_hot_spots }}


## Key players

- **Barford** (16.2 points, 28 minutes): the first scorer and the most used ball handler; 27 of 92 from three. 30 points against Maxima Roma.
- **Caupain** (13.7 points, 4.6 assists in 7 games): 30 minutes a game since 7 Nov; 21 points at Scafati.
- **Smith** (7.3 points, 5.3 assists in 9 games) and **Uglietti** (5.6 points, 3.5 assists): the other ball handlers.
- **Ogbeide** (8.0 points, 5.6 rebounds), **Echenique** (7.4 points) and **Thor** (6.7 points, 14 blocks): the big men. Ogbeide had 20 points at Scafati.
- **Visconti** (9.9 points) and **Severini** (7.5 points, 19 of 48 from three): the shooters, both out of the last game.
- **Rossato** (17.0 points in 3 games): back on 27 Dec; 11 of 24 from three.
- Lines per player: [individual tendencies](individual_tendencies.html#key-points).

<!-- more -->

{{ figure: 07_key_players }}

{{ figure: 08_shot_distribution }}

{{ figure: 10_major_factors }}


## What to expect

From the numbers only (13 Serie A games each, so tendencies, not predictions; ranks over the 16 teams, 1 = best; BC Roma's play types and Reggio Emilia's offensive ones from the Synergy leaderboards of 23 Dec, 12 games each; the rest from the pulls of 1 Jan):

- **The 2nd offense against the 7th defense**, and the 14th offense against the 16th defense ([comparison](#bc-roma-and-reggio-emilia-compared)).
- **Threes against Reggio Emilia.** Opponents take 49% of their shots from three (2nd highest share) and make 36.4% above the break (15th); BC Roma takes 48% of its shots from three (4th) and makes 36.8% (3rd).
- **The roll man.** Reggio Emilia's defense on him is 15th (1.30 points per possession); BC Roma uses him on 9% of its possessions (4th highest share) for 1.05 (9th).
- **The ball handler.** Reggio Emilia is 4th against the pick-and-roll ball handler (0.83) and he loses the ball on 21% of those possessions; BC Roma's ball handler is 4th in points (0.97) and loses the ball on 20% (4th highest rate).
- **The fast break.** Opponents run on 16% of their possessions against Reggio Emilia (2nd highest share); BC Roma runs on 16% of its own (4th).
- **The offensive glass.** Reggio Emilia is 1st in offensive rebounds; BC Roma is 11th on the defensive glass and allows the most points per put-back of the 16.
- **Free throws.** Reggio Emilia allows 41.5 attempts per 100 shots (2nd most); BC Roma draws few (15th) and makes 79.6% (2nd).

<!-- more -->

- **Turnovers.** Reggio Emilia forces the 3rd most and has 7.3 steals a game (3rd); BC Roma's turnover rate is 8th.
- **Spot-ups.** The most frequent play of both teams (24% and 25% of the possessions). Reggio Emilia's are 11th in points (0.97), BC Roma's defense on them is 15th; BC Roma's are 5th (1.06), Reggio Emilia's defense 7th.
- **Reggio Emilia's threes.** 13th in percentage; BC Roma allows 38.4% (15th), and 45% on the catch-and-shoot threes tagged as open (15th).
- **Post-ups.** Reggio Emilia posts up on 7% of its possessions (3rd highest share) for 0.81 (9th); BC Roma's defense in the post is 16th.
- **Isolations.** Reggio Emilia's defense on them is 14th (1.08); BC Roma is 4th (1.12) on 4% of its possessions.
- **Cuts.** Both score 1.39 on cuts (3rd); Reggio Emilia cuts less than any other team. BC Roma's defense on cuts is 2nd, Reggio Emilia's 7th.
- **Off-screen plays.** Reggio Emilia uses them on 6% of its possessions (2nd highest share) for 1.02 (7th); BC Roma's defense on them is 7th.
- All the play-type numbers: [offense](offense_tendencies.html#play-types-and-sets) and [defense](defense_tendencies.html#what-they-allow).

### Metrics to check during/after the game

- BC Roma's threes: attempts and percentage, above the break and from the corners.
- Points per possession of BC Roma's roll man.
- BC Roma's turnovers, and the ball handler's.
- BC Roma's fast-break possessions and points.
- Reggio Emilia's offensive rebounds and second-chance points.
- BC Roma's free-throw attempts.
- Reggio Emilia's three-point percentage; Barford's.
- Who starts for Reggio Emilia, and whether Severini, Visconti and Edwards play.

### Other checks

- The samples are small (13 games) and the roster changed: Caupain has 7 games, Rossato 3; Edwards has not played since 14 Nov.
- The offensive play-type ranks are of 23 Dec (12 games): the round of 27 Dec is not in them.
- Synergy data: `data/synergy/reggio_2027-01-02/README.md`, `data/synergy/defense_reggio_2027-01-02/` and `data/synergy/key_numbers_reggio_2027-01-02/README.md`.
- Synergy and the official box scores count possessions and a few events differently, so small differences between tables are expected.
- Quick numbers on one page: [key numbers](key_numbers.html).

### Clips suggested

Quarter and time left on the clock, last three games (at Milano 13 Dec, Virtus Bologna 20 Dec, at Scafati 27 Dec; OT = overtime). From the Synergy shot list, not yet checked on film.

- **Caupain, every shot** (12 of 37). At Milano: Q1 6:52 (miss), Q1 6:27 (miss), Q1 5:56, Q1 5:00, Q2 2:10, Q2 1:31, Q3 5:48 (miss), Q3 4:09 (miss), Q3 1:11 (miss), Q3 0:31 (miss), Q4 8:10 (miss), Q4 7:23 (miss), Q4 5:41 (miss), Q4 4:43 (miss), Q4 4:22 (miss). Virtus Bologna: Q1 1:03 (miss), Q2 8:57 (miss), Q2 7:46 (miss), Q2 6:56 (miss), Q3 7:24 (miss), Q3 5:53, Q3 1:05 (miss), Q4 9:51 (miss). At Scafati: Q1 8:25, Q1 5:58 (miss), Q1 1:32, Q1 1:09 (miss), Q2 8:02 (miss), Q2 2:03, Q3 9:25, Q3 7:40, Q4 1:15 (miss), Q4 1:12 (miss), Q4 0:21, Q4 0:01 (miss), OT 4:25, OT 2:33 (miss).
- **Woldetensae's threes** (8 of 18). At Milano: Q2 9:26 (miss), Q2 7:06 (miss), Q4 4:08 (miss). Virtus Bologna: Q1 6:04, Q1 4:50, Q1 2:55, Q3 8:04 (miss), Q4 2:30 (miss), Q4 0:12 (miss). At Scafati: Q1 0:20, Q2 5:31 (miss), Q2 2:40, Q2 0:39, Q3 0:44 (miss), Q4 9:22 (miss), Q4 7:42, Q4 7:14, Q4 4:33 (miss).
- **Ogbeide, every shot** (11 of 20). At Milano: Q1 3:42 (miss), Q1 2:03, Q1 0:25, Q2 3:56, Q3 9:42 (miss), Q3 9:27, Q3 1:42 (miss), Q4 6:57 (miss). Virtus Bologna: Q1 0:04 (miss), Q3 9:28 (miss), Q4 4:13, Q4 3:37, Q4 1:05, Q4 0:06 (miss). At Scafati: Q1 9:44, Q1 5:58 (miss), Q1 5:17, Q2 4:59, Q2 4:35, Q3 3:18 (miss).
- What Reggio Emilia's defense gives up: [clips on the defense page](defense_tendencies.html#clips).
