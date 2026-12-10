"""Fill the data block of a story page (weekly/games/<date>/story.html) from the Hudl Instat feed only.

Usage:
    python -m hudl.story_data "Dolomiti Energia Trentino" 2026-12-06
    python -m hudl.story_data "GeVi Napoli" 2026-12-12 --roster "Napoli Basketball"
    python -m hudl.story_data "BC Lietkabelis Panevezys" 2026-12-09 --league EuroCup

The story page draws its own charts from one JSON block; this script rebuilds that block with the
tables of ``hudl.opponent_report`` and writes it back into the page. The text of the page is never
touched. Photos, roles and jersey numbers come from the roster: data/team_rosters.csv for a Serie A
club, the matchup report of the day (auto.json) for the others.
"""
from __future__ import annotations

import argparse
import json
import re
import unicodedata
from pathlib import Path

import numpy as np
import pandas as pd

from hudl import opponent_report as report
from hudl.pull import RAW_DIR

ROOT = Path(__file__).resolve().parents[1]
DATA_BLOCK = re.compile(r'(<script id="story-data" type="application/json">).*?(</script>)', re.S)
LEAGUE_NAMES = {"LBA": "Serie A", "EuroCup": "EuroCup"}
EUROCUP_ID_PREFIX = "ec_"
EUROCUP_PHOTOS = ROOT / "data" / "eurocup" / "photos"
MIN_DRIVES = 15
QUARTERS, MINUTES = 4, 10
MIN_ON_OFF_MINUTES = 100
ROLE_ORDER = {
    "Playmaker": 0, "Play/Guardia": 1, "Guardia": 1, "Guard": 1, "Guardia/Ala": 2, "Ala": 3, "Forward": 3,
    "Ala/Centro": 4, "Centro": 4, "Center": 4,
}
UNKNOWN_ROLE = 3
COMPARISON = [
    "Points per 100 possessions", "Points allowed per 100 possessions", "Turnovers per 100 possessions",
    "Effective FG%", "Opponents' effective FG%", "Defensive rebound %", "Paint points per game",
]
COVERAGES = ["over", "switch", "under", "hedge", "double"]
GENERIC_WORDS = {"Basket", "Pallacanestro", "BC", "WKS", "SK", "Koleji"}
TWO_WORD_CITIES = {"Roma", "Emilia"}
FIRST_NAME_PREFIX = 3
TWO_FACES = [
    "Points allowed per 100 possessions", "Opponents' effective FG%", "Opponents' free throws per 100 FGA",
    "Defensive rebound %", "Points per 100 possessions",
    "Turnovers per 100 possessions",
]
MIN_PLAYS = 10
SCREEN_EVENT = "Pick''n''Roll"
HANDLER_PLAY = "P&R ball handler"
SCREENER_PLAYS = {"P&R roll man": "Roll man", "Pick and pop": "Pick and pop"}
SOLUTIONS = ["Three off the dribble", "Floater or mid-range", "Drive to the rim", *SCREENER_PLAYS.values()]
MIN_SCREENS = 40
POSSESSION = ["match_id", "possession_number"]
ASSIST_PAIRS = 6
ASSIST_PLAYS = 3
ISOLATION_PLAY = "Isolation"
HAND_SHOTS = ["Jumper", "Floater", "Hook"]   # shots taken with the strong hand (lay-ups use both)
MIN_HAND_SHOTS = 5
SIDES = ["Drives left", "Drives right", "Shoots, left side", "Shoots, right side"]   # shoots: no drive


def short_club(name: str) -> str:
    """Return the city of a club name ("De' Longhi Treviso" -> "Treviso"; "Maxima Roma" and "Reggio Emilia" stay)."""
    words = [w for w in name.split() if w not in GENERIC_WORDS]
    return " ".join(words[-2:]) if words[-1] in TWO_WORD_CITIES else words[-1]


