"""Fill the data block of the story page of a game (weekly/games/<date>/story.html).

The story page draws its own charts from one JSON block. This script rebuilds that block from the
LBA box scores and play-by-play, the matchup report (auto.json, rotation by minute), the Synergy
scouting pull and the energy indices, and writes it back into the page. The text of the page is
never touched.

Usage:
    python notebooks/story_data.py 2026-11-22
    python notebooks/story_data.py 2026-11-22 "Claude outputs/story.html"   (one file to send, photos embedded)
"""

import base64
import json
import re
import sys
from pathlib import Path

import pandas as pd

import lba_style

ROOT = Path(__file__).resolve().parents[1]
DATA_BLOCK = re.compile(r'(<script id="story-data" type="application/json">).*?(</script>)', re.S)
PHOTO_SRC = re.compile(r'src="photo_([^"]+)\.jpg"')
PHOTO_FOLDERS = (ROOT / "data" / "photos", ROOT / "data" / "eurocup" / "photos")
PREVIEW_FALLBACK = re.compile(r"<script>\s*// Preview from weekly/games.*?</script>\n", re.S)
WEB_FONTS = re.compile(r"<link [^>]*fonts\.(?:googleapis|gstatic)\.com[^>]*>\n")
SITE_LINKS = re.compile(r"  <h3>Want the full picture\?</h3>.*?</div>\n", re.S)
MIN_MINUTES = 5
GENERIC_WORDS = {"Basket", "Pallacanestro"}


def short_club(name: str) -> str:
    """Return the city of a club name ("Pallacanestro Trieste" -> "Trieste")."""
    words = [w for w in name.split() if w not in GENERIC_WORDS]
    return " ".join(words[-2:]) if words[-1] == "Roma" else words[-1]


def load_games(team: str, before: str) -> pd.DataFrame:
    """Return the player rows of every LBA game ``team`` played before a date, both teams.

    Args:
        team: Full club name as in the box scores.
        before: ISO date; games on or after it are left out.

    Returns:
        Box-score player rows of those games, with a ``date`` column.

    Raises:
        ValueError: If the team has no game before the date.
    """
    box = pd.read_csv(ROOT / "data" / "box_scores.csv")
    box = box[box.row_type == "player"].assign(date=box.match_datetime.str[:10])
    game_ids = box.loc[(box.team == team) & (box.date < before), "game_id"].unique()
    if not len(game_ids):
        raise ValueError(f"No game of {team} before {before} in data/box_scores.csv")
    return box[box.game_id.isin(game_ids)]


def results(games: pd.DataFrame, team: str) -> list[dict]:
    """Return one row per game of ``team``: round, opponent, venue and the two scores."""
    totals = games.groupby(["game_id", "team"], as_index=False).pts.sum()
    own = games[games.team == team].drop_duplicates("game_id").set_index("game_id")
    scored = totals[totals.team == team].set_index("game_id").pts
    allowed = totals[totals.team != team].set_index("game_id").pts
    rows = [
        {"round": int(own.at[g, "round"]), "opponent": short_club(own.at[g, "opponent"]),
         "home": bool(own.at[g, "home"]), "scored": int(scored[g]), "allowed": int(allowed[g])}
        for g in own.sort_values("date").index
    ]
    return rows


def players(games: pd.DataFrame, team: str, roster: list[dict]) -> list[dict]:
    """Return the per-game line of every rotation player of ``team``, most minutes first."""
    position = {int(r["player_id"]): r.get("pos") for r in roster if str(r["player_id"]).isdigit()}
    own = games[(games.team == team) & (games["min"] > 0)]
    lines = own.groupby("player_id").agg(
        name=("player_surname", "first"), games=("game_id", "nunique"), starts=("starter", "sum"),
        minutes=("min", "mean"), points=("pts", "mean"), assists=("ast", "mean"),
    )
    lines = lines[lines.minutes >= MIN_MINUTES].sort_values("minutes", ascending=False)
    return [
        {"id": int(pid), "name": row["name"].title(), "pos": position.get(int(pid)), "games": int(row.games),
         "starts": int(row.starts), "min": round(row.minutes, 1), "pts": round(row.points, 1),
         "ast": round(row.assists, 1)}
        for pid, row in lines.iterrows()
    ]


def shots(games: pd.DataFrame, team: str) -> dict[str, list[list[int]]]:
    """Return the field-goal attempts of ``team`` by player as [x cm, y cm, made, points], basket at the origin."""
    pbp = pd.read_csv(ROOT / "data" / "pbp.csv", low_memory=False)
    pbp = pbp[pbp.game_id.isin(games.game_id.unique()) & (pbp.team == team)]
    attempts = lba_style.shots_cm(pbp)
    attempts = attempts.assign(cx=attempts.cx.round().astype(int), cy=attempts.cy.round().astype(int),
                               made=attempts.made.astype(int))
    return {player: group[["cx", "cy", "made", "pts"]].values.tolist() for player, group in attempts.groupby("player")}


def play_types(path: Path) -> list[dict]:
    """Return play type, share of possessions and points per possession from a Synergy play-type file."""
    table = pd.read_csv(path)
    return [{"type": r.play_type, "share": float(r.pct_time), "ppp": round(float(r.ppp), 2)} for r in table.itertuples()]


