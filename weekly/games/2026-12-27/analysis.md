title: 
reviewed: no
generated: 5508e055be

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

# BC Roma vs Acqua S.Bernardo Cantù

{{ header }}

{{ more_analysis }}

## Key points

Based on the data only: Serie A, 12 games each (Synergy pull of 23 Dec 2026, ranks over the 16 Serie A teams; official LBA box scores and play-by-play for the automatic tables).

- ==Cantù is 1-11, last==; the win came in the last game, 91-90 against Trento: [standings](#lba-so-far-results-and-standings).
- ==The 14th offense and the 13th defense==, against BC Roma's 2nd offense and 16th defense: [team comparison](#bc-roma-and-cantu-compared).
- ==A quarter of the shots are mid-range, the highest share of the league==, and the fewest are at the rim: [shot selection](#shot-selection).
- ==Four players who started in October are gone; Green, Smith and Coleman arrived between 15 Nov and 6 Dec==: [roster](#roster-starting-five-and-bench).
- ==Olisevicius makes 47% of his threes==: [key players](#key-players).
- ==43% of the shots Cantù allows are at the rim, the highest share of the league==: [defense](defense_tendencies.html#what-they-allow).
- First game of the season between the two teams. Where it is decided: [what to expect](#what-to-expect).

## LBA so far: results and standings

- Cantù is 1-11 (16th); BC Roma is 3-9 (13th).
- At home 1-5: the win against Trento (91-90, 19 Dec), a one-point loss to Udine (84-85) and four losses by 5 to 19 points. Away 0-6, the closest at Verona (76-81).
- Last five: lost to Tortona 92-106, at Scafati 67-83, to Varese 86-91, at Verona 76-81, beat Trento 91-90.

<!-- more -->

Cantù's last game in the data is of 19 Dec (Trento), BC Roma's last Serie A game is round 12 (at Udine, 70-84).

- Cantù's game in Rome on 8 Nov (87-99) was against Maxima Roma, the other club of the city.
- The official game sheets list Vitucci as head coach until 22 Nov and Brotto from 6 Dec.
- The three games with Brotto: 86-91, 76-81 and 91-90, after eight losses by 12 points or more in the first nine games.

{{ standings }}

{{ figure: 01_results_timeline }}

## BC Roma and Cantù compared

- **Offense**: Cantù scores 0.91 points per possession (14th of 16), BC Roma 1.04 (2nd). Cantù has the lowest two-point percentage of the league (49.7%), BC Roma the 2nd highest (58.9%).
- **Defense**: both in the bottom four. Cantù allows 1.02 (13th), BC Roma 1.05 (16th).
- **Turnovers**: Cantù loses the ball on 16.0% of its possessions (3rd most) and forces the 2nd fewest (11.8%).
- **Rebounds**: Cantù takes the smallest share of the offensive rebounds (23.6%); BC Roma is 15th (26.4%). On the defensive glass Cantù is 6th (71.6%), BC Roma 10th (69.7%).
- **Pace**: 87 possessions a game for Cantù (14th), 91 for BC Roma (5th).

<!-- more -->

Synergy, Serie A, 12 games each; rank over the 16 teams, 1 = best for the team unless the row says otherwise.

| | Cantù | Rank (16) | BC Roma | Rank (16) |
|---|---:|---:|---:|---:|
| Points per 100 possessions | 90.6 | 14 | 103.6 | 2 |
| Effective field-goal % | 50.6% | 14 | 57.0% | 2 |
| Two-point % | 49.7% | 16 | 58.9% | 2 |
| Three-point % | 34.7% | 7 | 36.6% | 4 |
| Catch-and-shoot three-point % | 38.0% | 4 | 37.7% | 7 |
| Share of shots from three (1 = highest) | 38.9% | 14 | 47.2% | 4 |
| At the rim % | 63.2% | 7 | 66.4% | 2 |
| Turnovers per 100 possessions | 16.0 | 14 | 14.4 | 8 |
| Free-throw attempts per 100 shots | 32.6 | 11 | 27.9 | 15 |
| Free-throw % | 72.0% | 13 | 79.7% | 2 |
| Offensive rebounds, share of the available | 23.6% | 16 | 26.4% | 15 |
| Assisted field goals | 56.8% | 11 | 57.3% | 10 |
| Possessions per game (1 = highest) | 86.6 | 14 | 91.3 | 5 |
| Points allowed per 100 possessions | 102.1 | 13 | 105.3 | 16 |
| Opponents' effective field-goal % | 54.9% | 13 | 56.3% | 15 |
| Opponents' three-point % | 34.0% | 8 | 38.1% | 16 |
| Opponents' at the rim % | 63.7% | 11 | 64.7% | 12 |
| Turnovers forced per 100 possessions | 11.8 | 15 | 13.0 | 13 |
| Defensive rebounds, share of the available | 71.6% | 6 | 69.7% | 10 |
| Opponents' free-throw attempts per 100 shots | 26.8 | 2 | 37.4 | 13 |
| Steals per game | 4.9 | 15 | 6.2 | 12 |

{{ comparison }}

{{ figure: 09_basic_stats }}

- The automatic table uses the official box scores, the table above Synergy: possessions and a few events are counted differently, so small differences are expected.
- Small sample: 12 games each, and Cantù's numbers mix two rosters ([roster](#roster-starting-five-and-bench)).

## Roster, starting five and bench

- **Smith, Flagg, Olisevicius and Coleman** started the last three games; the fifth starter played 7 to 12 minutes (Ventura on 6 Dec, Udom on 12 and 19 Dec).
- **Green** comes off the bench and plays more than anyone: 30, 27 and 29 minutes in the last three games.
- **Three arrivals**: Green (first game 15 Nov, after 7 games with Venezia), Smith (22 Nov), Coleman (6 Dec).
- **Four players no longer in the box scores**: Christon (last game 25 Oct), Miles (11 Oct), Brown (15 Nov), Gravett (22 Nov).
- Check who is available.

<!-- more -->

- Minutes a game (official box scores): Flagg 30.6, Olisevicius 28.7 (9 games), Green 26.8 (5), Coleman 25.0 (3), Smith 22.5 (4, the first of 11 minutes), Moraschini 21.5, Grazulis 18.2, Moretti 18.0, Okeke 14.4, Udom 8.5.
- In the last three games: Grazulis 17, 25 and 16 minutes, Moraschini 19, 15 and 20, Moretti 13, 8 and 16; Okeke 5, none and 10.
- Olisevicius missed the first three games.
- Most used five-man units (Synergy, possessions in attack and points per 100 possessions scored minus allowed): three of the four above 25 possessions include players who are gone. With the current roster: Flagg, Udom, Olisevicius, Smith, Coleman 25 (+9).
- With and without (points per 100 possessions, scored minus allowed): with Flagg on the court -4, without him -33 (773 possessions on, 258 off). With Olisevicius +1, without him -26 (549 on, 482 off).

{{ roster }}

{{ figure: 02_starters_bench }}

{{ figure: 03_minutes }}

{{ figure: 11_starting_fives }}

{{ figure: 13_rotation_by_minute }}

## Shot selection

- ==A quarter of the shots are mid-range (the highest share of the league) and 37% go in (13th)==: 69 of 187.
- The fewest shots at the rim: 30% of the attempts (141 of 223, 63%, 7th).
- Threes are 39% of the shots (14th highest share) and 34.7% go in (7th): 102 of 294. From the corners 28% (the lowest of the 16), above the break 37% (2nd).
- Who takes which shots: [individual tendencies](individual_tendencies.html#shot-attempts-3pt-paint-and-mid-range).

<!-- more -->

Synergy shot list, 755 field-goal attempts in 12 Serie A games.

| Zone | Made / taken | % | Rank (16) | % allowed | Rank (16) |
|---|---:|---:|---:|---:|---:|
| At the rim | 141 / 223 | 63.2% | 7 | 63.7% | 11 |
| Rest of the paint | 19 / 51 | 37.3% | 12 | 40.0% | 7 |
| Mid-range | 69 / 187 | 36.9% | 13 | 44.2% | 12 |
| Corner three | 20 / 71 | 28.2% | 16 | 42.6% | 12 |
| Three above the break | 82 / 223 | 36.8% | 2 | 31.6% | 5 |

- 200 of the 294 threes are catch-and-shoot (38.0%, 4th); the ones tagged as open go in at 45% (42 of 93, the highest of the 16).
- Free throws (Synergy): 181 of 250 (72%, 13th). Moraschini 40 attempts (29 made), Flagg 38 (21), Moretti 29 (26), Okeke 18 (9).

{{ figure: 04_scoring_sources }}

{{ figure: 05_shooting }}

{{ figure: 06_hot_spots }}


## Key players

- **Olisevicius** (15.4 points, 29 minutes, 9 games): 23 of 49 from three; 26 points in the last game.
- **Green** (15.4 points in 5 games, off the bench): the mid-range scorer, 16 of 27 from there.
- **Flagg** (12.2 points, 31 minutes): plays the most and uses the most possessions; 31 turnovers.
- **Smith** (12.0 points, 3.8 assists in 4 games): the point guard since 6 Dec.
- **Coleman** (10.7 points, 6.0 rebounds in 3 games): the starting center, 14 of 16 from the field.
- **Grazulis** (6.6 points, 10 blocks) and **Okeke** (3.9 points, 3.8 rebounds): the other big men.
- Lines per player: [individual tendencies](individual_tendencies.html#key-points).

<!-- more -->

{{ figure: 07_key_players }}

{{ figure: 08_shot_distribution }}

{{ figure: 10_major_factors }}


## What to expect

From the numbers only (12 Serie A games each, so tendencies, not predictions; ranks over the 16 teams, 1 = best, Synergy leaderboards and defensive pull of 23 Dec):

- **The 2nd offense against the 13th defense**, and the 14th offense against the 16th defense ([comparison](#bc-roma-and-cantu-compared)).
- **At the rim.** No team allows a larger share of shots at the rim than Cantù (43%); BC Roma makes 66% there (2nd).
- **The ball handler.** BC Roma's pick-and-roll ball handler is 4th in points per possession (0.97); Cantù's defense on him is 15th (0.97) and forces the fewest turnovers of the 16.
- **The fast break.** BC Roma runs on 16% of its possessions (4th highest share); Cantù's transition defense is 13th.
- **Cuts.** BC Roma's cuts are 3rd (1.39); Cantù's defense on them is 13th (1.36).
- **Cantù's threes.** 39% of its shots only, but the open catch-and-shoot ones go in more than anywhere else; BC Roma allows the highest three-point percentage of the league (38.1%) and is 15th on spot-ups.
- **Turnovers.** Cantù loses the ball often (3rd most) and forces few (15th); BC Roma forces few too (13th).

<!-- more -->

- **Spot-ups.** BC Roma's most frequent play (25% of the possessions), 5th in points per possession; Cantù's defense on it is 9th.
- **Threes against Cantù.** Opponents take 37.5% of their shots from three, the lowest share of the league; BC Roma takes 47% (4th highest).
- **Post-ups.** Cantù posts up on 7% of its possessions (4th highest share) for 0.88 (7th); BC Roma's defense in the post is 16th. The other way, Cantù's post defense is 1st (0.71) and BC Roma rarely posts up (3%).
- **Isolations.** Cantù uses them more than all but one team (6%) and is 14th (0.76); BC Roma's defense on them is 16th. Green: 1.91 on 11.
- **The roll man.** Cantù is 4th (1.20) on few possessions (6%, 15th in share); BC Roma's defense on him is 5th.
- **Rebounds.** The two teams with the fewest offensive rebounds. BC Roma allows the most points per put-back of the 16; Cantù's put-backs are 4% of its possessions (15th in share).
- **Free throws.** Cantù's defense sends opponents to the line less than all but one team; BC Roma is 15th in free throws drawn.
- All the play-type numbers: [offense](offense_tendencies.html#play-types-and-sets) and [defense](defense_tendencies.html#what-they-allow).

### Metrics to check during/after the game

- BC Roma's shots at the rim: attempts and percentage.
- BC Roma's fast-break possessions and points.
- Points per possession of BC Roma's ball handler, and his turnovers.
- Cantù's mid-range attempts and percentage; Green's.
- Cantù's open catch-and-shoot threes; Olisevicius's attempts.
- Cantù's turnovers.
- Offensive rebounds on both sides.
- Who starts for Cantù, and the minutes of Green off the bench.

### Other checks

- The samples are small (12 games) and the roster changed: Green has 5 games, Smith 4, Coleman 3. The team numbers still include Christon, Miles, Brown and Gravett.
- Synergy data: `data/synergy/cantu_2026-12-27/README.md`, `data/synergy/defense_cantu_2026-12-27/` and `data/synergy/key_numbers_cantu_2026-12-27/README.md`.
- Synergy and the official box scores count possessions and a few events differently, so small differences between tables are expected.
- Quick numbers on one page: [key numbers](key_numbers.html).

### Clips suggested

Quarter and time left on the clock, last three games (Varese 6 Dec, at Verona 12 Dec, Trento 19 Dec). From the Synergy shot list, not yet checked on film.

- **Olisevicius's threes** (8 of 19). Varese: Q1 6:32, Q2 1:42 (miss), Q3 9:50, Q3 2:53, Q4 2:54 (miss). At Verona: Q1 7:09 (miss), Q1 6:32 (miss), Q1 3:46, Q1 1:06 (miss), Q2 2:37 (miss), Q3 8:06 (miss), Q3 0:06 (miss). Trento: Q1 7:19 (miss), Q2 5:45, Q3 8:04, Q3 1:54 (miss), Q4 5:23 (miss), Q4 0:46, Q4 0:04.
- **Green's jump shots off the dribble** (14 of 29). Varese: Q1 3:07 (miss), Q1 1:54 (miss), Q2 5:01 (miss), Q2 3:14, Q2 0:56, Q3 4:45 (miss), Q4 8:09, Q4 6:07, Q4 3:29 (miss), Q4 0:07 (miss). At Verona: Q1 3:11, Q2 9:30, Q2 8:52 (miss), Q2 3:58 (miss), Q2 1:17, Q2 0:03, Q3 3:34 (miss), Q4 7:04 (miss), Q4 2:33, Q4 1:37, Q4 1:04. Trento: Q1 4:29 (miss), Q2 3:35, Q2 3:00 (miss), Q2 2:30 (miss), Q3 8:58, Q4 8:51 (miss), Q4 6:05 (miss), Q4 2:06.
- **Coleman, every shot** (14 of 16). Varese: Q1 9:48, Q1 7:35, Q1 5:51, Q2 6:38, Q2 5:20, Q2 5:01, Q4 5:25. At Verona: Q1 5:31 (miss), Q2 7:44, Q2 7:15, Q3 7:06, Q4 5:02. Trento: Q1 8:59, Q2 7:35, Q2 4:17, Q4 8:07 (miss).
- What Cantù's defense gives up: [clips on the defense page](defense_tendencies.html#clips).