def roster_of(day: str, lba_team: str) -> pd.DataFrame:
    """Return the roster of the opponent: photo key, first name (or its initial), surname, role and number.

    Args:
        day: ISO date of the game (the matchup report of that day is used for a club outside Serie A).
        lba_team: Club name as in data/team_rosters.csv; a club not found there is read from the report.

    Raises:
        FileNotFoundError: If the club is not in Serie A and the matchup report of that day is missing.
    """
    rosters = pd.read_csv(ROOT / "data" / "team_rosters.csv")
    club = rosters[rosters.team == lba_team]
    if len(club):
        return pd.DataFrame({
            "id": club.player_id.astype(int).values, "first": club.name.str.lower().values,
            "surname": club.surname.str.lower().values,
            "role": [ROLE_ORDER.get(role, UNKNOWN_ROLE) for role in club.role],
            "number": club.number.fillna(-1).astype(int).values,
        })
    folder = next(iter(sorted((ROOT / "reports").glob(f"matchup_*_before_{day}"))), None)
    if folder is None:
        raise FileNotFoundError(f"{lba_team} is not in data/team_rosters.csv and there is no matchup report for {day}")
    auto = json.loads((folder / "auto.json").read_text(encoding="utf-8"))
    rows = [r for r in auto["roster"] if r.get("player_id")]
    keys = [str(r["player_id"]).removeprefix(EUROCUP_ID_PREFIX) for r in rows]
    return pd.DataFrame({
        "id": keys, "first": [key.rsplit("_", 1)[-1] for key in keys],
        "surname": [r["name"].lower() for r in rows],
        "role": [ROLE_ORDER.get(r.get("pos"), UNKNOWN_ROLE) for r in rows],
        "number": [int(r["number"]) if str(r.get("number", "")).isdigit() else -1 for r in rows],
    })


def plain(name: str) -> str:
    """Return a lower-case name without accents ("Totè" -> "tote")."""
    return unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode("ascii").lower()


def match_roster(full_names: list[str], roster: pd.DataFrame) -> dict[str, dict]:
    """Map Hudl full names to the photo key, role and number, by surname and, when two share it, first name."""
    matched = {}
    for full in full_names:
        lower = plain(full)
        same = roster[[lower.endswith(plain(s)) for s in roster.surname]]
        if len(same) > 1:
            same = same[[lower.startswith(plain(f)[:FIRST_NAME_PREFIX]) for f in same["first"]]]
        if len(same) == 1:
            key = same.id.iloc[0]
            matched[full] = {
                "id": key if isinstance(key, str) else int(key), "role": int(same.role.iloc[0]),
                "number": int(same.number.iloc[0]),
            }
    return matched


