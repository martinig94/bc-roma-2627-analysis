"""Fill the data block of a story page (weekly/games/<date>/story.html) from the Synergy pulls only.

Usage:
    python -m synergy.story_data balkan 2026-12-15
    python -m synergy.story_data napoli 2026-12-12 --roster "Napoli Basketball"

Three folders of data/synergy are read, all of the competition of the game:
``<slug>_<date>/`` (lineups, shots with the game label), ``key_numbers_<slug>_<date>/`` (teams,
players, shots, games, box scores) and ``defense_<slug>_<date>/<competition>/`` (defensive situations).
The text of the page is never touched. Shirt numbers and roles are Synergy's; photos are matched
by name (data/eurocup/photos, or data/team_rosters.csv with ``--roster``).

Synergy has no substitutions, assists by pair, screens set or shot-clock times, so the page built
from it has no rotation by minute, no passer and scorer pairs and no shot-clock chart.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import pandas as pd

from hudl.story_data import (
    DATA_BLOCK,
    EUROCUP_PHOTOS,
    MIN_PLAYS,
    SOLUTIONS,
    UNKNOWN_ROLE,
    eurocup_photo_key,
    match_roster,
    roster_of,
    short_club,
)

ROOT = Path(__file__).resolve().parents[1]
SYNERGY = ROOT / "data" / "synergy"
COMPETITIONS = {"EuroCup": ("EuroCup", "EuroCup", "eurocup"), "LBA": ("LBA", "Serie A", "seriea")}
REFERENCE_TEAM = "BC Roma"
RIM_TENTHS_OF_FOOT = 60          # "at the rim" = two-point attempts within 6 ft (as in notebooks/key_numbers.py)
CM_PER_UNIT = 3.048              # Synergy x, y are tenths of a foot; the page draws centimetres from the rim
RIM_X, RIM_Y = 250, 330
PAINT_ZONE = "Z11-01-2pt"
CORNER_ZONES = ["Z11-12-3pt", "Z11-16-3pt"]
PLAY_TYPES = {
    "pnrbh": "P&R ball handler", "roll": "P&R roll man", "trans": "Transition", "iso": "Isolation", "post": "Post-up",
    "spot": "Spot-up", "putback": "Put-back", "cut": "Cut", "handoff": "Handoff", "offscreen": "Off screen",
}
ROLE_WORDS = [("Secondary ball handler", 1), ("ball handler", 0), ("wing", 2), ("Stretch", 3), ("big", 4)]
KICK_OUT = "Kick-out to a teammate"
PNR_SOLUTIONS = [*SOLUTIONS, KICK_OUT]
MIN_PNR_SHOTS = 30
MIN_DRIVES = 10                 # shots after a drive tagged left or right (spot-up drives and isolations)
MIN_ON_POSSESSIONS, MIN_OFF_POSSESSIONS = 150, 100
UNITS = 5
SITUATIONS = {   # defensive situations of the pull; press, time-outs and late clock overlap with the first three
    "man": "Half court, man", "zone": "Half court, zone", "trans": "Transition", "press": "When they press",
    "ato": "After a time-out", "shortclock": "Late in the clock",
}
PLAYER_TOKEN = re.compile(r"^\d+ (?!Pts$)(?=[A-Za-z])")


def per(numerator: pd.Series | float, denominator: pd.Series | float, scale: float = 1.0) -> pd.Series | float:
    """Return ``scale * numerator / denominator``."""
    return scale * numerator / denominator


def ranks(values: pd.Series, lower_is_better: bool = False) -> pd.Series:
    """Return the rank of each value, 1 for the best."""
    return values.rank(ascending=lower_is_better, method="min").astype(int)


def lane_of(role: object) -> int:
    """Return the lane (0 point guard to 4 center) of a Synergy offensive role."""
    return next((lane for word, lane in ROLE_WORDS if word in str(role)), UNKNOWN_ROLE)


def read_shots(path: Path) -> pd.DataFrame:
    """Return the shots of a key-numbers shot file with the players of each possession read from the description.

    Columns added: ``chain`` (the players in order, the last one is the shooter), ``tags`` (the words after the
    first player), ``shooter`` (the player of the row), ``pts`` (2 or 3), and ``court_x`` / ``court_y`` in centimetres from the rim
    (x > 0 is the offense's left, y grows towards midcourt).
    """
    shots = pd.read_csv(path)
    parts = shots.description.str.split(" > ")
    shots["chain"] = [[PLAYER_TOKEN.sub("", p) for p in row if PLAYER_TOKEN.match(p)] for row in parts]
    shots["tags"] = parts
    shots["shooter"] = shots.player.fillna(shots.chain.str[-1])   # the description sometimes spells a name differently
    shots["pts"] = shots.pointsAttempted.astype(int)
    shots["court_x"] = (shots.x - RIM_X) * CM_PER_UNIT
    shots["court_y"] = (RIM_Y - shots.y) * CM_PER_UNIT
    return shots


def team_stats(teams: pd.DataFrame) -> pd.DataFrame:
    """Return the comparison stats of every team with their ranks (``<stat> rank``, 1 = best), indexed by team id."""
    off = teams[teams.side == "off"].set_index("team_id")
    allowed = teams[teams.side == "def"].set_index("team_id").reindex(off.index)
    efg = lambda t: per(t.shotMade + 0.5 * t.shot3Made, t.shotAttempt, 100)
    table = pd.DataFrame({
        "Points per 100 possessions": per(off.pointMade, off.possessions, 100),
        "Points allowed per 100 possessions": per(allowed.pointMade, allowed.possessions, 100),
        "Turnovers per 100 possessions": per(off.turnover, off.possessions, 100),
        "Effective FG%": efg(off), "Opponents' effective FG%": efg(allowed),
        "Defensive rebound %": per(off.defreb, off.defreb + allowed.offreb, 100),
        "Paint points per game": per(2 * (off.rim_m + off.paint_m), off.gp),
    })
    low = {"Points allowed per 100 possessions", "Turnovers per 100 possessions", "Opponents' effective FG%"}
    for stat in list(table.columns):
        table[f"{stat} rank"] = ranks(table[stat], stat in low)
    return table.assign(Games=off.gp)


def zone_table(teams: pd.DataFrame, zones: pd.DataFrame, side: str) -> pd.DataFrame:
    """Return attempts, makes, percentage and rank per team and zone for the offense ("off") or the shots allowed ("def").

    Returns:
        A frame indexed by (team id, zone) with ``attempts``, ``made``, ``fg``, ``share`` and ``rank``
        (1 = highest percentage for the offense, lowest for the shots allowed).
    """
    own = teams[teams.side == side].set_index("team_id")
    corner = zones[(zones.side == side) & zones.zone.isin(CORNER_ZONES)].groupby("team_id")[["fga", "fgm"]].sum()
    corner = corner.reindex(own.index, fill_value=0)
    pairs = {
        "Rim": (own.rim_a, own.rim_m), "Paint": (own.paint_a, own.paint_m), "Mid-range": (own.mid_a, own.mid_m),
        "Corner three": (corner.fga, corner.fgm), "Above-break three": (own.three_a - corner.fga, own.three_m - corner.fgm),
    }
    table = pd.concat({zone: pd.DataFrame({"attempts": a, "made": m}) for zone, (a, m) in pairs.items()}, names=["zone"])
    table = table.swaplevel().sort_index()
    table["fg"] = per(table.made, table.attempts, 100)
    table["share"] = table.attempts / table.groupby(level=0).attempts.transform("sum")
    table["rank"] = table.groupby(level="zone").fg.rank(ascending=side == "def", method="min")
    return table


def play_types(teams: pd.DataFrame, side: str, team_id: str) -> list[dict]:
    """Return play type, share of the possessions, points per possession and rank (1 = best) of one team."""
    own = teams[teams.side == side].set_index("team_id")
    rows = []
    for key, label in PLAY_TYPES.items():
        ppp = per(own[f"pts_{key}"], own[f"poss_{key}"])
        rows.append({
            "type": label, "share": float(own.at[team_id, f"poss_{key}"] / own.at[team_id, "possessions"]),
            "ppp": float(ppp[team_id]), "rank": int(ranks(ppp, side == "def")[team_id]),
        })
    return sorted(rows, key=lambda r: -r["share"])


def results(games: pd.DataFrame, labels: pd.DataFrame, league: str) -> list[dict]:
    """Return the games of the opponent in order of date: opponent, home or away, points scored and allowed.

    Args:
        games: games.csv of the key-numbers pull.
        labels: Date and game label ("Away@Home") of the scouting shots.
        league: Key of the competition ("LBA" or "EuroCup").
    """
    own = games[games.who == "opp"].assign(day=lambda g: g.date.str[:10])
    scored = own[own.side == "off"].set_index("day").sort_index()
    allowed = own[own.side == "def"].set_index("day").pointMade
    sides = labels.drop_duplicates("date").set_index("date").game.str.split("@")
    home_label = pd.Series([name for pair in sides for name in pair]).mode()[0]
    return [
        {"competition": league, "opponent": short_club(game.vs), "home": sides[day][1] == home_label,
         "scored": int(game.pointMade), "allowed": int(allowed[day])}
        for day, game in scored.iterrows()
    ]


def player_lines(box: pd.DataFrame, box_games: pd.DataFrame, numbers: pd.Series, photos: dict[str, object],
                 names: dict[str, str]) -> list[dict]:
    """Return the line of every player, most minutes first: per-game numbers, shooting totals, plays and points per play."""
    played = box_games[box_games.seconds > 0]
    total, count = played.groupby("player").sum(numeric_only=True), played.groupby("player").size()
    box = box.assign(full=box.PLAYER.str.replace(r"^#\d+ ", "", regex=True)).set_index("full")
    shots = lambda player, made, taken: [int(box.at[player, made]), int(box.at[player, taken])]
    rows = []
    listed = box.index.intersection(list(names))      # a player without a possession has no line
    for player in total.seconds.sort_values(ascending=False).index.intersection(listed):
        games = int(count[player])
        rows.append({
            "id": photos.get(player), "number": int(numbers.get(player, -1)), "name": names[player], "full": player,
            "games": games, "minutes": round(total.at[player, "seconds"] / 60),
            "min": round(total.at[player, "seconds"] / 60 / games, 1), "pts": round(total.at[player, "points"] / games, 1),
            "reb": round((total.at[player, "offReb"] + total.at[player, "defReb"]) / games, 1),
            "ast": round(box.at[player, "AST"] / games, 1), "tov": round(total.at[player, "turnovers"] / games, 1),
            "twos": shots(player, "2 FG MADE", "2 FG ATT"), "threes": shots(player, "3 FG MADE", "3FG ATT"),
            "ft": shots(player, "FT MADE", "FT ATT"), "plays": int(box.at[player, "POSS"]),
            "ppp": round(float(box.at[player, "PPP"]), 2) if box.at[player, "POSS"] else None,
        })
    return rows


def player_play_types(players: pd.DataFrame, names: dict[str, str]) -> dict[str, list[dict]]:
    """Return, per player, the play types with ``MIN_PLAYS`` possessions or more, most used first."""
    result = {}
    for player in players.itertuples():
        rows = [
            {"type": label, "n": int(getattr(player, f"poss_{key}")),
             "share": round(getattr(player, f"poss_{key}") / player.possessions, 3),
             "ppp": round(getattr(player, f"pts_{key}") / getattr(player, f"poss_{key}"), 2)}
            for key, label in PLAY_TYPES.items() if getattr(player, f"poss_{key}") >= MIN_PLAYS
        ]
        if rows and player.name in names:
            result[names[player.name]] = sorted(rows, key=lambda r: -r["n"])
    return result


def pick_and_roll(shots: pd.DataFrame, names: dict[str, str]) -> list[dict]:
    """Return how the pick-and-rolls of each main ball handler end, most shots first.

    Only possessions that end with a field-goal attempt are in the Synergy shot list: shooting
    fouls and turnovers are not counted. The handler is the first player of the possession.

    Returns:
        One row per handler with ``MIN_PNR_SHOTS`` shots or more: the shots (``n``), the most frequent
        screener, and per entry of ``PNR_SOLUTIONS`` the shots, points and field goals made.
    """
    plays = shots[shots.tags.str[1] == "P&R Ball Handler"].copy()
    plays["handler"] = plays.chain.str[0]
    passed = plays.chain.str.len() > 1
    to_screener = passed & plays.tags.map(lambda tags: "P&R Roll Man" in tags)
    plays["solution"] = KICK_OUT
    plays.loc[to_screener, "solution"] = plays.tags.map(lambda tags: "Pick and pop" if "Pick and Pops" in tags else "Roll man")
    plays.loc[~passed, "solution"] = plays.tags.map(
        lambda tags: "Drive to the rim" if "To Basket" in tags else "Floater or mid-range"
    ).where(plays.pts == 2, "Three off the dribble")
    plays["points"] = plays.made * plays.pts
    handlers = plays.handler.value_counts()
    rows = []
    for handler in handlers[handlers >= MIN_PNR_SHOTS].index.intersection(list(names), sort=False):
        own = plays[plays.handler == handler]
        totals = own.groupby("solution").agg(n=("made", "size"), pts=("points", "sum"), fgm=("made", "sum"))
        totals = totals.reindex(PNR_SOLUTIONS, fill_value=0)
        partner = own[to_screener.loc[own.index]].shooter.value_counts()
        rows.append({
            "name": names[handler], "n": len(own),
            "screener": names.get(partner.index[0]) if len(partner) else None,
            "screenerN": int(partner.iloc[0]) if len(partner) else 0,
            "solutions": [
                {"label": label, "n": int(totals.at[label, "n"]), "pts": int(totals.at[label, "pts"]),
                 "fgm": int(totals.at[label, "fgm"]), "fga": int(totals.at[label, "n"])}
                for label in PNR_SOLUTIONS
            ],
        })
    return rows


def lineup_tables(lineups: pd.DataFrame, lanes: dict[str, int]) -> tuple[list[dict], list[dict]]:
    """Return the most used fives and the on/off table of the players from the lineup possessions.

    Args:
        lineups: opp_lineups_off_def.csv (possessions and points of each five, both ends).
        lanes: Lane (0 point guard to 4 center) by short name, to order the players of a five.

    Returns:
        ``units``: the ``UNITS`` fives with most possessions (players by lane, possessions, net points
        per 100 possessions). ``onoff``: per player with enough possessions on and off the floor, the
        net of the team with him, without him and the difference, best first.
    """
    lineups = lineups.assign(five=lineups.lineup.str.split(" / "))
    net = lambda rows: float(per(rows.pts.sum(), rows.poss.sum(), 100) - per(rows.opp_pts.sum(), rows.def_poss.sum(), 100))
    units = [
        {"players": sorted(row.five, key=lambda name: lanes.get(name, UNKNOWN_ROLE)), "poss": int(row.poss),
         "net": round(net(lineups.loc[[index]]), 1)}
        for index, row in lineups.nlargest(UNITS, "poss").iterrows() if row.def_poss
    ]
    onoff = []
    for name in sorted({name for five in lineups.five for name in five}):
        on = pd.Series([name in five for five in lineups.five], index=lineups.index)
        if lineups[on].poss.sum() >= MIN_ON_POSSESSIONS and lineups[~on].poss.sum() >= MIN_OFF_POSSESSIONS:
            onoff.append({"name": name, "on": round(net(lineups[on]), 1), "off": round(net(lineups[~on]), 1),
                          "diff": round(net(lineups[on]) - net(lineups[~on]), 1), "poss": int(lineups[on].poss.sum())})
    return units, sorted(onoff, key=lambda r: -r["diff"])


def defensive_situations(situations: pd.DataFrame, team: str) -> list[dict]:
    """Return share of the possessions defended and points allowed per possession by situation, with the league's.

    A situation the team never defended (no zone, for example) is left out. Teams are told apart by Synergy id:
    abbreviations are not unique in Serie A.
    """
    table = situations.pivot_table(index="team_id", columns="situation", values=["possessions", "pointMade"], aggfunc="sum")
    table = table.fillna(0)
    league = table.sum()
    return [
        {"label": label,
         "share": float(per(table.at[team, ("possessions", key)], table.at[team, ("possessions", "all")], 100)),
         "ppp": float(per(table.at[team, ("pointMade", key)], table.at[team, ("possessions", key)])),
         "leagueShare": float(per(league[("possessions", key)], league[("possessions", "all")], 100)),
         "leaguePpp": float(per(league[("pointMade", key)], league[("possessions", key)]))}
        for key, label in SITUATIONS.items() if table.at[team, ("possessions", key)]
    ]


def build(slug: str, day: str, lba_team: str | None = None) -> dict:
    """Return the story data of the opponent ``slug`` before the game of ``day``, from the Synergy pulls.

    Args:
        slug: Name of the opponent in the pull folders (data/synergy/<slug>_<day>).
        day: ISO date of the game (folder under weekly/games).
        lba_team: Club name in data/team_rosters.csv, to match the photos of a Serie A club.

    Returns:
        The JSON-serialisable data block.
    """
    scouting, numbers_dir = SYNERGY / f"{slug}_{day}", SYNERGY / f"key_numbers_{slug}_{day}"
    config = json.loads((scouting / "config.json").read_text(encoding="utf-8"))
    meta = json.loads((numbers_dir / "meta.json").read_text(encoding="utf-8"))
    key, league_name, folder = COMPETITIONS[config["league"]]
    opp, ref = meta["config"]["OPP"], meta["config"]["REF"]
    read = lambda name: pd.read_csv(numbers_dir / f"{name}.csv")
    teams, players, games = read("teams").fillna(0), read("players").fillna(0), read("games")
    shots = read_shots(numbers_dir / "opp_shots.csv")
    lines_box = read("box")
    lines_box = lines_box[lines_box.PLAYER.str.startswith("#")]
    full_names = list(players.name)
    surnames = pd.Series({name: name.split()[-1] for name in full_names})
    names = {name: last if (surnames == last).sum() == 1 else f"{name[0]}. {last}" for name, last in surnames.items()}
    photos = {full: found["id"] for full, found in match_roster(full_names, roster_of(day, lba_team)).items()} if lba_team else {}
    photos |= {full: eurocup_photo_key(full) for full in full_names
               if full not in photos and (EUROCUP_PHOTOS / f"{eurocup_photo_key(full)}.jpg").exists()}
    roles = lines_box.assign(full=lines_box.PLAYER.str.replace(r"^#\d+ ", "", regex=True)).set_index("full")["OFFENSIVE ROLE"]
    lanes = {names[full]: lane_of(role) for full, role in roles.items() if full in names}
    lines = player_lines(lines_box, read("box_games"), players.set_index("name").number, photos, names)
    stats = team_stats(teams)
    zones_csv = read("zones")
    zones, allowed = zone_table(teams, zones_csv, "off").loc[opp], zone_table(teams, zones_csv, "def").loc[opp]
    units, onoff = lineup_tables(pd.read_csv(scouting / "opp_lineups_off_def.csv").fillna(0), lanes)
    own_games = games[(games.who == "opp") & (games.side == "off")].sort_values("date")
    offense = teams[teams.side == "off"]
    situations = pd.read_csv(SYNERGY / f"defense_{slug}_{day}" / folder / "situations.csv")
    driven = players[players.drive_l + players.drive_r >= MIN_DRIVES].assign(total=lambda p: p.drive_l + p.drive_r)
    return {
        "team": config["opponent"]["name"], "us": REFERENCE_TEAM, "day": day, "source": "Synergy",
        "lastGame": meta["last_game"][:10],
        "league": {"key": key, "name": league_name, "teams": len(stats), "games": int(stats.at[opp, "Games"]),
                   "usGames": int(stats.at[ref, "Games"]),
                   "turnovers": round(float(offense.turnover.sum() / offense.gp.sum()), 1)},
        "drives": [[names[p.name], int(p.drive_l), int(p.drive_r)] for p in driven.sort_values("total", ascending=False).itertuples()],
        "screens": {"total": 0, "by": {}},
        "games": {key: len(own_games)},
        "results": results(games, pd.read_csv(scouting / "shots.csv", usecols=["date", "game"]), key),
        "players": lines,
        "allgames": lines,
        "shots": {
            names[shooter]: group[["court_x", "court_y", "made", "pts"]].round().astype(int).values.tolist()
            for shooter, group in shots.dropna(subset=["x", "y"]).groupby("shooter") if shooter in names
        },
        "zones": [
            {"zone": zone, "share": float(r.share), "fg": float(r.fg), "made": int(r.made), "attempts": int(r.attempts),
             "rank": int(r["rank"]), "allowedFg": float(allowed.fg[zone]), "allowedRank": int(allowed["rank"][zone])}
            for zone, r in zones.reindex(["Rim", "Paint", "Mid-range", "Corner three", "Above-break three"]).iterrows()
        ],
        "offense": play_types(teams, "off", opp),
        "defense": play_types(teams, "def", opp),
        "comparison": [
            {"stat": stat, "opp": float(stats.at[opp, stat]), "team": float(stats.at[ref, stat]),
             "oppRank": int(stats.at[opp, f"{stat} rank"]), "teamRank": int(stats.at[ref, f"{stat} rank"])}
            for stat in stats.columns if not stat.endswith(" rank") and stat != "Games"
        ],
        "units": units,
        "five": units[0]["players"],
        "onoff": [{**row, "id": photos.get(next((full for full, short in names.items() if short == row["name"]), None))}
                  for row in onoff],
        "schemes": defensive_situations(situations, opp),
        "turnovers": [int(v) for v in own_games.turnover],
        "playtypes": player_play_types(players, names),
        "pnr": pick_and_roll(shots, names),
        "hands": {},
        "sides": {},
    }


def main(slug: str, day: str, lba_team: str | None = None) -> None:
    """Write the data block of weekly/games/<day>/story.html in place.

    Raises:
        ValueError: If the page has no story-data block.
    """
    page = ROOT / "weekly" / "games" / day / "story.html"
    html = page.read_text(encoding="utf-8")
    if not DATA_BLOCK.search(html):
        raise ValueError(f"{page} has no story-data block")
    block = json.dumps(build(slug, day, lba_team), ensure_ascii=False, separators=(",", ":"))
    page.write_text(DATA_BLOCK.sub(lambda m: m.group(1) + block + m.group(2), html, count=1), encoding="utf-8")
    print(f"{page.relative_to(ROOT)}: data block {len(block) / 1024:.0f} KB")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("slug", help="name of the opponent in the pull folders (data/synergy/<slug>_<day>)")
    parser.add_argument("day", help="ISO date of the game")
    parser.add_argument("--roster", help="club name in data/team_rosters.csv (photos of a Serie A club)")
    arguments = parser.parse_args()
    main(arguments.slug, arguments.day, arguments.roster)