def energy(team: str) -> list[dict]:
    """Return the rim-activity and high-pace league percentiles of the players of ``team``."""
    table = pd.read_csv(ROOT / "reports" / "exploratory" / "energy_index_lba.csv")
    table = table[(table.team == team) & (table.minutes >= MIN_MINUTES * table.games)]
    return [
        {"id": int(r.player_id), "name": r.player_surname.title(), "rim": float(r.rim_activity_pct),
         "pace": float(r.high_pace_pct)}
        for r in table.itertuples()
    ]


def rotation(report: Path) -> list:
    """Return the quarters of the rotation-by-minute figure of a matchup report (lanes and alternatives)."""
    html = (report / "13_rotation_by_minute.html").read_text(encoding="utf-8")
    payload = json.JSONDecoder().raw_decode(html, html.index("const D=") + len("const D="))[0]
    return [
        [{"lanes": [[n, round(s, 2)] for n, s in minute["lanes"]], "alts": [[n, round(s, 2)] for n, s in minute["alts"]]}
         for minute in quarter]
        for quarter in payload["quarters"]
    ]


def build(day: str) -> dict:
    """Return the data of the story page of the game played on ``day``.

    Args:
        day: ISO date of the game (the folder name under weekly/games).

    Returns:
        The JSON-serialisable data block.

    Raises:
        FileNotFoundError: If the matchup report or the Synergy scouting pull of that day is missing.
    """
    report = next(iter(sorted((ROOT / "reports").glob(f"matchup_*_before_{day}"))), None)
    pull = next((p.parent for p in (ROOT / "data" / "synergy").glob(f"*_{day}/opp_playtypes_offense.csv")), None)
    if report is None or pull is None:
        raise FileNotFoundError(f"Matchup report or Synergy scouting pull missing for {day}")
    auto = json.loads((report / "auto.json").read_text(encoding="utf-8"))
    team = auto["opponent_full"]
    games = load_games(team, day)
    return {
        "team": auto["opponent"], "us": auto["team"], "day": day,
        "results": results(games, team),
        "players": players(games, team, auto["roster"]),
        "shots": shots(games, team),
        "offense": play_types(pull / "opp_playtypes_offense.csv"),
        "defense": play_types(pull / "opp_playtypes_defense.csv"),
        "assists": auto["assist_top"],
        "comparison": auto["comparison"]["rows"],
        "energy": energy(team),
        "rotation": rotation(report),
    }


def main(day: str) -> None:
    """Write the data block of weekly/games/<day>/story.html in place."""
    page = ROOT / "weekly" / "games" / day / "story.html"
    html = page.read_text(encoding="utf-8")
    if not DATA_BLOCK.search(html):
        raise ValueError(f"{page} has no story-data block")
    block = json.dumps(build(day), ensure_ascii=False, separators=(",", ":"))
    page.write_text(DATA_BLOCK.sub(lambda m: m.group(1) + block + m.group(2), html, count=1), encoding="utf-8")
    print(f"{page.relative_to(ROOT)}: data block {len(block) / 1024:.0f} KB")


def standalone(day: str, out: Path) -> None:
    """Write a one-file copy of the story page of ``day`` to send for review: photos embedded, site links removed.

    Args:
        day: ISO date of the game.
        out: File to write.

    Raises:
        FileNotFoundError: If no player of the page has a photo in ``PHOTO_FOLDERS``.
    """
    html = (ROOT / "weekly" / "games" / day / "story.html").read_text(encoding="utf-8")
    data = json.loads(DATA_BLOCK.search(html).group(0).split(">", 1)[1].rsplit("<", 1)[0])
    keys = {str(player["id"]) for player in data["players"] if player.get("id") is not None}
    files = {key: next((f for folder in PHOTO_FOLDERS if (f := folder / f"{key}.jpg").exists()), None) for key in keys}
    photos = {
        key: "data:image/jpeg;base64," + base64.b64encode(file.read_bytes()).decode("ascii")
        for key, file in sorted(files.items()) if file
    }
    if not photos:
        raise FileNotFoundError(f"No photo of the players of {day} in data/photos or data/eurocup/photos")
    html = PHOTO_SRC.sub(r'data-photo="\1"', html)
    html = PREVIEW_FALLBACK.sub("", html, count=1)
    html = SITE_LINKS.sub("", html, count=1)
    html = WEB_FONTS.sub("", html)      # no request leaves the file: the page falls back to Georgia and the system font
    loader = (
        f"<script>const PHOTOS = {json.dumps(photos)};\n"
        'document.querySelectorAll("img[data-photo]").forEach((img) => { if (PHOTOS[img.dataset.photo]) img.src = PHOTOS[img.dataset.photo]; else img.remove(); });\n'
        "</script>\n</body>"
    )
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html.replace("</body>", loader), encoding="utf-8")
    print(f"{out}: {out.stat().st_size / 1024:.0f} KB, {len(photos)} photos embedded")


if __name__ == "__main__":
    if len(sys.argv) > 2:
        standalone(sys.argv[1], Path(sys.argv[2]))
    else:
        main(sys.argv[1])