def presence(events: pd.DataFrame, calendar: pd.DataFrame, team: str) -> pd.DataFrame:
    """Return the share of the playing time each player is on the court in each minute of each quarter.

    Returns:
        A frame indexed by (quarter, minute) with one column per player (0 to 1; each row sums to 5).
    """
    seconds: dict[tuple[int, int, str], float] = {}
    team_matches = calendar[(calendar.team1_name == team) | (calendar.team2_name == team)]
    for match in team_matches.itertuples():
        first = match.team1_name == team
        units = json.loads((RAW_DIR / "games" / match.match_id / "fives.json").read_text(encoding="utf-8"))
        members = {
            str(u["unit_num"]): [f"{p['first_name']} {p['lastname']}".replace("''", "'") for p in u["players"]]
            for u in units["data"]["first_team" if first else "second_team"]["units"]
        }
        column = "team1_unit_num" if first else "team2_unit_num"
        game = events[(events.match_id == match.match_id) & events[column].notna() & (events.half <= QUARTERS)]
        game = game.sort_values(["half", "second_clear"])
        length = game.groupby("half").second_clear.diff().shift(-1).clip(lower=0).fillna(0)
        minute = (game.second_clear // 60).clip(0, MINUTES - 1).astype(int)
        for unit, quarter, m, s in zip(game[column], game.half.astype(int), minute, length):
            for player in members.get(unit, []):
                seconds[(quarter, m, player)] = seconds.get((quarter, m, player), 0.0) + s
    frame = pd.Series(seconds).unstack(fill_value=0.0)
    return frame.div(frame.sum(axis=1) / 5, axis=0)


def rotation(shares: pd.DataFrame, names: dict[str, str], roles: dict[str, int]) -> list:
    """Return, for each quarter and minute, the five most frequent players by role and the other options."""
    quarters = []
    for quarter in range(1, QUARTERS + 1):
        minutes = []
        for minute in range(MINUTES):
            row = shares.loc[(quarter, minute)].sort_values(ascending=False)
            row = row[row > 0.01]
            five = sorted(row.index[:5], key=lambda p: roles.get(p, UNKNOWN_ROLE))
            pair = lambda p: [names[p], round(float(row[p]), 2)]  # noqa: E731
            minutes.append({"lanes": [pair(p) for p in five], "alts": [pair(p) for p in row.index[5:]]})
        quarters.append(minutes)
    return quarters


def play_types(table: pd.DataFrame, team: str) -> list[dict]:
    """Return play type, share, points per possession and league rank of one team."""
    return [
        {"type": play, "share": float(r.share), "ppp": float(r.ppp), "rank": int(r["rank"])}
        for play, r in table.loc[team].sort_values("share", ascending=False).iterrows()
    ]


def two_faces(team_games: pd.DataFrame, team: str) -> dict:
    """Return value and rank of ``team`` in each competition it plays for the stats of ``TWO_FACES``."""
    tables = {competition: report.team_table(team_games, competition) for competition in report.TOURNAMENTS}
    tables = {competition: table for competition, table in tables.items() if team in table.index}
    return {
        "teams": {competition: len(table) for competition, table in tables.items()},
        "rows": [
            {"stat": stat, **{c: {"value": float(t.at[team, stat]), "rank": int(t.at[team, f"{stat} rank"])}
                              for c, t in tables.items()}}
            for stat in TWO_FACES
        ],
    }


def player_play_types(
    player_games: pd.DataFrame, plays: pd.DataFrame, team: str, names: dict[str, str]
) -> dict[str, list[dict]]:
    """Return, per player, the play types with ``MIN_PLAYS`` possessions or more, most used first.

    Possessions are Hudl's own count over every game of both competitions; the share is of all
    the plays of the player, the points per possession include the free throws of fouled shots.
    """
    table = pd.DataFrame({"plays": report.feed_possessions(player_games[player_games.team == team], ["player"])})
    own = plays[(plays.team_name == team) & plays.play.notna()]
    table["points"] = own.groupby(["player_name", "play"]).points.sum().reindex(table.index).fillna(0)
    table["share"] = table.plays / table.groupby(level=0).plays.transform("sum")
    table = table[table.plays >= MIN_PLAYS].sort_values("plays", ascending=False)
    return {
        names[player]: [
            {"type": play, "n": int(r.plays), "share": round(float(r.share), 3), "ppp": round(r.points / r.plays, 2)}
            for (_, play), r in group.iterrows()
        ]
        for player, group in table.groupby(level=0) if player in names
    }


def shooting_hands(plays: pd.DataFrame, team: str, names: dict[str, str]) -> dict[str, list]:
    """Return, per player, [hand, shots with that hand, shots] over his jumpers, floaters and hooks.

    Players with fewer than ``MIN_HAND_SHOTS`` such shots are left out.
    """
    shots = plays[(plays.team_name == team) & plays.is_fga & plays.shot_type.isin(HAND_SHOTS) & plays.hand.isin(["Left", "Right"])]
    counts = shots.groupby(["player_name", "hand"]).size().unstack(fill_value=0)
    counts = counts[counts.sum(axis=1) >= MIN_HAND_SHOTS]
    return {
        names[player]: [row.idxmax(), int(row.max()), int(row.sum())]
        for player, row in counts.iterrows() if player in names
    }


# Totals of a group of plays: plays, points, field goals made and attempted (a shooting foul is a play, not a shot).
PLAY_STATS = {"n": ("points", "size"), "pts": ("points", "sum"), "fgm": ("made", "sum"), "fga": ("is_fga", "sum")}


def side_splits(plays: pd.DataFrame, team: str, names: dict[str, str]) -> dict[str, dict[str, list[dict]]]:
    """Return, per player, how his pick-and-roll and isolation plays split between left and right.

    A play is a drive to the left or to the right when Hudl tags it so; the others (pull-ups and
    threes) are split by the side of the floor the shot is taken from, seen from behind the offense.
    Turnovers have no direction in the feed and are left out. The feed has no position of the screen.

    Returns:
        Player -> {"pnr": rows, "iso": rows}: one row per entry of ``SIDES`` with plays, points and
        field goals made and attempted (``n``, ``pts``, ``fgm``, ``fga``) and, among them, those of
        the three-point shots and fouled threes (``n3``, ``pts3``, ``fgm3``, ``fga3``).
        A play type is present with ``MIN_PLAYS`` plays or more; isolation only when the player
        scores at least the average points per isolation of all the teams in the feed.
    """
    located = plays[plays.court_x.notna()]
    located = located.assign(side=np.select(
        [located.drive == "Drives Left", located.drive == "Drives Right", located.court_x > 0], SIDES[:3], default=SIDES[3]
    ))
    isolation_average = plays[plays.play == ISOLATION_PLAY].points.mean()
    own = located[(located.team_name == team) & located.player_name.isin(names)]
    result: dict[str, dict[str, list[dict]]] = {}
    for key, play in (("pnr", HANDLER_PLAY), ("iso", ISOLATION_PLAY)):
        for player, group in own[own.play == play].groupby("player_name"):
            if len(group) < MIN_PLAYS or (key == "iso" and group.points.mean() < isolation_average):
                continue
            threes = group[group.action_name.str.startswith("3")]
            totals = [frame.groupby("side").agg(**PLAY_STATS).reindex(SIDES, fill_value=0) for frame in (group, threes)]
            result.setdefault(names[player], {})[key] = [
                {"label": side, **{f"{stat}{suffix}": int(table.at[side, stat])
                                   for table, suffix in zip(totals, ("", "3")) for stat in PLAY_STATS}}
                for side in SIDES
            ]
    return result


def pick_and_roll(events: pd.DataFrame, plays: pd.DataFrame, team: str, names: dict[str, str]) -> list[dict]:
    """Return how the pick-and-rolls of each main ball handler end, most screens first.

    Hudl tags a ball screen when the possession ends with a shot or a shooting foul of the ball
    handler, the roll man or the screener who pops out, so turnovers and passes to other shooters
    are not counted.

    Returns:
        One row per handler with ``MIN_SCREENS`` screens or more: his screens (``n``), most frequent
        screener, and per entry of ``SOLUTIONS`` the plays, points and field goals made and attempted.
    """
    screens = events[(events.action_name == SCREEN_EVENT) & (events.team_name == team)]
    screens = screens.sort_values(["half", "second_clear"]).drop_duplicates(POSSESSION, keep="last")
    screens = screens[[*POSSESSION, "player_name", "teammate_name"]].set_axis(
        [*POSSESSION, "screener", "handler"], axis=1
    )
    endings = plays[(plays.team_name == team) & plays.play.isin([HANDLER_PLAY, *SCREENER_PLAYS])]
    endings = endings.sort_values(["half", "second_clear"]).drop_duplicates(POSSESSION, keep="last")
    merged = screens.merge(endings, on=POSSESSION)
    kept = merged.play == HANDLER_PLAY
    merged["solution"] = np.select(
        [~kept, merged.action_name.str.startswith("3"), merged.zone == "Rim"],
        [merged.play.map(SCREENER_PLAYS), "Three off the dribble", "Drive to the rim"],
        default="Floater or mid-range",
    )
    handlers = merged.handler.value_counts()
    rows = []
    for handler in handlers[handlers >= MIN_SCREENS].index:
        own = merged[merged.handler == handler]
        totals = own.groupby("solution").agg(**PLAY_STATS).reindex(SOLUTIONS, fill_value=0)
        partner = own.screener.value_counts()
        rows.append({
            "name": names[handler], "n": len(own),
            "screener": names[partner.index[0]], "screenerN": int(partner.iloc[0]),
            "solutions": [
                {"label": label, **{stat: int(totals.at[label, stat]) for stat in PLAY_STATS}} for label in SOLUTIONS
            ],
        })
    return rows


def assist_pairs(plays: pd.DataFrame, team: str, names: dict[str, str]) -> list[dict]:
    """Return the most frequent passer and scorer pairs with the play and the kind of shot they come from most.

    Returns:
        One row per pair, most assists first: passer, scorer, assists, the ``ASSIST_PLAYS`` most
        frequent play types of the basket with their counts, and the most frequent kind of shot
        (threes, at the rim, other twos) with its count.
    """
    made = plays[(plays.team_name == team) & plays.made & plays.assist_name.notna()]
    made = made.assign(
        shot=np.select([made.is_three, made.zone == "Rim"], ["threes", "baskets at the rim"], "twos away from the rim")
    )
    rows = []
    for (passer, scorer), count in made.groupby(["assist_name", "player_name"]).size().nlargest(ASSIST_PAIRS).items():
        pair = made[(made.assist_name == passer) & (made.player_name == scorer)]
        play, shot = pair.play.value_counts(), pair.shot.value_counts()
        rows.append({
            "passer": names[passer], "scorer": names[scorer], "n": int(count),
            "plays": [[kind, int(n)] for kind, n in play.head(ASSIST_PLAYS).items()],
            "shot": shot.index[0], "shotN": int(shot.iloc[0]),
        })
    return rows


SHOT_KINDS = {"twos": "2-pt field goals", "threes": "3-pt field goals", "ft": "Free throws"}


def shot_totals(total: pd.DataFrame, player: object) -> dict[str, list[int]]:
    """Return the two-point, three-point and free-throw totals of ``player`` as [made, attempted].

    Args:
        total: Summed box-score lines, one row per player.
        player: Index label of the player's row.
    """
    return {
        key: [int(total.at[player, f"{column} made"]), int(total.at[player, f"{column} attempted"])]
        for key, column in SHOT_KINDS.items()
    }


def all_games_lines(
    player_games: pd.DataFrame, plays: pd.DataFrame, team: str, names: dict[str, str], roster: dict[str, dict]
) -> list[dict]:
    """Return the line of every player of ``team`` over both competitions, most minutes first.

    Returns:
        One row per player: photo key and number from ``roster`` (the output of ``match_roster``), games played, total minutes, per-game minutes, points, rebounds,
        assists and turnovers, two-point, three-point and free-throw shots as [made, attempted], plays and points
        per play (None without plays).
    """
    games = player_games[(player_games.team == team) & (player_games["Seconds on the court"] > 0)]
    total = games.groupby("player").sum(numeric_only=True)
    count = games.groupby("player").size()
    tagged = plays[(plays.team_name == team) & plays.play.notna()]
    points = tagged.groupby("player_name").points.sum()
    possessions = report.feed_possessions(games, ["player"]).groupby(level=0).sum()
    per_game = lambda column, player: round(float(total.at[player, column] / count[player]), 1)  # noqa: E731
    return [
        {
            "id": roster.get(player, {}).get("id"), "number": roster.get(player, {}).get("number"),
            "name": names[player], "full": player, "games": int(count[player]),
            "minutes": round(float(total.at[player, "Seconds on the court"]) / 60),
            "min": round(float(total.at[player, "Seconds on the court"]) / 60 / count[player], 1),
            "pts": per_game("Points", player), "reb": per_game("Rebounds", player),
            "ast": per_game("Assists", player), "tov": per_game("Turnovers", player),
            **shot_totals(total, player),
            "plays": int(possessions.get(player, 0)),
            "ppp": round(float(points.get(player, 0)) / possessions[player], 2) if possessions.get(player, 0) else None,
        }
        for player in total["Seconds on the court"].sort_values(ascending=False).index if player in names
    ]


def drives(plays: pd.DataFrame, team: str, names: dict[str, str]) -> list[list]:
    """Return [player, drives left, drives right] for the players with ``MIN_DRIVES`` drives or more, most first."""
    tags = report.shot_tags(plays, team)[["Drives left", "Drives right"]].astype(int)
    tags = tags[tags.sum(axis=1) >= MIN_DRIVES]
    order = tags.sum(axis=1).sort_values(ascending=False).index
    return [[names[player], int(tags.at[player, "Drives left"]), int(tags.at[player, "Drives right"])] for player in order]


def eurocup_photo_key(full: str) -> str:
    """Return the file stem of a EuroCup photo: surname and first initial ("Milos Ilic" -> "ilic_m")."""
    first, surname = plain(full).lower().split()[0], plain(full).lower().split()[-1]
    return f"{surname}_{first[0]}"


def build(
    team: str, day: str, league: str = "LBA", lba_team: str | None = None, roles: dict[str, str] | None = None
) -> dict:
    """Return the story data of ``team`` before the game of ``day``, from the Hudl feed.

    Args:
        team: Club name as in the Hudl feed.
        day: ISO date of the game (folder under weekly/games).
        league: Competition of the game ("LBA" or "EuroCup"): team numbers, ranks and play types are of this one.
        lba_team: Club name in data/team_rosters.csv when it differs from the Hudl name.
        roles: Role (a key of ``ROLE_ORDER``) by Hudl full name, for players missing from the roster.

    Returns:
        The JSON-serialisable data block.
    """
    feed = report.load_feed()
    plays, team_games = feed.plays, feed.team_games
    us = report.REFERENCE_TEAM
    full_names = list(feed.events[feed.events.team_name == team].player_name.dropna().unique())
    names = report.short_names(pd.Series(full_names))
    lba_ids = match_roster(full_names, roster_of(day, lba_team or team))
    for full in set(full_names) - set(lba_ids):
        key = eurocup_photo_key(full)
        if (EUROCUP_PHOTOS / f"{key}.jpg").exists():
            lba_ids[full] = {"id": key, "role": UNKNOWN_ROLE, "number": None}
    lane_roles = {full: found["role"] for full, found in lba_ids.items()}
    lane_roles |= {full: ROLE_ORDER[role] for full, role in (roles or {}).items()}
    shares = presence(feed.events, feed.calendar, team)
    lines = report.player_lines(feed.player_games, plays, team).loc[league]
    box = feed.player_games
    league_total = box[(box.team == team) & (box.competition == league)].groupby("player").sum(numeric_only=True)
    results = report.results_table(feed.calendar, team)
    own = plays[plays.team_name == team]
    shots = own[own.is_fga].assign(pts=own.is_three.map({True: 3, False: 2}), name=own.player_name.map(names))
    zones = report.zone_table(plays, league, "team_name").loc[team].reindex(report.ZONES)
    allowed = report.zone_table(plays, league, "defense").loc[team].reindex(report.ZONES)
    table = report.team_table(team_games, league)
    coverage = report.coverage_table(team_games, league)
    clock = report.shot_clock_table(plays, league, team)
    on_off = report.on_off_table(report.lineup_stints(feed.events, feed.calendar, team), names)
    short_ids = {names[full]: found["id"] for full, found in lba_ids.items()}
    in_league = team_games[team_games.competition == league]
    league_games = in_league[in_league.team == team].sort_values("date")
    screens = feed.events[(feed.events.action_name == SCREEN_EVENT) & (feed.events.team_name == team)]
    last_game = max(feed.calendar[(feed.calendar.team1_name == team) | (feed.calendar.team2_name == team)].date)
    return {
        "team": team, "us": us, "day": day, "source": "Hudl Instat", "lastGame": str(last_game),
        "league": {"key": league, "name": LEAGUE_NAMES[league], "teams": len(table),
                   "games": int(table.at[team, "Games"]), "usGames": int(table.at[us, "Games"]),
                   "turnovers": round(float(in_league.Turnovers.mean()), 1)},
        "drives": drives(plays, team, names),
        "screens": {"total": len(screens),
                    "by": {names[p]: int(n) for p, n in screens.player_name.value_counts().items() if p in names}},
        "games": results.competition.value_counts().to_dict(),
        "results": [
            {"competition": r.competition, "opponent": short_club(r.opponent), "home": r.venue == "home",
             "scored": int(r.scored), "allowed": int(r.allowed)}
            for r in results.itertuples()
        ],
        "players": [
            {"id": lba_ids.get(full, {}).get("id"), "number": lba_ids.get(full, {}).get("number"),
             "name": names[full], "full": full, "games": int(r.Games),
             "min": float(r.Min), "pts": float(r.Pts), "ast": float(r.Ast),
             "tov": float(r.TO), "ppp": float(r["Points per play"]), **shot_totals(league_total, full)}
            for full, r in lines.sort_values("Min", ascending=False).iterrows()
        ],
        "shots": {
            name: group[["court_x", "court_y", "made", "pts"]].round().astype(int).values.tolist()
            for name, group in shots.groupby("name")
        },
        "zones": [
            {"zone": zone, "share": float(r.share), "fg": float(r.fg_pct), "made": int(r.made),
             "attempts": int(r.attempts), "rank": int(r.fg_rank), "allowedFg": float(allowed.fg_pct[zone]),
             "allowedRank": int(allowed.fg_rank[zone])}
            for zone, r in zones.iterrows()
        ],
        "offense": play_types(report.playtype_table(plays, team_games, league, "team_name"), team),
        "defense": play_types(report.playtype_table(plays, team_games, league, "defense"), team),
        "assists": assist_pairs(plays, team, names),
        "allgames": all_games_lines(feed.player_games, plays, team, names, lba_ids),
        "comparison": [
            {"stat": stat, "opp": float(table.at[team, stat]), "team": float(table.at[us, stat]),
             "oppRank": int(table.at[team, f"{stat} rank"]), "teamRank": int(table.at[us, f"{stat} rank"])}
            for stat in COMPARISON
        ],
        "coverage": {
            "labels": COVERAGES,
            **{key: [float(coverage.at[row, c]) for c in COVERAGES]
               for key, row in (("opp", team), ("team", us), ("league", "League average"))},
        },
        "onoff": [
            {"name": name, "id": short_ids.get(name), "diff": float(r["On minus off"]), "on": float(r["Net on"]),
             "off": float(r["Net off"]), "minutes": int(r["Minutes on"])}
            for name, r in on_off[on_off["Minutes on"] >= MIN_ON_OFF_MINUTES]
            .sort_values("On minus off", ascending=False).iterrows()
        ],
        "shotclock": {
            "bins": report.SHOT_CLOCK_LABELS,
            "share": [float(clock.iloc[0][f"{b} share"]) for b in report.SHOT_CLOCK_LABELS],
            "leagueShare": [float(clock.loc["Competition", f"{b} share"]) for b in report.SHOT_CLOCK_LABELS],
            "ppp": [float(clock.iloc[0][f"{b} points per play"]) for b in report.SHOT_CLOCK_LABELS],
            "leaguePpp": [float(clock.loc["Competition", f"{b} points per play"]) for b in report.SHOT_CLOCK_LABELS],
        },
        "turnovers": [int(v) for v in league_games.Turnovers],
        "faces": two_faces(team_games, team),
        "playtypes": player_play_types(feed.player_games, plays, team, names),
        "pnr": pick_and_roll(feed.events, plays, team, names),
        "hands": shooting_hands(plays, team, names),
        "sides": side_splits(plays, team, names),
        "rotation": rotation(shares, names, lane_roles),
    }


def main(
    team: str, day: str, league: str = "LBA", lba_team: str | None = None, roles: dict[str, str] | None = None
) -> None:
    """Write the data block of weekly/games/<day>/story.html in place.

    Raises:
        ValueError: If the page has no story-data block.
    """
    page = ROOT / "weekly" / "games" / day / "story.html"
    html = page.read_text(encoding="utf-8")
    if not DATA_BLOCK.search(html):
        raise ValueError(f"{page} has no story-data block")
    block = json.dumps(build(team, day, league, lba_team, roles), ensure_ascii=False, separators=(",", ":"))
    page.write_text(DATA_BLOCK.sub(lambda m: m.group(1) + block + m.group(2), html, count=1), encoding="utf-8")
    print(f"{page.relative_to(ROOT)}: data block {len(block) / 1024:.0f} KB")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("team", help="club name as in the Hudl feed")
    parser.add_argument("day", help="ISO date of the game")
    parser.add_argument("--league", default="LBA", choices=list(LEAGUE_NAMES))
    parser.add_argument("--roster", help="club name in data/team_rosters.csv when it differs from the Hudl name")
    parser.add_argument("--role", action="append", default=[], metavar="NAME=ROLE",
                        help="role of a player missing from the roster, e.g. \"Milos Ilic=Center\" (repeatable)")
    arguments = parser.parse_args()
    main(arguments.team, arguments.day, arguments.league, arguments.roster,
         dict(pair.split("=", 1) for pair in arguments.role))
