title: 
reviewed: no
generated: 21f2eabd14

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

# APU Old Wild West Udine vs BC Roma

{{ header }}

{{ more_analysis }}

[The story version of this analysis: the main findings, one screen at a time](story.html)

## Key points

Based on the data only: Serie A, 11 games each (Synergy pull of 14 Dec 2026, ranks over the 16 Serie A teams; official LBA box scores and play-by-play for the automatic tables).

- ==Udine is 5-6, tenth==, two wins ahead of BC Roma (3-8): [standings](#lba-so-far-results-and-standings).
- ==A top-five defense and the 15th offense==, the opposite of BC Roma: [team comparison](#bc-roma-and-udine-compared).
- ==45% of the shots are threes and 30% go in, the lowest percentage of the league==: [shot selection](#shot-selection).
- ==Sisko, the point guard, has not played since 8 Nov; Bendzius missed the last three games==: [roster](#roster-starting-five-and-bench).
- ==Battle scores 19 points a game==: [key players](#key-players).
- ==The defense is 2nd against the ball handler and against spot-ups, 12th in transition==: [defense](defense_tendencies.html#what-they-allow).
- First game of the season between the two teams. Where it is decided: [what to expect](#what-to-expect).

## LBA so far: results and standings

- Udine is 5-6 (10th); BC Roma is 3-8 (13th).
- At home 3-2 (wins against Scafati, Tortona and Trieste; losses to Trento and Milano). Away 2-4, the two wins by one basket: 85-84 at Cantù, 84-81 at Varese.
- Last five: won at Varese, lost to Milano 70-83, lost at Verona 89-97, beat Trieste 81-70, lost at Virtus Bologna 78-90 (13 Dec).

<!-- more -->

Udine's last game in the data is of 13 Dec (at Virtus Bologna), BC Roma's of 12 Dec (Napoli, 69-79).

- Udine's loss in Rome on 25 Oct (75-81) was against Maxima Roma, the other club of the city.

{{ standings }}

{{ figure: 01_results_timeline }}

## BC Roma and Udine compared

- **Offense**: Udine scores 0.90 points per possession (15th of 16), BC Roma 1.05 (2nd). Udine has the lowest effective field-goal percentage of the league (49.5%), BC Roma the highest (57.6%).
- **Defense**: the other way round. Udine allows 0.94 (5th), BC Roma 1.06 (16th).
- **Turnovers**: Udine loses the ball on 16.0% of its possessions (4th most), BC Roma on 13.8% (5th fewest).
- **Rebounds**: Udine takes 74.6% of the defensive rebounds (3rd) and 30.7% of the offensive ones (6th); BC Roma 69.6% (8th) and 26.6% (15th).
- **Pace**: close, 89 possessions a game for Udine (8th) and 92 for BC Roma (3rd); Udine almost never runs ([offense](offense_tendencies.html#play-types-and-sets)).

<!-- more -->

Synergy, Serie A, 11 games each; rank over the 16 teams, 1 = best for the team unless the row says otherwise.

| | Udine | Rank (16) | BC Roma | Rank (16) |
|---|---:|---:|---:|---:|
| Points per 100 possessions | 89.7 | 15 | 105.3 | 2 |
| Effective field-goal % | 49.5% | 16 | 57.6% | 1 |
| Two-point % | 53.2% | 11 | 59.8% | 1 |
| Three-point % | 30.0% | 16 | 36.8% | 3 |
| Catch-and-shoot three-point % | 30.1% | 16 | 37.6% | 6 |
| Share of shots from three (1 = highest) | 45.5% | 5 | 46.7% | 4 |
| At the rim % | 59.8% | 13 | 67.5% | 2 |
| Turnovers per 100 possessions | 16.0 | 13 | 13.8 | 5 |
| Free-throw attempts per 100 shots | 26.2 | 16 | 26.8 | 15 |
| Free-throw % | 77.3% | 5 | 80.9% | 1 |
| Offensive rebounds, share of the available | 30.7% | 6 | 26.6% | 15 |
| Assisted field goals | 59.8% | 7 | 57.9% | 10 |
| Possessions per game (1 = highest) | 89.5 | 8 | 92.1 | 3 |
| Points allowed per 100 possessions | 94.2 | 5 | 106.1 | 16 |
| Opponents' effective field-goal % | 51.0% | 3 | 56.7% | 15 |
| Opponents' three-point % | 32.3% | 4 | 37.9% | 14 |
| Opponents' at the rim % | 57.0% | 3 | 65.6% | 14 |
| Turnovers forced per 100 possessions | 14.3 | 8 | 13.2 | 13 |
| Defensive rebounds, share of the available | 74.6% | 3 | 69.6% | 8 |
| Opponents' free-throw attempts per 100 shots | 35.8 | 12 | 39.1 | 13 |
| Steals per game | 7.4 | 3 | 6.0 | 10 |

{{ comparison }}

{{ figure: 09_basic_stats }}

- The automatic table uses the official box scores, the table above Synergy: possessions and a few events are counted differently, so small differences are expected.
- Small sample: 11 games each.

## Roster, starting five and bench

- **Valentine, Battle and Mobio** started the last five games. **Calzavara** started the last two at point guard, **McGlynn** four of the last five at center.
- **Sisko** (8.9 points, 5.7 assists in 25 minutes) played 9 minutes on 8 Nov and has missed the four games since. **Bendzius** has missed the last three.
- **Minchev** played his first two games on 6 and 13 Dec: 22 and 20 minutes.
- **Bucarelli** played 22 minutes in each of the last three games (13 on average before); **Cavallero** 20 in the last one.
- Check who is available.

<!-- more -->

- Minutes a game: Valentine 29.4, Battle 28.3, Sisko 25.1 (7 games), Calzavara 24.1, Mobio 22.3, Spencer 21.5, McGlynn 17.6, Bendzius 16.8 (8), Bucarelli 15.7, Cavallero 8.9.
- Spencer comes off the bench and plays more than McGlynn, the starting center.
- Most used five-man units (Synergy, possessions in attack and points per 100 possessions scored minus allowed): Sisko, Mobio, Battle, Valentine, McGlynn 79 (+6); the same with Spencer for McGlynn 61 (-15); Sisko, Bendzius, Battle, Valentine, Spencer 44 (-22). Without Sisko: Calzavara, Mobio, Battle, Valentine with Spencer 42 (-23) or with McGlynn 41 (-17).
- With and without (points per 100 possessions, scored minus allowed): with Battle on the court +2, without him -19 (677 possessions on). With Valentine -10, without him +12 (719 on, 265 off).

{{ roster }}

{{ figure: 02_starters_bench }}

{{ figure: 03_minutes }}

{{ figure: 11_starting_fives }}

{{ figure: 13_rotation_by_minute }}

## Shot selection

- ==Threes are 45% of the shots (5th highest share) and 30.0% go in (16th)==: 101 of 337.
- A third of the attempts are at the rim (147 of 246, 60%, 13th); 14% are mid-range, made at 42% (6th).
- The fewest free throws of the league: 26 attempts per 100 shots.
- Who takes which shots: [individual tendencies](individual_tendencies.html#shot-attempts-3pt-paint-and-mid-range).

<!-- more -->

Synergy shot list, 741 field-goal attempts in 11 Serie A games.

| Zone | Made / taken | % | Rank (16) | % allowed | Rank (16) |
|---|---:|---:|---:|---:|---:|
| At the rim | 147 / 246 | 59.8% | 13 | 57.0% | 3 |
| Rest of the paint | 24 / 52 | 46.2% | 2 | 40.5% | 10 |
| Mid-range | 44 / 106 | 41.5% | 6 | 48.7% | 14 |
| Corner three | 26 / 83 | 31.3% | 15 | 30.3% | 2 |
| Three above the break | 75 / 254 | 29.5% | 16 | 33.0% | 9 |

- 239 of the 337 threes are catch-and-shoot (30.1%, the lowest of the 16); the ones tagged as open go in at 34% (33 of 97, 14th).
- Free throws (Synergy): 151 of 196. Calzavara 52 attempts (39 made), Battle 46 (40), Bendzius 19 (15), Bucarelli 17 (11).

{{ figure: 04_scoring_sources }}

{{ figure: 05_shooting }}

{{ figure: 06_hot_spots }}


## Key players

- **Battle** (18.8 points, 28 minutes): the scorer, off the catch and off screens; 27 points in the last game.
- **Valentine** (11.3 points, 5.4 rebounds, 29 minutes): 88 of his 121 shots are threes (27 made).
- **Calzavara** (11.2 points, 4.3 assists): the point guard with Sisko out; 52 free throws.
- **Spencer** (5.5 points, 6.5 rebounds, 12 blocks) and **McGlynn** (6.6 points, 5.4 rebounds): the two centers, no outside shot.
- **Bucarelli** (6.0 points, 3.0 assists): the second ball handler, more minutes lately.
- Lines per player: [individual tendencies](individual_tendencies.html#key-points).

<!-- more -->

{{ figure: 07_key_players }}

{{ figure: 08_shot_distribution }}

{{ figure: 10_major_factors }}


## What to expect

From the numbers only (11 Serie A games each, so tendencies, not predictions; ranks over the 16 teams, 1 = best, Synergy leaderboards and defensive pull of 14 Dec):

- **The 2nd offense against the 5th defense**, and the 15th offense against the 16th defense ([comparison](#bc-roma-and-udine-compared)).
- **The ball handler.** BC Roma's pick-and-roll ball handler is 2nd in points per possession (1.01); Udine's defense on him is 2nd (0.78).
- **The fast break.** BC Roma runs on 16% of its possessions (4th highest share); Udine's transition defense is 12th and opponents already run on 15% against it. Udine runs less than any team.
- **The roll man.** 9% of BC Roma's possessions (3rd highest share), 7th in points per possession; Udine's defense on him is 12th.
- **Udine's threes.** The lowest percentage of the league on the 5th highest volume, against a BC Roma defense that allows 37.9% (14th) and is 15th on spot-ups.
- **Second chances.** Udine is 6th in offensive rebounds; BC Roma allows the most points per put-back of the 16.

<!-- more -->

- **Spot-ups.** BC Roma's most frequent play (25% of the possessions) and 3rd in points per possession; Udine's defense on it is 2nd. On the catch, Udine allows 25% on the threes tagged as guarded (the lowest of the 16) and 46% on the open ones (the highest).
- **Isolations.** Udine is 2nd in attack (1.08, on 5% of the possessions); BC Roma is 1st in attack and 14th in defense on them.
- **Post-ups.** Udine's defense is 14th and sends the post player to the line (0.8 free throws per shot); BC Roma's post-ups are 4th, on 3% of its possessions. Udine's own post-ups are 15th against the 16th defense.
- **Cuts.** Udine's defense is 1st; BC Roma's cuts are 4th.
- **Off-screen plays.** Udine uses them more than any team (7% of the possessions) for 0.88 (11th); BC Roma's defense on them is 8th.
- **Turnovers.** Udine loses the ball often (4th most); BC Roma forces few (13th).
- **Free throws.** The two teams that go to the line least; both defenses send opponents there (12th and 13th).
- All the play-type numbers: [offense](offense_tendencies.html#play-types-and-sets) and [defense](defense_tendencies.html#what-they-allow).

### Metrics to check during/after the game

- BC Roma's fast-break possessions and points.
- Points per possession of BC Roma's ball handler and roll man.
- BC Roma's catch-and-shoot threes: guarded or open.
- Udine's three-point attempts and percentage; Valentine's and Battle's.
- Udine's offensive rebounds and put-back points.
- Udine's turnovers.
- Who starts at point guard for Udine, and whether Sisko and Bendzius play.

### Other checks

- The samples are small (11 games); Sisko has 7 games, Bendzius 8, Minchev 2.
- Synergy data: `data/synergy/udine_2026-12-19/README.md`, `data/synergy/defense_udine_2026-12-19/` and `data/synergy/key_numbers_udine_2026-12-19/README.md`.
- Synergy and the official box scores count possessions and a few events differently, so small differences between tables are expected.
- Quick numbers on one page: [key numbers](key_numbers.html).

### Clips suggested

Quarter and time left on the clock, last three games (at Verona 22 Nov, Trieste 6 Dec, at Virtus Bologna 13 Dec). From the Synergy shot list, not yet checked on film.

- **Calzavara's own shots out of the pick-and-roll** (6 of 17). At Verona: Q1 3:58, Q1 1:47 (miss), Q2 8:42 (miss), Q2 3:44, Q2 3:02 (miss), Q3 9:29 (miss), Q3 8:16 (miss), Q3 4:50, Q3 3:15 (miss). Trieste: Q1 1:10 (miss), Q3 5:35 (miss). At Virtus Bologna: Q1 7:23 (miss), Q1 0:39, Q3 8:59 (miss), Q3 7:01 (miss), Q3 5:35, Q4 3:23.
- **Battle off screens** (2 of 7). At Verona: Q1 1:15 (miss), Q1 0:06. Trieste: Q1 8:26 (miss). At Virtus Bologna: Q1 1:50, Q3 4:18 (miss), Q3 2:58 (miss), Q4 4:47 (miss).
- **Valentine's threes off the dribble after a screen** (2 of 5). At Verona: Q1 0:37 (miss), Q4 7:16, Q4 6:08. Trieste: Q2 2:40 (miss), Q3 6:09 (miss).
- What Udine's defense gives up: [clips on the defense page](defense_tendencies.html#clips).
