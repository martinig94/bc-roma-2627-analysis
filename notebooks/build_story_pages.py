"""Write the story pages of Lietkabelis (9 Dec), Napoli (12 Dec), Balkan (15 Dec), Udine (19 Dec) and Manresa (22 Dec) from the layout of the Trento page.

The head (styles) and the drawing script come from weekly/games/2026-12-06/story.html; the script is made
data-driven (league, drives, screens, numbers of games) and the texts below are written by hand from the
numbers of the data block. The data block is left empty: ``python -m hudl.story_data`` fills it, or
``python -m synergy.story_data`` for a page with ``"source": "synergy"`` (Synergy has no substitutions, assist
pairs or shot-clock times: that page shows the most used fives and the defensive situations instead of the
rotation by minute, the passer and scorer pairs, the shot clock and the pick-and-roll coverages).

    python notebooks/build_story_pages.py                (every page)
    python notebooks/build_story_pages.py 2026-12-15     (only that one)
    python -m hudl.story_data "BC Lietkabelis Panevezys" 2026-12-09 --league EuroCup --role "Milos Ilic=Center"
    python -m hudl.story_data "GeVi Napoli" 2026-12-12 --roster "Napoli Basketball"
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
SOURCE = (ROOT / "weekly/games/2026-12-06/story.html").read_text(encoding="utf-8")
ORDINALS = ["one", "two", "three", "four", "five", "six", "seven"]
PNR_SUB = ("How his pick-and-rolls end, {games} games: share of the endings, shots made of taken, points per play. "
           "Only those that end with his shot or the screener's are in the feed: no kick-outs, no turnovers. "
           "A shooting foul is a play, not a shot.")
PNR_SUB_SYNERGY = ("How his pick-and-rolls end, {games} games: share of the endings, shots made of taken, points per shot. "
                   "Only possessions that end with a shot are counted: no fouls drawn, no turnovers.")
SYNERGY_CHARTS = """
/** The fives with most possessions together: possessions and points per 100 possessions, scored minus allowed. */
function drawUnits() {
  if (!$("units")) return;
  const top = Math.max(...DATA.units.map((u) => u.poss));
  $("units").innerHTML = DATA.units.map((u, i) => `<div class="grp">${u.players.join(" · ")}</div>` +
    barRow(u.players.join(","), `${u.poss} poss.`, (u.poss / top) * 100, u.net >= 0 ? "teal" : "violet",
      `<b>${u.net > 0 ? "+" : ""}${Math.round(u.net)}</b> per 100`, i * 70)).join("");
}

/** Defensive situations: share of the possessions defended and points allowed, next to the competition average. */
function drawSchemes() {
  if (!$("schemes")) return;
  const top = Math.max(...DATA.schemes.flatMap((s) => [s.share, s.leagueShare]));
  $("schemes").innerHTML = DATA.schemes.map((s, i) =>
    `<div class="row" data-key="${s.label}"><span class="lab">${s.label}</span>${duel([s.share, s.leagueShare], ["white", "violet"], top, i * 90)}` +
    `<span class="num"><b>${s.share < 10 ? s.share.toFixed(1) : Math.round(s.share)}%</b> · ${s.ppp.toFixed(2)} pts <small>(${s.leaguePpp.toFixed(2)})</small></span></div>`).join("");
}

"""
PREVIEW = """<script>
// Preview from weekly/games/<date>/: photos are read from the data folders (the one-file copy embeds them).
const PHOTO_FOLDERS = ["../../../data/photos/", "../../../data/eurocup/photos/"];
addEventListener("error", (event) => {
  const img = event.target;
  if (img.tagName !== "IMG") return;
  const tried = Number(img.dataset.fallback || 0);
  if (tried === PHOTO_FOLDERS.length) { img.remove(); return; }
  img.dataset.fallback = tried + 1;
  img.dataset.file ||= img.getAttribute("src").replace("photo_", "");
  img.src = PHOTO_FOLDERS[tried] + img.dataset.file;
}, true);
</script>
"""
NOTICE_CSS = """.notice { max-width: 780px; margin: 0 auto 6vh; padding: 16px 20px; background: var(--panel); border: 1px solid var(--line); border-left: 6px solid var(--amber); border-radius: 8px; }
.notice h3 { font: 700 15px var(--sans); margin: 0 0 6px; text-transform: uppercase; letter-spacing: .06em; }
.notice p { font: 400 15px/1.6 var(--serif); margin: 0 0 6px; }
@media (max-width: 828px) { .notice { margin-left: 24px; margin-right: 24px; } }
"""


def cut(text: str, start: str, end: str, new: str = "") -> str:
    """Replace ``text`` from ``start`` up to (not including) ``end`` with ``new``."""
    assert text.count(start) == 1 and end in text, (start[:50], end[:50])
    a = text.index(start)
    return text[:a] + new + text[text.index(end, a):]


def swap(text: str, old: str, new: str, count: int = 1) -> str:
    """Replace ``old``, which must occur exactly ``count`` times."""
    assert text.count(old) == count, (text.count(old), old[:70])
    return text.replace(old, new)


def generic_script() -> str:
    """Return the drawing script of the Trento page with its hand constants replaced by the data block."""
    js = SOURCE[SOURCE.index('<script>\nconst DATA = JSON.parse'):SOURCE.index("</body>")]
    js = swap(js, "// ---- hand-entered (source: reports/hudl_api/trento_hudl_only, Hudl numbers) ----", "// ---- labels ----")
    js = cut(js, "const LEAGUE_TURNOVERS", "const TIP_SPOTS")
    js = cut(js, "// The next six: role in the rotation", "// ---- helpers ----",
             "const FEW_MINUTES = 100;        // total minutes under which a card is flagged as a small sample\n"
             "const MIN_SCREENS_SHOWN = 10;   // ball screens set under which the card does not mention them\n"
             "// ---- hand-written, from the numbers of the data block ----\n%%TEAM%%\n\n")
    js = swap(js, "const byName = ", 'const COMPETITIONS = Object.keys(DATA.games).map((key) => (key === "LBA" ? "Serie A" : key)).join(" and ");\n'
              "const jersey = (number) => (number != null && number >= 0 ? number : \"\");\nconst byName = ")
    js = swap(js, ' onerror="this.remove()"', "")
    js = swap(js, "(rank, of = 16)", "(rank, of = DATA.league.teams)")
    js = swap(js, 'g.competition === "LBA"', "g.competition === DATA.league.key")
    js = swap(js, '  $("strip").innerHTML = ', '  if ($("strip")) $("strip").innerHTML = ')
    js = swap(js, 'function drawFaces() {\n', 'function drawFaces() {\n  if (!$("faces")) return;\n')
    js = swap(js, "p.games > 3 && p.min >= 9", "p.games >= 3 && p.min >= 9")
    js = swap(js, "(LEAGUE_TURNOVERS / n)", "(DATA.league.turnovers / n)")
    js = swap(js, "DRIVES.map(", "DATA.drives.map(")
    js = swap(js, "${s.number}", "${jersey(p.number)}")
    js = swap(js, "Per game, Serie A.", "Per game, ${DATA.league.name}.")
    js = swap(js, "if (SCREENS[p.name]) facts.push(`Sets ${SCREENS[p.name]} of the 309 pick-and-rolls in the feed`);",
              "if (DATA.screens.by[p.name] >= MIN_SCREENS_SHOWN) facts.push(`Sets ${DATA.screens.by[p.name]} of the ${DATA.screens.total} ball screens in the feed`);")
    js = swap(js, "Per game he played, Serie A and EuroCup (${games} team games).", "Per game he played, ${COMPETITIONS} (${games} team games).")
    js = swap(js, 'const ROTATION_HELP = "One column or row per role, from point guard to center. Pick a player, or tap a minute. 17 games.";',
              "const ROTATION_HELP = `One column or row per role, from point guard to center. Pick a player, or tap a minute. ${DATA.results.length} games.`;")
    js = swap(js, "const five = DATA.rotation[0][0].lanes.map(", "const five = (DATA.five ? DATA.five.map((name) => [name, null]) : DATA.rotation[0][0].lanes).map(")
    js = swap(js, '${roles[i]} · </span>${pct(share)}', '${roles[i]}${share === null ? "" : " · "}</span>${share === null ? "" : pct(share)}')
    for chart in ("clock", "assists", "coverage"):
        name = f"function draw{chart.capitalize()}() {{\n"
        js = swap(js, name, name + f'  if (!$("{chart}")) return;\n')
    js = swap(js, 'const section = document.getElementById("rotation");\n', 'const section = document.getElementById("rotation");\n  if (!section) return;\n')
    js = swap(js, '<div class="grp">He passes to the screener</div>',
              '<div class="grp">${handler.solutions.length > KEEPS + 2 ? "He passes" : "He passes to the screener"}</div>')
    js = swap(js, "    $(`pnr-${h}`).innerHTML = ", "    if (!$(`pnr-${h}`)) return;   // a handler without a hand-written title\n    $(`pnr-${h}`).innerHTML = ")
    js = swap(js, "drawResults(); drawFaces();", SYNERGY_CHARTS.lstrip("\n") + "drawUnits(); drawSchemes(); drawResults(); drawFaces();")
    for leftover in ("SCREENS[", "LEAGUE_TURNOVERS", "17 games", "309", "Trento", "s.number"):
        assert leftover not in js, leftover
    return js


def paragraphs(items: list[str]) -> str:
    """Return one <p> per item."""
    return "".join(f"\n      <p>{item}</p>" for item in items)


def step(fig: str, kicker: str, text: list[str], hl: str = "", zoom: str = "", note: str | None = None, short: str = "") -> str:
    """Return one text card of a scrolly section."""
    attrs = f' data-fig="{fig}"' + (f' data-hl="{hl}"' if hl else "") + (f' data-zoom="{zoom}" data-note="{note or ""}"' if zoom else "")
    tail = f'\n      <p class="short"><b>IN SHORT</b> {short}</p>' if short else ""
    return f'    <section class="step"{attrs}><div class="card">\n      <p class="kicker">{kicker}</p>{paragraphs(text)}{tail}\n    </div></section>\n'


def figure(name: str, title: str, sub: str, inner: str, wide: bool = False) -> str:
    """Return one chart of a stage."""
    return (f'    <figure data-id="{name}"><div class="chart{" wide" if wide else ""}">\n      <h3>{title}</h3>\n'
            f'      <p class="sub">{sub}</p>\n      {inner}\n    </div></figure>\n')


def rows(name: str, label: int, extra: str = "", cls: str = "rows") -> str:
    """Return the empty container of a bar chart."""
    return f'<div class="{cls}" data-chart="{name}" style="--label: {label}px{extra}"></div>'


def legend(*entries: tuple[str, str]) -> str:
    """Return a legend of (swatch class, label) entries."""
    return '<div class="legend">' + "".join(f'<span><i class="sw {cls}"></i>{label}</span>' for cls, label in entries) + "</div>\n      "


def part(number: int | None, title: str, lead: str, kicker: str = "") -> str:
    """Return a chapter heading."""
    kicker = kicker or f"Chapter {ORDINALS[number]}"
    return (f'\n<section class="part rise" data-reveal>\n  <p class="kicker">{kicker}</p>\n  <h2>{title}</h2>\n'
            f'  <p class="lead">{lead}</p>\n</section>\n')


def scrolly(steps: list[str], figures: list[str]) -> str:
    """Return a scrolly section: text cards on the left, charts on the sticky stage."""
    return f'\n<div class="scrolly">\n  <div class="steps">\n{"".join(steps)}  </div>\n  <div class="stage">\n{"".join(figures)}  </div>\n</div>\n'


LINKS = """  <h3>Want the full picture?</h3>
  <p>Every table, shot chart and clip behind this story:</p>
  <div class="links">
    <a href="./">Analysis</a>
    <a href="offense_tendencies.html">Offense</a>
    <a href="defense_tendencies.html">Defense</a>
    <a href="individual_tendencies.html">Players</a>
    <a href="key_numbers.html">Key numbers</a>
  </div>
"""


def page(t: dict) -> str:
    """Return the whole page of one opponent described by the texts of ``t``."""
    name, league, games, all_games = t["name"], t["league"], t["league_games"], t["games"]
    synergy = t.get("source") == "synergy"
    outline = '<span><i class="sw" style="background:none;border-radius:2px;box-shadow:inset 0 0 0 2px var(--teal)"></i>outlined = better of the two</span>'
    head = SOURCE[:SOURCE.index("<script>\n// Preview from weekly/games")]
    head = cut(head, "<title>", "</title>", f"<title>{t['title']}").replace("</style>", NOTICE_CSS + "</style>")
    title = " ".join(f'<span style="animation-delay:{i * 90}ms">{word}</span>' for i, word in enumerate(t["title"].split()))
    tiles = "".join(
        f'\n    <div class="tile"><b data-count="{value}"{f" data-decimals={chr(34)}{decimals}{chr(34)}" if decimals else ""}'
        f'{f" data-suffix={chr(34)}{suffix}{chr(34)}" if suffix else ""}>{value}{suffix}</b><span>{label}</span></div>'
        for value, decimals, suffix, label in t["tiles"])
    body = [f"""<div class="progress"><span id="progress"></span></div>

<header class="hero">
  <p class="kicker">{t["kicker"]}</p>
  <h1>{title}</h1>
  <p>{t["hero"]}</p>
  <div class="tiles" data-reveal>{tiles}
  </div>
  <p>Who are they, how do they score, and where can they be hurt? Five minutes, a few pictures.</p>
  <p class="scroll">Scroll ↓</p>
</header>

<section class="notice">
  <h3>{t["notice"][0]}</h3>{"".join(f"{chr(10)}  <p>{line}</p>" for line in t["notice"][1:])}
</section>
"""]
    strip = '<div class="strip" data-chart="strip"></div>\n      ' if t["faces"] else ""
    figures = [figure("results", t["results_title"], t["results_sub"],
                      legend(("teal", "win"), ("red", "loss")) + strip + '<div class="results" data-chart="results"></div>')]
    if t["faces"]:
        figures.append(figure("faces", t["faces"][0], t["faces"][1], legend(("teal", "Serie A"), ("violet", "EuroCup"))
                              + '<div class="faces" data-chart="faces"></div>\n      <div class="axis"><span>best</span><span>worst</span></div>'))
    figures.append(figure("compare", f"{name} and BC Roma, side by side",
                          f"{league}. On the right of each bar: the value, then the rank among the {t['teams']} teams.",
                          f'<div class="legend"><span><i class="sw white"></i>{name}</span><span><i class="sw amber"></i>BC Roma</span>{outline}</div>\n      '
                          + rows("compare", 170, "; gap: 12px")))
    body += [part(0, *t["one"]), scrolly(t["one_steps"], figures)]
    lineup = (figure("lineup", "The five that play most together", t["lineup_sub"], '<div class="courtbox" data-chart="lineup"></div>', wide=True)
              if synergy else
              figure("lineup", "The five on the floor at the tip",
                     f"Most frequent players in the first minute, with the share of that minute they are on the court. {all_games} games.",
                     '<div class="courtbox" data-chart="lineup"></div>', wide=True))
    units = [figure("units", "The five most used fives",
                    f"Bar = possessions played together in attack, {all_games} games. Number = points per 100 possessions, scored minus allowed.",
                    legend(("teal", "outscores the opponent"), ("violet", "is outscored")) + rows("units", 84))] if synergy else []
    body += [part(1, *t["two"]), scrolly(t["two_steps"], [
        lineup, *units,
        figure("minutes", "Who plays, and how much", f"Minutes and points per game, {league}, {games} games. Players with 3 games or more.",
               rows("minutes", 120)),
    ])]
    if not synergy:
        body.append(part(None, "Who is on the floor, minute by minute",
                         "Pick a player to see when he plays. Tap a minute to see who else could be there. The stronger the colour, "
                         "the more often he is on the court at that moment.", kicker="Try it"))
        body.append('<section class="rotation" id="rotation" data-reveal>\n  <div class="rot-top"><div class="chips" id="rotation-chips"></div>\n'
                    '  <div class="info" id="rotation-info"></div></div>\n  <div class="qscroll" id="rotation-grid"></div>\n</section>\n')
    clock_and_assists = [] if synergy else [
        figure("clock", "When the shot comes", "Share of the plays by seconds into the possession, and points per play (league average in brackets).",
               legend(("white", name), ("violet", f"{league} average")) + rows("clock", 70)),
        figure("assists", "Favourite connections",
               "Most frequent passer and scorer pairs, number of assists. Under each pair: how the pass and the basket are connected "
               f"(the three most frequent ways), and the kind of shot when one prevails. {all_games} games.", '<div class="pairs" data-chart="assists"></div>', wide=True),
    ]
    turnovers = figure("turnovers", "Turnovers, game by game", f"{league}, {games} games. Gold line = {t['league_turnovers']} a game, the league average.",
                       '<div class="results" data-chart="turnovers"></div>')
    body += [part(2, *t["three"]), scrolly(t["three_steps"], [
        figure("teamshots", f"Every {name} shot", f"{t['competitions']}, {all_games} games. Basket at the top.",
               legend(("teal", "made"), ("ring", "missed")) + '<div class="courtbox zoom" data-chart="teamshots"></div>\n      <p class="zoomnote" id="zoomnote"></p>',
               wide=True),
        figure("zones", "Five zones", f"Bar = share of the shots. Number = percentage made, with the rank in the {league} ({t['teams']} teams).",
               rows("zones", 150)),
        figure("offense", f"How {name} ends its possessions",
               f"Bar = share of the possessions. Number = points per possession, with the rank in the {league}.", rows("offense", 150)),
        *clock_and_assists[:1], turnovers, *clock_and_assists[1:],
    ])]
    body.append(part(3, "Six players to know", "They take most of the shots. For each one: where he shoots from, the play he uses most and "
                     "the one that pays most, what he does best, and where his numbers drop."))
    body.append('<div class="legend keyline"><span><i class="sw teal"></i>made</span><span><i class="sw ring"></i>missed</span></div>\n'
                '<div id="players"></div>\n<details class="nextsix">\n  <summary>The next six players<small>The rest of the rotation, by minutes played. '
                'Open to see their cards.</small></summary>\n  <div id="players-next"></div>\n</details>\n')
    pnr_sub = (PNR_SUB_SYNERGY if synergy else PNR_SUB).format(games=all_games)
    pnr = [figure(f"pnr-{i}", title, pnr_sub, rows(f"pnr-{i}", 160)) for i, title in enumerate(t["pnr_titles"])]
    drives_sub = (f"Direction of the drives that end with his shot, {all_games} games, players with 10 or more." if synergy
                  else f"Direction of the drives, {all_games} games, players with 15 drives or more.")
    on_off_sample = "150 possessions or more on the floor and 100 off it" if synergy else "100 minutes or more"
    body += [part(4, *t["five"]), scrolly(t["five_steps"], pnr + [
        figure("drives", "Left or right", f"{drives_sub} The darker side is the one he prefers.", rows("drives", 120)),
        figure("onoff", "The team with him, minus the team without him",
               f"Points per 100 possessions, scored minus allowed. Players with {on_off_sample}, {all_games} games.", rows("onoff", 120, cls="rows onoff")),
    ])]
    body += [part(5, *t["six"]), scrolly(t["six_steps"], [
        figure("schemes", "Where the defense is tested",
               f"Share of the possessions defended in each situation and points allowed per possession ({league} average in brackets). "
               "The press, the time-outs and the late clock are also counted in the rows above them.",
               legend(("white", name), ("violet", f"{league} average")) + rows("schemes", 112)) if synergy else
        figure("coverage", "How they defend the pick-and-roll", f"Share of the screens defended each way, {league}.",
               legend(("white", name), ("violet", f"{league} average"), ("amber", "BC Roma")) + rows("coverage", 80)),
        figure("defense", f"What a possession is worth against {name}",
               f"Points allowed per possession by play type, cheapest first, with the rank in the {league} (1 = allows least).", rows("defense", 150)),
    ])]
    body.append(part(None, "Six places where the game is played", f"Put {name}'s habits next to BC Roma's.", kicker="Last chapter"))
    cards = "".join(
        f'\n  <article class="pop"{f" style={chr(34)}transition-delay:{i * 0.08:.2f}s{chr(34)}" if i else ""}><div class="n">{i + 1}</div>'
        f"<h3>{heading}</h3><p>{text}</p></article>" for i, (heading, text) in enumerate(t["expect"]))
    watch = "".join(f"\n    <li>{item}</li>" for item in t["watch"])
    body.append(f'\n<div class="expect" data-reveal>{cards}\n</div>\n\n<section class="prose">\n  <h3>Six things to watch on {t["weekday"]}</h3>\n'
                f'  <ul>{watch}\n  </ul>\n{LINKS}</section>\n\n<footer>\n  {t["footer"]}\n</footer>\n\n')
    team_constants = (f"const NEXT_ROLES = {json.dumps(t['next_roles'], ensure_ascii=False)};\n"
                      f"const SIX = {json.dumps(t['players'], ensure_ascii=False, indent=2)};")
    script = generic_script().replace("%%TEAM%%", team_constants)
    return (head + PREVIEW + "</head>\n<body>\n" + "".join(body)
            + '<script id="story-data" type="application/json">{}</script>\n' + script + "</body>\n</html>\n")


def player(name: str, role: str, hook: str, strengths: list[str], weaknesses: list[str], know: str) -> dict:
    """Return the hand-written card of one of the six players."""
    return {"name": name, "role": role, "hook": hook, "strengths": strengths, "weaknesses": weaknesses, "know": know}


LIETKABELIS = {
    "name": "Lietkabelis", "league": "EuroCup", "teams": 32, "league_games": 8, "games": 8, "competitions": "EuroCup",
    "league_turnovers": 14.3, "weekday": "Wednesday",
    "title": "Lietkabelis: late shots, lost balls",
    "kicker": "Meet the opponent · Lietkabelis · EuroCup, 9 Dec 2026, away · Hudl data only",
    "hero": "Four losses in a row. A slow attack that waits for the end of the clock, and gives the ball away almost as often as BC Roma.",
    "tiles": [("89.4", 1, "", "points per 100 possessions, 28th of 32"), ("38", 0, "%", "of the plays come in the last 8 seconds of the clock"),
              ("18.9", 1, "", "turnovers forced per 100 possessions, 5th of 32")],
    "notice": ["How fresh are these numbers",
               "Every number stops at <strong>18 Nov 2026</strong>, the last EuroCup round played: 8 EuroCup games of Lietkabelis, 8 of BC Roma.",
               "Lietkabelis also plays its domestic league, which is not in the Hudl feed we use: its games after 18 Nov, and any change of form or roster since then, are not in this page."],
    "one": ("Eight games, two halves", "Three wins in the first four. Then four losses in a row."),
    "results_title": "Eight EuroCup games, five losses",
    "results_sub": "Bars: points scored, in order of date. Gold line = points allowed.",
    "faces": None,
    "one_steps": [
        step("results", "The EuroCup so far", [
            "Lietkabelis is 25th of 32, at 3-5. It won <strong>three of its first four</strong> games: Sarajevo, PAOK, Botevgrad.",
            "Then <strong>four losses in a row</strong>: Ulm by 18, Manresa by 14, Bahcesehir by 38, Sarajevo by 7."]),
        step("results", "The first game", [
            "The second bar is the first leg, on 7 Oct in Rome: <strong>BC Roma won 92-87</strong>.",
            "It is still the game in which Lietkabelis lost the fewest balls: 9. BC Roma is 23rd, also at 3-5."]),
        step("compare", "Next to BC Roma", [
            "The two teams that <strong>lose the ball most</strong> in the EuroCup: 18.8 turnovers per 100 possessions for Lietkabelis (31st), 20.3 for BC Roma (32nd).",
            "Lietkabelis scores less (28th attack against 21st) and allows less (18th defense against 28th).",
            "It also plays slower: 84 possessions a game against 90."],
            short="Two teams that give the ball away; Lietkabelis the slower one."),
    ],
    "two": ("Who walks out for the tip", "Two names never change. Two forwards have missed games."),
    "two_steps": [
        step("lineup", "The usual five", [
            "<strong>Jaramaz and Ilic</strong> were on the floor at the tip of all 8 games. Schumacher and Baslyk in 6.",
            "Fevrier played 5 of the 8 games and started them all. Sy played 3."]),
        step("minutes", "The minutes", [
            "Nobody plays 30 minutes. Schumacher is first at 27, then Sy (26, in 3 games), Kennedy and Jaramaz at 25.",
            "The most used five (Jaramaz, Schumacher, Baslyk, Fevrier, Ilic) played 30 minutes together and was outscored by 25 points per 100 possessions."]),
        step("minutes", "The sixth man", [
            "<strong>Kennedy</strong> usually comes off the bench: 25 minutes and 12.9 points a game, more than any player who was there for all 8 games.",
            "Valinskas adds 8 points in 16 minutes."], hl="Kennedy,Valinskas", short="Two fixed starters, scoring from the bench."),
    ],
    "three": ("Where the points come from", "Slowly, from the pick-and-roll, and not often enough."),
    "three_steps": [
        step("teamshots", "Every shot of the season", ["Each dot is a Lietkabelis shot, filled if it went in. Eight games on one floor.", "Now watch the arc."], zoom="all"),
        step("teamshots", "Four in ten from three", [
            "<strong>39% of the shots are threes</strong>, made at 33.5%: 20th of 32.",
            "Most come from above the break: 154 of 188."], zoom="three", note="Threes: 39% of the shots, 33.5% made"),
        step("teamshots", "Zoom in: the paint", [
            "Close to the basket it does not get better: <strong>62% at the rim</strong> (26th), 43% in the rest of the paint (28th).",
            "Lietkabelis is 31st in points in the paint: 29 a game."], zoom="rim", note="At the rim: 62%, 26th of 32"),
        step("zones", "The whole menu", ["Five zones, one line each: how often Lietkabelis shoots from there, and how well.",
                                         "No zone is in the top half of the EuroCup."]),
        step("offense", "One play in four", [
            "The <strong>pick-and-roll ball handler</strong> ends 24% of the possessions, for 0.84 points each time: 27th.",
            "The roll man gets 0.69 (27th). Cuts and handoffs are 30th."], hl="P&R ball handler,P&R roll man,Cut,Handoff"),
        step("offense", "What works", [
            "<strong>The post-up is the best in the EuroCup</strong>, 1.12 points, but it is 4% of the possessions.",
            "Plays off screens are 7th (1.03), on 5% of the possessions."], hl="Post-up,Off screen"),
        step("clock", "Late in the clock", [
            "<strong>38% of the plays come in the last 8 seconds</strong>; the league average is 28%.",
            "There Lietkabelis scores 1.00 point per play, more than the league (0.95). Early in the clock it scores less: 0.97 against 1.08."]),
        step("turnovers", "The lost balls", [
            "<strong>Fifteen turnovers or more in 6 games of 8</strong>, and 22 and 20 in the last two.",
            "Half of them are steals (64 of 126). Schumacher (2.9 a game) and Jaramaz (2.8) lose the most; Ilic loses 2.4 in 19 minutes."]),
        step("assists", "The hands behind it", [
            "Half of the baskets come from an assist (99 of 204). One pair stands out: <strong>Schumacher to Kennedy</strong>, 10 assists, on fast breaks and plays off screens.",
            "No other pair has more than 4. Schumacher (25 assists) and Jaramaz (19) pass the most."],
            short="Pick-and-roll late in the clock; little inside, many turnovers."),
    ],
    "players": [
        player("Schumacher", "The ball handler", "Most of the attack starts in his hands: 108 plays, the most of the team.",
               ["3.5 assists a game, the most of the team", "39% from three (13 of 33)", "Three off the dribble after the screen: 21 points in 17 plays"],
               ["38% on two-point shots (20 of 53)", "2.9 turnovers a game",
                "The team is 28 points per 100 possessions worse with him on the floor, the lowest value of the rotation"],
               "Drives both ways: 11 left, 12 right. As a defender he faces the most shots of the team (80), made at 55%."),
        player("Jaramaz", "The second guard", "On the floor at every tip. The shot has not followed so far.",
               ["Starter in all 8 games, 25 minutes", "Reaches the rim after the screen: 10 times in 42, for 13 points", "3.2 rebounds a game as a guard"],
               ["0.63 points per play, the lowest among players with 40 plays or more", "7 of 30 from three", "2.8 turnovers a game"],
               "18 step-backs, the most of the team. Drives left 16 times, right 11."),
        player("Kennedy", "The scorer off the bench", "Twelve points a night without starting, and opponents shoot 39% against him.",
               ["12.9 points in 25 minutes", "38% from three (12 of 32) and 55% on twos (18 of 33)", "As a defender he allows 39% shooting, 0.90 points per shot"],
               ["2.0 turnovers a game", "Rarely drives: 5 drives in 65 shots"],
               "Most efficient coming off a screen: 18 points in 10 plays. The team is 14 points per 100 possessions better with him on the floor."),
        player("Valinskas", "The spark", "Sixteen minutes, eight points, and the most efficient pick-and-roll of the team.",
               ["1.09 points per play as pick-and-roll handler (23 plays)", "7 of 16 from three", "The team is 15 points per 100 possessions better with him on the floor"],
               ["16 minutes a game: a small sample", "As a defender he allows 1.25 points per shot"],
               "Maldunas is his screener: 6 of his pick-and-roll baskets came behind a Maldunas screen."),
        player("Fevrier", "The forward who runs", "Five games played, thirteen points a game.",
               ["13.2 points and 4.6 rebounds a game", "68% on two-point shots (17 of 25)", "1.50 points per fast-break play (10 plays)"],
               ["Played 5 of the 8 games", "0.75 points per catch-and-shoot play (12 plays)", "0.4 assists a game"],
               "Third screener of the team: 17 of the 161 ball screens in the feed. 62% of his baskets come from an assist."),
        player("Baslyk", "The spot-up shooter", "He starts, stays in the corner or on the wing, and shoots on the catch.",
               ["Three shots in four are threes (26 of 36)", "0.4 turnovers a game in 21 minutes", "At the tip in 6 games of 8"],
               ["7 of 26 from three", "As a defender he allows 64% shooting and 1.59 points per shot, the highest values of the team"],
               "Two drives in 8 games, both to the left."),
    ],
    "next_roles": {"Maldunas": "Center off the bench", "Ilic": "Starting center", "Nemeiksa": "Forward off the bench",
                   "Radzius": "Guard off the bench", "Sy": "Forward, 3 games played", "Simonis": "End of the bench"},
    "five": ("Habits and hidden value", "Three things a box score does not show."),
    "pnr_titles": ["Schumacher: the pull-up first", "Jaramaz: his own shot five times in six"],
    "five_steps": [
        step("pnr-0", "After the screen: Schumacher", [
            "<strong>He keeps the ball seven times in ten.</strong> The most frequent ending is the floater or mid-range shot, and it pays least: 14 points in 20 plays.",
            "The three off the dribble pays most: 21 points in 17. His most frequent screener is Maldunas (23 of 64)."]),
        step("pnr-1", "After the screen: Jaramaz", [
            "<strong>The screener gets the ball 7 times in 42.</strong>",
            "He reaches the rim more than Schumacher: 10 times, 13 points. From mid-range: 7 points in 13 plays. His screener is Ilic."]),
        step("drives", "Which way they go", [
            "Only two players have 15 drives or more in 8 games. <strong>Jaramaz goes left</strong> a little more (16 of 27).",
            "Schumacher has no favourite side: 11 left, 12 right."]),
        step("onoff", "Who changes the team", [
            "The three players at the top <strong>all come off the bench</strong>: Maldunas, Valinskas, Kennedy.",
            "The starters are at the bottom, Schumacher last. Eight games are a small sample: a question for the film, not a ranking."]),
    ],
    "six": ("A defense that takes the ball, and gives up the shot", "Fifth in turnovers forced. Thirtieth in opponents' shooting."),
    "six_steps": [
        step("coverage", "On the screen", [
            "On the pick-and-roll Lietkabelis is <strong>close to the EuroCup average</strong> on every option: over the screen half of the time, a switch 27%.",
            "BC Roma switches a little less (25%) and hedges more (15% against 11%)."]),
        step("defense", "What is closed", [
            "<strong>Drives after the catch</strong> (0.72 points, 5th) and handoffs (5th). Put-backs are worth 1.06, 3rd best.",
            "And the ball: 18.9 turnovers forced per 100 possessions, 5th of 32."], hl="Catch and drive,Handoff,Put-back"),
        step("defense", "What is open", [
            "<strong>The roll man</strong>: 1.26 points each time, 30th. Fast breaks 1.27 (25th), cuts 1.24 (23rd).",
            "And the three from above the break: opponents make 37.3%, the highest value of the 32 teams."],
            hl="P&R roll man,Transition,Cut", short="It takes the ball away; when it does not, opponents shoot well."),
    ],
    "expect": [
        ("The ball", "Lietkabelis loses it on 18.8 of 100 possessions (31st), BC Roma on 20.3 (32nd). Lietkabelis forces 18.9 turnovers (5th); BC Roma forces 14.7 (23rd)."),
        ("The three from the top", "Opponents make 37.3% above the break against Lietkabelis, the most in the EuroCup. BC Roma takes a third of its shots there and makes 29.5% (28th)."),
        ("The roll man", "Lietkabelis allows 1.26 points per roll-man play (30th); BC Roma's roll man scores 1.11 (9th). At the other end BC Roma allows 1.30, the most of all, to a roll man that scores 0.69 (27th)."),
        ("The pace", "84 possessions a game for Lietkabelis, 90 for BC Roma. Lietkabelis takes 38% of its plays in the last 8 seconds of the clock."),
        ("The fast break", "Lietkabelis allows 1.27 points per fast break (25th). BC Roma runs on 14% of its possessions, for 1.18 points (13th)."),
        ("The second shot", "Lietkabelis takes back 32% of its misses (10th) and is 7th in second-chance points. BC Roma allows 1.59 points per put-back (30th)."),
    ],
    "watch": ["Turnovers of both teams, and the points after them.", "BC Roma's threes from above the break: how many, how many made.",
              "Points of the roll man, at both ends.", "How many Lietkabelis plays end in the last 8 seconds of the clock.",
              "BC Roma's fast-break points.", "Lietkabelis's offensive rebounds and put-backs."],
    "footer": "Tendencies, not predictions. Every number comes from the Hudl Instat feed up to 18 Nov 2026: 8 EuroCup games of Lietkabelis and 8 of BC Roma. "
              "The domestic league of Lietkabelis is not in the feed. Ranks are among the 32 EuroCup teams. On/off values, drive directions and pick-and-roll "
              "endings come from 8 games: small samples. Pick-and-roll endings are recorded only when the possession ends with a shot or a shooting foul "
              "of the handler or the screener.",
}

NAPOLI = {
    "name": "Napoli", "league": "Serie A", "teams": 16, "league_games": 9, "games": 17, "competitions": "Serie A and EuroCup",
    "league_turnovers": 13.2, "weekday": "Saturday",
    "title": "Napoli: best shooters, most fouls",
    "kicker": "Meet the opponent · Napoli · Serie A, 12 Dec 2026, home · Hudl data to 21 Nov",
    "hero": "Fourteen wins in seventeen games. The best three-point shooting in Italy, the deepest bench, and a defense that sends opponents to the line more than any other.",
    "tiles": [("39.6", 1, "%", "from three, best in Serie A"), ("45.3", 1, "", "points a game from the bench, most in the league"),
              ("53.7", 1, "", "opponents' free throws per 100 shots, most in the league")],
    "notice": ["Read this first: the numbers stop at 21 Nov",
               "This page was written on 3 Dec 2026. The last Napoli game in the data is Trento-Napoli of <strong>21 Nov</strong>.",
               "<strong>Before 12 Dec Napoli plays again</strong>: Verona at home in Serie A (6 Dec), and its EuroCup game of round 9 in the same week as ours. "
               "BC Roma plays two games too: Trento (6 Dec) and Lietkabelis (9 Dec).",
               "Records, ranks, minutes and the recent form will change: the page has to be refreshed after those games."],
    "one": ("Seventeen games, fourteen wins", "Two competitions, one way of playing. And two losses to close November."),
    "results_title": "Nine league games, seven wins",
    "results_sub": "Top strip: all 17 games in order (L = Serie A, E = EuroCup). Bars: points scored in Serie A, gold line = points allowed.",
    "faces": ("The same attack in both; many more fouls in Italy",
              "Each line goes from the best team (left) to the worst (right); the dot is Napoli. Next to it: Napoli's value, then its rank. "
              "Serie A: 16 teams, 9 games. EuroCup: 32 teams, 8 games."),
    "one_steps": [
        step("results", "Serie A so far", [
            "Napoli is <strong>2nd at 7-2</strong>, behind Bologna. The two losses: Milano at home (82-98) and Trento away (86-100), the last game in the data.",
            "BC Roma is 14th, at 2-7."]),
        step("results", "The calendar", [
            "Look at the strip on top: 17 games, <strong>14 wins</strong>. In the EuroCup Napoli is 7-1.",
            "Between the loss to Milano and 18 Nov it won eight in a row. The last two were losses: Bourg-en-Bresse and Trento."]),
        step("faces", "One attack", [
            "Follow the dots: the further left, the better. Napoli scores <strong>105 points per 100 possessions in Italy</strong> (3rd of 16) and 104 in Europe (5th of 32).",
            "The defense is 12th in both: 102 points allowed in Italy, 96 in Europe."],
            hl="Points per 100 possessions,Points allowed per 100 possessions"),
        step("faces", "What changes", [
            "<strong>The fouls.</strong> In Italy opponents shoot 54 free throws per 100 shots, the most in the league. In Europe 34, 17th of 32.",
            "The other way round for the ball: 15 turnovers per 100 possessions in Italy (9th), 18 in Europe (24th)."],
            hl="Opponents' free throws per 100 FGA,Turnovers per 100 possessions"),
        step("compare", "Next to BC Roma", [
            "<strong>Two of the three best attacks</strong> of the league: BC Roma 2nd, Napoli 3rd. In effective field-goal percentage they are 1st and 2nd.",
            "Neither defense is in the top ten: Napoli 12th, BC Roma 16th.",
            "Napoli plays a little slower: 88 possessions a game against 92."],
            short="Two top-three attacks, two defenses in the bottom third."),
    ],
    "two": ("Who walks out for the tip", "The five who start are not the five who play the most."),
    "two_steps": [
        step("lineup", "The usual five", [
            "<strong>Dowtin and Tarczewski</strong> were at the tip of all 17 games, Seljaas of almost all. Faggian in three of four.",
            "Ramsey starts when he plays: he was there for 13 of the 17 games. Brown is the other option at guard."]),
        step("minutes", "The minutes", [
            "Two of the starters play little: <strong>Faggian 14 minutes, Tarczewski 10</strong>.",
            "Ramsey, Dowtin and Seljaas are at 26 or 27. The starting five played 34 minutes together, the most of any unit, and won them by 17 points per 100 possessions."]),
        step("minutes", "The bench", [
            "<strong>45 points a game from the bench</strong>, the most in Serie A. White (12.5), Caruso (9.6 in 14 minutes), Spissu (8.9) and Petrucelli (7.1) all come in.",
            "Brown scores 14.4 in the 5 league games he played."], hl="White,Caruso,Spissu,Petrucelli,Brown",
            short="Ten players in the rotation; the bench scores as much as the starters."),
    ],
    "three": ("Where the points come from", "From the catch, from the run, and from the best shooting in Italy."),
    "three_steps": [
        step("teamshots", "Every shot of the season", ["Each dot is a Napoli shot, filled if it went in. Seventeen games on one floor.", "Now watch the arc."], zoom="all"),
        step("teamshots", "Almost half from three", [
            "<strong>45% of the shots are threes.</strong> In Serie A Napoli makes 39.6% of them, the best percentage of the league.",
            "From above the break: 39.8%, also 1st."], zoom="three", note="Threes: 45% of the shots; 39.6% made in Serie A, 1st"),
        step("teamshots", "Zoom in: the rim", [
            "Inside it is the same story: <strong>70% at the rim</strong> (3rd) and 55% in the rest of the paint (1st).",
            "Napoli is 3rd in points in the paint: 40 a game."], zoom="rim", note="At the rim: 70%, 3rd of 16"),
        step("zones", "The whole menu", ["Five zones, one line each: how often Napoli shoots from there, and how well.",
                                         "The only weak zone is the one it avoids: the mid-range, 8% of the shots, made at 27% (last)."]),
        step("offense", "First in four plays", [
            "<strong>Shots on the catch</strong>: 1.40 points each time, 1st. <strong>Fast breaks</strong>: 1.30, 1st. Isolations and plays off screens are 1st too, on fewer possessions.",
            "The roll man is 2nd: 1.12."], hl="Catch and shoot,Transition,Isolation,Off screen,P&R roll man"),
        step("offense", "The exceptions", [
            "<strong>Handoffs</strong>: 0.24 points per possession, last in the league, on 5% of the possessions.",
            "Put-backs are last too (1.12), and rare: 4% of the possessions."], hl="Handoff,Put-back"),
        step("clock", "Good at any moment", [
            "Napoli shoots when the league shoots: no hurry, no waiting.",
            "But it scores more: <strong>1.19 points per play in the first 8 seconds</strong> (league 1.08) and 1.14 in the middle of the clock (1.04). Late, it is at the league average: 0.95."]),
        step("turnovers", "The ball", [
            "13 turnovers a game, the league average: <strong>15 or more in 3 games of 9</strong>.",
            "Four in ten are steals (50 of 119). Spissu loses 2.4 a game, the most among the regulars."]),
        step("assists", "The hands behind it", [
            "<strong>Spissu</strong> is the passer in the three most frequent pairs. To Caruso: 23 assists, 17 to the roll man, 21 finished at the rim. To White: 21. To Seljaas: 13, mostly threes.",
            "Dowtin finds Seljaas too: 12 assists, 10 of them threes. Six baskets in ten come from an assist (341 of 548)."],
            short="Threes on the catch, fast breaks, the roll man; few weak spots."),
    ],
    "players": [
        player("Dowtin", "The engine", "Every game, 27 minutes, the ball in his hands. Half of his plays are pick-and-rolls.",
               ["5.4 assists and 0.6 turnovers a game", "58% on two-point shots (35 of 60)", "As a defender he allows 40% shooting"],
               ["0.79 points per isolation, on 33 plays", "34% from three (13 of 38)", "Handoffs: 2 points in 10 plays"],
               "Drives both ways: 25 left, 22 right. 19 step-backs, the most of the team."),
        player("Ramsey", "The scorer", "The first scorer of the team: almost eighteen points a game when he plays.",
               ["17.7 points a game", "44% from three (18 of 41)", "1.43 points per catch-and-shoot play (42 plays)"],
               ["Missed 4 of the 17 games", "0.88 points per handoff (24 plays)", "The team is 5 points per 100 possessions worse with him on the floor"],
               "Drives left on 30 of 49 drives. After a ball screen he never passed to the roll man: 0 in 44."),
        player("Seljaas", "The forward who opens the floor", "Two shots in three are threes, and the team is at its best when he plays.",
               ["Best on/off of the team: 20 points per 100 possessions", "39% from three in the EuroCup (23 of 59)", "4.8 rebounds a game"],
               ["31% from three in Serie A (15 of 49)", "2 points in 12 catch-and-drive plays", "Faces the most shots of the team as a defender (136), made at 47%"],
               "Sets 61 ball screens and pops out: 29 pick-and-pop plays, the most of the team."),
        player("White", "The finisher", "Off the bench, around the basket: three shots in four go in from two.",
               ["12.5 points in 24 minutes", "76% on two-point shots (31 of 41)", "1.73 points per cut and 1.72 per fast break"],
               ["As a defender he allows 57% shooting and 1.32 points per shot, the highest values among players who defended 50 shots or more", "Rarely creates: 7 drives in 114 shots"],
               "Second screener of the team: 77 of the 346 ball screens in the feed (Caruso 94)."),
        player("Spissu", "The passer off the bench", "Twenty-two minutes, five assists. Half of his pick-and-rolls end with the roll man.",
               ["5.1 assists in 22 minutes", "41% from three (13 of 32)", "1.24 points per play as pick-and-roll handler (38 plays)"],
               ["2.4 turnovers a game, the most among the regulars", "Reached the rim twice in 96 pick-and-rolls", "0.80 points per catch-and-drive play (15 plays)"],
               "Left-handed: 95% of his shots. Caruso is his screener on 34 of his 96 pick-and-rolls."),
        player("Petrucelli", "The defender", "Comes in to guard the ball. Opponents shoot 38% against him.",
               ["As a defender he allows 38% shooting, the lowest value among players who defended 50 shots or more", "1.35 points per catch-and-shoot play (17 plays)", "1.0 turnover a game"],
               ["0.67 points per play as pick-and-roll handler (36 plays)", "40% from the field in 16 games (46 of 116)",
                "The team is 9 points per 100 possessions worse with him on the floor"],
               "Drives both ways: 16 left, 17 right."),
    ],
    "next_roles": {"Brown": "Guard, 10 of 17 games played", "Caruso": "Center off the bench", "Faggian": "Starting wing",
                   "Tarczewski": "Starting center", "Jakimovski": "Forward, 4 games played", "Sankare": "End of the bench"},
    "five": ("Habits and hidden value", "Three things a box score does not show."),
    "pnr_titles": ["Dowtin: the pull-up", "Spissu: the pass to the roll man", "Ramsey: never the roll man", "Petrucelli: the least paying"],
    "five_steps": [
        step("pnr-0", "After the screen: Dowtin", [
            "<strong>He keeps the ball three times in four.</strong> The floater or mid-range shot is his first ending and it pays: 50 points in 43 plays.",
            "The three off the dribble pays less: 18 points in 22. His most frequent screener is Tarczewski."]),
        step("pnr-1", "After the screen: Spissu", [
            "The opposite: <strong>half of his pick-and-rolls end with the roll man</strong>, 48 of 96, for 75 points.",
            "He went to the rim himself twice. His screener is Caruso."]),
        step("pnr-2", "After the screen: Ramsey", [
            "<strong>No pass to the roll man in 44 plays.</strong> When he passes, it is to the screener who pops out (9), usually Seljaas.",
            "His own mid-range shot: 24 points in 18 plays."]),
        step("pnr-3", "After the screen: Petrucelli", [
            "The fewest plays of the four (41) and the fewest points: <strong>7 points in 15 floaters or mid-range shots</strong>.",
            "At the rim it is different: 11 points in 8 drives."]),
        step("drives", "Which way they go", [
            "<strong>Ramsey goes left</strong>: 30 of his 49 drives.",
            "Dowtin (25 left, 22 right) and Petrucelli (16 and 17) have no favourite side."]),
        step("onoff", "Who changes the team", [
            "With <strong>Seljaas</strong> on the floor Napoli outscores opponents by 12 points per 100 possessions. Without him it loses by 8.",
            "With Faggian and Petrucelli the team does worse. Small samples: a question for the film, not a ranking."]),
    ],
    "six": ("A defense that gambles", "Second in turnovers forced. Last in fouls and in shots allowed on the catch."),
    "six_steps": [
        step("coverage", "On the screen", [
            "On the pick-and-roll Napoli is <strong>close to the league average</strong>: over the screen 55% of the time, a switch 25%.",
            "BC Roma switches less (20%) and hedges a little more."]),
        step("defense", "What is closed", [
            "<strong>The ball handler</strong>: 0.91 points on the pick-and-roll, 6th. Drives after the catch and cuts are 5th, fast breaks 6th.",
            "And the ball: 17.7 turnovers forced per 100 possessions, 2nd in the league. At the rim opponents make 60%, 5th lowest."],
            hl="P&R ball handler,Catch and drive,Cut,Transition"),
        step("defense", "What is open", [
            "<strong>Shots on the catch</strong>: 1.39 points each time, last in the league. Handoffs are last too.",
            "And the line: 54 free throws per 100 shots for the opponents, the most in Serie A."],
            hl="Catch and shoot,Handoff", short="Pressure on the ball; open shooters and many fouls behind it."),
    ],
    "expect": [
        ("Two top-three attacks", "BC Roma scores 108.8 points per 100 possessions (2nd), Napoli 105.4 (3rd). The defenses are 16th and 12th."),
        ("Shots on the catch", "Napoli scores 1.40 points per catch-and-shoot play (1st); BC Roma allows 1.34 (15th). BC Roma scores 1.30 (4th); Napoli allows 1.39 (16th)."),
        ("The free-throw line", "Napoli's opponents shoot 53.7 free throws per 100 shots, the most in the league. BC Roma shoots 26.9, the fewest."),
        ("The ball", "Napoli forces 17.7 turnovers per 100 possessions (2nd). BC Roma loses 13.6 (6th fewest)."),
        ("The fast break", "Napoli scores 1.30 points per fast break (1st); BC Roma allows 1.30 (13th). BC Roma runs on 17% of its possessions; Napoli allows 1.09 (6th)."),
        ("The pick-and-roll", "BC Roma's ball handlers score 1.12 points (1st); Napoli allows 0.91 (6th). Napoli's roll man scores 1.12 (2nd); BC Roma allows 0.92 (5th)."),
    ],
    "watch": ["Napoli's threes on the catch: how many, how many made.", "BC Roma's free throws, and Napoli's team fouls by quarter.",
              "BC Roma's turnovers, and Napoli's points after them.", "Fast-break points of both teams.",
              "How Spissu's pick-and-rolls end: the pass to Caruso or White.", "Points of the two benches."],
    "footer": "Tendencies, not predictions. Written on 3 Dec 2026 with the Hudl Instat feed up to 22 Nov 2026: 9 Serie A and 8 EuroCup games of Napoli "
              "(last one on 21 Nov), 9 Serie A games of BC Roma. Napoli's games of 6 Dec (Verona) and of EuroCup round 9, and BC Roma's games of 6 and 9 Dec, "
              "are not in the numbers: refresh the page after them. Ranks are within each competition (16 Serie A teams, 32 EuroCup teams). Player cards use "
              "all 17 games for shots and play types, Serie A for the per-game numbers. Pick-and-roll endings are recorded only when the possession ends "
              "with a shot or a shooting foul of the handler or the screener.",
}

BALKAN = {
    "source": "synergy",
    "name": "Balkan", "league": "EuroCup", "teams": 32, "league_games": 9, "games": 9, "competitions": "EuroCup",
    "league_turnovers": 13.7, "weekday": "Tuesday",
    "title": "Balkan: last in attack, one scorer",
    "kicker": "Meet the opponent · Balkan Botevgrad · EuroCup, 15 Dec 2026, away · Synergy data only",
    "hero": "Two wins in nine games. The lowest-scoring attack of the EuroCup, built around one player, and a defense that stops the ball handler and leaves the shooters.",
    "tiles": [("81.7", 1, "", "points per 100 possessions, last of 32"), ("25.7", 1, "%", "from three, 31st of 32"),
              ("0.68", 2, "", "points allowed per pick-and-roll ball handler, 3rd best")],
    "notice": ["How fresh are these numbers",
               "Every number comes from Synergy and stops at <strong>9 Dec 2026</strong>: 9 EuroCup games of Balkan (last one on 8 Dec, at Bahcesehir) and 9 of BC Roma.",
               "Balkan also plays the Bulgarian league: those games are not in this page.",
               "Synergy has no substitutions, no passer of each basket and no shot-clock times, so this page has no rotation by minute, no passer and scorer pairs and no shot-clock chart."],
    "one": ("Nine games, two wins", "Last in the group, one place behind BC Roma. Five games under 70 points."),
    "results_title": "Nine EuroCup games, seven losses",
    "results_sub": "Bars: points scored, in order of date. Gold line = points allowed.",
    "faces": None,
    "one_steps": [
        step("results", "The EuroCup so far", [
            "Balkan is <strong>2-7, last of the eight teams</strong> of the group. BC Roma is 3-6, one place above.",
            "The two wins: at Bosna (78-70) and at home against Ulm (86-78). The last game was the heaviest loss: 68-108 at Bahcesehir."]),
        step("results", "The first game", [
            "The third bar is the first leg, on 13 Oct in Rome: <strong>BC Roma won 77-72</strong>.",
            "Balkan lost the ball 22 times that night, its highest number of the nine games, and played without McCoy."]),
        step("compare", "Next to BC Roma", [
            "<strong>The lowest-scoring attack of the EuroCup</strong>: 81.7 points per 100 possessions, 32nd of 32. BC Roma is 18th with 94.5.",
            "The two defenses are close: 98.3 allowed (24th) and 97.6 (21st). And so are the lost balls: Balkan 31st, BC Roma 32nd.",
            "The gap is on the defensive glass: Balkan takes 75% of the opponents' misses (4th), BC Roma 67% (31st)."],
            short="The worst attack of the 32, an average defense, strong on the defensive glass."),
    ],
    "two": ("Who is on the floor", "No fixed five: 146 different fives in nine games, none with more than 25 possessions together."),
    "lineup_sub": "Synergy has no starters: these are the five players who shared the floor for most possessions in attack (25), "
                  "from point guard to center by Synergy role. 9 games.",
    "two_steps": [
        step("lineup", "The most used five", [
            "<strong>Toshkov, Stoimenov, McCoy, Bonilla, Chomche</strong>: 25 possessions together in attack, in nine games.",
            "It is little: Balkan has used 146 different fives, and the roster has changed. Edge played only the first three games; Bonilla arrived in the fourth."]),
        step("units", "Five fives", [
            "Only one of the five most used fives <strong>outscores its opponents</strong>: Toshkov, Stoimenov, McCoy, Okwera, Dimitrov (+9 per 100 possessions, on 20 possessions).",
            "Two of the five include Edge, who has not played since 13 Oct. Samples of 19 to 25 possessions: a first look, not a ranking."]),
        step("minutes", "The minutes", [
            "<strong>Toshkov and McCoy play 29 minutes</strong>, Bonilla 27. In the last three games Toshkov was at 30, 34 and 35.",
            "Chomche played 27 and 25 minutes in the last two games, after 15 on average in the first seven. Mathon, the other center, did not play in either."]),
        step("minutes", "Who went out", [
            "<strong>Okwera</strong> played 37 minutes in the first game and 7, 10 and 8 in the last three.",
            "Edge (31 minutes, 12.3 points in three games) is not in the recent box scores. Check who is available."],
            hl="Okwera,Edge,Mathon", short="Toshkov, McCoy and Bonilla carry the minutes; the rest changes."),
    ],
    "three": ("Where the points come from", "Not from outside. Balkan is last or next to last in every number that involves a jump shot."),
    "three_steps": [
        step("teamshots", "Every shot of the season", ["Each dot is a Balkan shot, filled if it went in. Nine games on one floor.", "Now watch the arc."], zoom="all"),
        step("teamshots", "One in four from three", [
            "<strong>25.7% from three</strong>: 52 of 202, 31st of 32. Above the break 24.8% (31st), in the corners 28.1% (29th).",
            "Balkan knows it: only 36% of its shots are threes, the 26th share. On the catch it makes 25.5%, the lowest value of the 32."],
            zoom="three", note="Threes: 36% of the shots, 25.7% made, 31st of 32"),
        step("teamshots", "Zoom in: the rim", [
            "Four shots in ten are at the rim, made at <strong>59%</strong>: 24th.",
            "The short shots just outside it go in more than elsewhere in the EuroCup (18 of 36, 4th), but they are few."],
            zoom="rim", note="At the rim: 59%, 24th of 32"),
        step("zones", "The whole menu", ["Five zones, one line each: how often Balkan shoots from there, and how well.",
                                         "The two three-point zones are 29th and 31st."]),
        step("offense", "The most frequent play is the worst", [
            "<strong>Spot-ups end 26% of the possessions</strong> and are worth 0.68 points: last of 32.",
            "The pick-and-roll ball handler is next: 19% of the possessions, 0.75 points, 29th."], hl="Spot-up,P&R ball handler"),
        step("offense", "What is left", [
            "The fast break is the most paying of the frequent plays, <strong>1.08 points</strong>, and still 27th. Cuts: 1.16, 28th.",
            "Only the plays off screens are in the top ten (6th), on 1% of the possessions. The roll man is 17th."],
            hl="Transition,Cut,Off screen,P&R roll man"),
        step("turnovers", "The lost balls", [
            "<strong>Fifteen turnovers or more in 5 games of 9</strong>; 22 in Rome, 21 in the last game.",
            "McCoy loses 3.4 a game, Stoimenov and Bonilla 2.3. Per 100 possessions Balkan is 31st; only BC Roma loses more."],
            short="No outside shot, a pick-and-roll that does not pay, many lost balls."),
    ],
    "players": [
        player("McCoy", "The scorer", "Twenty points a game, twice the second scorer. He missed the first leg.",
               ["20.4 points in 29 minutes", "58% on two-point shots (52 of 89); 28 of 52 away from the rim", "1.30 points per fast-break play (20 plays) and 1.38 per handoff (13)"],
               ["26% from three (7 of 27)", "3.4 turnovers a game", "0.67 points per play as pick-and-roll handler, on 48 plays"],
               "Drives right twice as often as left: 20 against 11. After a ball screen 18 of his 63 shots are his own drives to the rim (9 made)."),
        player("Toshkov", "The point guard", "The one player Balkan cannot take off the floor: 35 minutes in the last game.",
               ["With him the team loses by 8 points per 100 possessions; without him by 38", "40% from three (12 of 30), the only regular above 36%",
                "1.19 points per play as pick-and-roll handler (31 plays)"],
               ["0.64 points per isolation (11 plays)", "3 of 9 on two-point shots away from the rim"],
               "After a ball screen he passes: 36 of the 67 shots that follow are kick-outs to a teammate, made 12 times. "
               "As a defender he faces the most plays of the team: 94."),
        player("Stoimenov", "The second option", "The second most used player, on low percentages.",
               ["10.0 points in 21 minutes", "1.19 points per fast-break play (21 plays)", "22 points at Bosna, in one of the two wins"],
               ["0.74 points per play on 122 plays", "24% from three (8 of 34) and 45% on twos (26 of 58)", "61% on free throws (14 of 23)"],
               "As pick-and-roll handler: 0.55 points per play; 2 of 11 on floaters and mid-range shots after the screen."),
        player("Bonilla", "The wing who rebounds", "Six games since he arrived: 27 minutes, six rebounds, no three.",
               ["6.3 rebounds and 2.8 assists a game", "The team is 22 points per 100 possessions better with him on the floor", "36 of his 42 shots are twos"],
               ["0 of 6 from three", "0.71 points per fast-break play, on 21 plays", "2.3 turnovers a game"],
               "Three shots in four are at the rim (32 of 42), made 17 times."),
        player("Chomche", "The center", "Everything at the rim: put-backs, cuts and rolls. More minutes in the last two games.",
               ["76% from the field (26 of 34), all twos", "1.29 points per put-back (17 plays) and 1.40 as roll man (10)", "22 offensive rebounds and 11 blocks in 153 minutes"],
               ["42% on free throws (8 of 19)", "The team is 10 points per 100 possessions worse with him on the floor"],
               "27 and 25 minutes in the last two games, with Mathon out; 15 a game before."),
        player("Ivanov", "The shooter off the bench", "Fifteen minutes, two shots in three from behind the arc.",
               ["35% from three (6 of 17), second of the team after Toshkov", "9 of 10 on free throws", "1.15 points per spot-up (13 plays)"],
               ["4.6 points a game", "3 of 9 on two-point shots", "0.5 rebounds a game"],
               "30 and 28 minutes in the second and third game, 15 or fewer in every game since."),
    ],
    "next_roles": {"Okwera": "Forward, few minutes lately", "Ducas": "Wing off the bench", "Mathon": "Center, out of the last two games",
                   "Edge": "Guard, first three games only", "Dimitrov": "Forward off the bench", "Grozev": "Wing, end of the bench"},
    "five": ("Habits and hidden value", "Three things a box score does not show."),
    "pnr_titles": ["Toshkov: the pass first", "McCoy: to the rim", "Stoimenov: the shot that does not fall"],
    "five_steps": [
        step("pnr-0", "After the screen: Toshkov", [
            "<strong>He passes more than he shoots.</strong> Of the 67 shots that follow his ball screens, 36 are kick-outs to a teammate: 12 made, 29 points.",
            "When he keeps it, he goes to the rim (7 of 10) or shoots the three (5 of 8). Three mid-range shots in nine games."]),
        step("pnr-1", "After the screen: McCoy", [
            "<strong>The drive to the rim is his first ending</strong>: 18 shots, 9 made.",
            "His kick-outs pay more than Toshkov's: 25 points on 22 shots. The three off the dribble does not: 1 of 6."]),
        step("pnr-2", "After the screen: Stoimenov", [
            "<strong>Two of 11 on floaters and mid-range shots</strong>, his most frequent ending when he keeps the ball.",
            "The screeners get little from any of the three: 22 shots in total for the roll man and the pick and pop."]),
        step("drives", "Which way they go", [
            "<strong>McCoy goes right</strong>: 20 of his 31 drives that end with a shot.",
            "Stoimenov (8 left, 10 right) and Toshkov (5 and 5) have no favourite side."]),
        step("onoff", "Who changes the team", [
            "Balkan is outscored with every player on the floor. With <strong>Toshkov</strong> the gap is 8 points per 100 possessions; in the 220 possessions without him, 38.",
            "Bonilla is next. Okwera, Edge and Ducas are at the bottom. Nine games: a question for the film, not a ranking."]),
    ],
    "six": ("A defense that stops the ball, not the pass", "Third against the ball handler. Thirtieth against the roll man, thirty-first against the spot-up."),
    "six_steps": [
        step("schemes", "Where it is tested", [
            "No zone in nine games. <strong>Opponents run on 16% of the possessions</strong> against Balkan, the second highest share of the 32, for 1.27 points.",
            "After a time-out it allows 1.08 points; the EuroCup average is 0.90."]),
        step("defense", "What is closed", [
            "<strong>The pick-and-roll ball handler</strong>: 0.68 points each time, 3rd best, with a turnover on 23% of those plays.",
            "Put-backs are worth 0.88 (2nd), cuts 1.13 (4th). Balkan takes three defensive rebounds in four (4th)."],
            hl="P&R ball handler,Put-back,Cut,Off screen"),
        step("defense", "What is open", [
            "<strong>The pass out of the pick-and-roll</strong>: the roll man scores 1.26 (30th), the spot-up 1.09 (31st).",
            "From the corners opponents make 47% of their threes (30th). Fast breaks: 26th. Post-ups and handoffs: 28th."],
            hl="P&R roll man,Spot-up,Transition,Post-up,Handoff", short="It takes the ball handler away; the pass behind him finds open shots."),
    ],
    "expect": [
        ("The ball", "Balkan loses it on 18.6 of 100 possessions (31st), BC Roma on 19.8 (32nd). Both take it away: BC Roma is 1st in steals (9.1 a game), Balkan 2nd (8.8)."),
        ("The catch and the shot", "Balkan allows 1.09 points per spot-up (31st) and 47% from the corners. The spot-up is BC Roma's most frequent play (27% of the possessions), worth 0.86 (24th)."),
        ("The roll man", "Balkan allows 0.68 points to the ball handler (3rd) and 1.26 to the roll man (30th). BC Roma's roll man scores 1.10 (14th), its ball handler 0.90 (10th)."),
        ("The fast break", "Opponents run on 16% of the possessions against Balkan, for 1.27 points (26th). BC Roma runs on 15% of its own, for 1.16 (16th)."),
        ("The second shot", "Balkan takes 75% of the defensive rebounds (4th); BC Roma is 28th in offensive rebounds. At the other end BC Roma allows 1.44 points per put-back, the most of the 32."),
        ("The free throws", "BC Roma shoots 37.5 free throws per 100 shots (6th) and makes 82% (2nd). Balkan shoots 24.9 (31st) and makes 73%."),
    ],
    "watch": ["Turnovers and steals of both teams.", "BC Roma's spot-up threes, and how many from the corners.",
              "Points of BC Roma's roll man.", "BC Roma's fast-break points.",
              "Balkan's offensive rebounds and put-backs, Chomche first.", "McCoy's shots: drives to the right, and his turnovers."],
    "footer": "Tendencies, not predictions. Every number comes from the Synergy pull of 14 Dec 2026: 9 EuroCup games of Balkan (to 8 Dec) and 9 of BC Roma "
              "(to 9 Dec). The Bulgarian league games of Balkan are not in the numbers. Ranks are among the 32 EuroCup teams, 1 = best. Minutes come from the "
              "Synergy box scores, roles are Synergy's offensive roles. Pick-and-roll endings and drive directions count only possessions that end with a shot; "
              "on/off values and fives come from the lineup possessions of 9 games: small samples.",
}

UDINE = {
    "source": "synergy",
    "name": "Udine", "league": "Serie A", "teams": 16, "league_games": 11, "games": 11, "competitions": "Serie A",
    "league_turnovers": 13.0, "weekday": "Saturday",
    "title": "Udine: a top-five defense, the last shooting",
    "kicker": "Meet the opponent · APU Udine · Serie A, 19 Dec 2026, away · Synergy data only",
    "hero": "Five wins in eleven games. A defense that closes the rim and the guarded three, an attack that takes many threes and makes the fewest, "
            "and a point guard who has been out for a month.",
    "tiles": [("94.2", 1, "", "points allowed per 100 possessions, 5th of 16"), ("30.0", 1, "%", "from three, last of 16"),
              ("74.6", 1, "%", "of the defensive rebounds, 3rd")],
    "notice": ["How fresh are these numbers",
               ("Every number comes from Synergy and stops at <strong>13 Dec 2026</strong>: 11 Serie A games of Udine (last one on 13 Dec, at Virtus Bologna) "
                "and 11 of BC Roma (last one on 12 Dec, Napoli)."),
               "It is the first game of the season between the two teams. Udine's loss in Rome on 25 Oct was against Maxima Roma.",
               "Synergy has no substitutions, no passer of each basket and no shot-clock times, so this page has no rotation by minute, no passer and scorer pairs and no shot-clock chart."],
    "one": ("Eleven games, five wins", "Tenth in Serie A, three places above BC Roma. Three wins at home, two away by one basket."),
    "results_title": "Eleven Serie A games, five wins",
    "results_sub": "Bars: points scored, in order of date. Gold line = points allowed.",
    "faces": None,
    "one_steps": [
        step("results", "Serie A so far", [
            "Udine is <strong>5-6, tenth</strong>. BC Roma is 3-8, thirteenth.",
            "Three wins at home (Scafati, Tortona, Trieste) and two away by a single basket: 85-84 at Cantù, 84-81 at Varese."]),
        step("results", "The last five", [
            "<strong>Two wins in the last five</strong>: Varese and Trieste. Losses to Milano, at Verona and, last Sunday, 78-90 at Virtus Bologna.",
            "Udine has not scored 90 points in any of the eleven games; it allowed 90 or more three times."]),
        step("compare", "Next to BC Roma", [
            "<strong>Opposite teams.</strong> Udine scores 89.7 points per 100 possessions (15th of 16) and allows 94.2 (5th). BC Roma scores 105.3 (2nd) and allows 106.1 (16th).",
            "Udine has the lowest effective field-goal percentage of the league, BC Roma the highest.",
            "Udine takes 75% of the defensive rebounds (3rd), BC Roma 70% (8th)."],
            short="The 15th attack and the 5th defense against the 2nd attack and the 16th defense."),
    ],
    "two": ("Who is on the floor", "The most used five has not played together since 8 Nov: Sisko, the point guard, is out."),
    "lineup_sub": "Synergy has no starters: these are the five players who shared the floor for most possessions in attack (79), "
                  "from point guard to center by Synergy role. 11 games. Sisko has not played since 8 Nov.",
    "two_steps": [
        step("lineup", "The most used five", [
            "<strong>Sisko, Mobio, Battle, Valentine, McGlynn</strong>: 79 possessions together in attack, all before 8 Nov.",
            "Sisko played 9 minutes that day and none since. Calzavara has taken his place: 32 and 25 minutes in the last two games."]),
        step("units", "Five fives", [
            "Only the first of the five most used fives <strong>outscores its opponents</strong> (+6 per 100 possessions), and it is the one with Sisko.",
            "The two without him, Calzavara with Mobio, Battle, Valentine and Spencer or McGlynn, are at -23 and -17, on about 40 possessions each."]),
        step("minutes", "The minutes", [
            "<strong>Valentine 29 minutes, Battle 28</strong>, Calzavara 24. Then Mobio and Spencer at 22.",
            "Bucarelli played 22 minutes in each of the last three games, after 13 on average before."]),
        step("minutes", "Who is out, who is new", [
            "<strong>Sisko</strong> (5.7 assists) has missed four games, <strong>Bendzius</strong> (11 of 34 from three) the last three.",
            "Minchev played his first two games on 6 and 13 Dec: 22 and 20 minutes. Check who is available."],
            hl="Sisko,Bendzius,Minchev", short="Battle and Valentine carry the minutes; the point guard has changed."),
    ],
    "three": ("Where the points come from", "From behind the arc, in theory: 45% of the shots are threes, and three in ten go in."),
    "three_steps": [
        step("teamshots", "Every shot of the season", ["Each dot is a Udine shot, filled if it went in. Eleven games on one floor.", "Now watch the arc."], zoom="all"),
        step("teamshots", "Many threes, few made", [
            "<strong>30.0% from three</strong>: 101 of 337, last of 16. Only four teams take a larger share of their shots from there (45%).",
            "On the catch Udine makes 30.1%, also the lowest value of the league."],
            zoom="three", note="Threes: 45% of the shots, 30.0% made, last of 16"),
        step("teamshots", "Zoom in: the rim", [
            "A third of the shots are at the rim, made at <strong>60%</strong>: 13th.",
            "Udine goes to the line less than anyone: 26 free throws per 100 shots."],
            zoom="rim", note="At the rim: 60%, 13th of 16"),
        step("zones", "The whole menu", ["Five zones, one line each: how often Udine shoots from there, and how well.",
                                         "The two three-point zones are 15th and 16th; the short and mid-range shots are in the top six."]),
        step("offense", "Shooters and a ball handler", [
            "<strong>Spot-ups end 26% of the possessions</strong> (2nd highest share) and are worth 1.00 point: 8th.",
            "The pick-and-roll ball handler is next: 20% of the possessions, 0.74 points, 14th."], hl="Spot-up,P&R ball handler"),
        step("offense", "What works, what does not", [
            "<strong>Isolations are worth 1.08 points, 2nd in the league</strong>, on 5% of the possessions.",
            "No team runs less: 11% of the possessions in transition, and 16th in points there. Post-ups are 15th."],
            hl="Isolation,Transition,Post-up"),
        step("turnovers", "The lost balls", [
            "<strong>16 turnovers per 100 possessions</strong>, the 4th most in the league. BC Roma loses 13.8 (5th fewest).",
            "Three of the last four games are above the league average: 19, 18 and 23, the last at Virtus Bologna."],
            short="Many threes at the lowest percentage, few free throws, no fast break."),
    ],
    "players": [
        player("Battle", "The scorer", "Nineteen points a game, and the team's balance turns with him.",
               ["18.8 points in 28 minutes; 27 at Virtus Bologna", "1.14 points per spot-up (65 plays), 1.12 off screens (33) and in transition (32)",
                "40 of 46 on free throws", "With him Udine is +2 per 100 possessions; without him -19"],
               ["32% from three (27 of 85)", "0.71 points per play as pick-and-roll handler (28 plays)", "2.5 turnovers a game"],
               "As a defender he faces the most plays of the team, 116, for 0.74 points each."),
        player("Valentine", "The shooter who rebounds", "Three shots in four from behind the arc, 29 minutes a game.",
               ["5.4 rebounds a game from the guard spot", "1.11 points per spot-up (38 plays)", "Opponents score 0.55 points per spot-up against him (47 plays)"],
               ["31% from three (27 of 88)", "0.69 points per play as pick-and-roll handler (39 plays)",
                "With him on the floor Udine is -10 per 100 possessions; in the 265 without him, +12"],
               "After a ball screen he shoots the three off the dribble: 20 of his 44 endings, 6 made."),
        player("Calzavara", "The point guard now", "Starter in the last two games, with Sisko out. He lives at the line.",
               ["4.3 assists a game", "52 free throws, the most of the team (39 made)", "1.41 points per isolation (17 plays)"],
               ["29% from three (10 of 34); 0 of 6 off the dribble after a screen", "Opponents score 1.16 points per pick-and-roll against him (43 plays)",
                "2.1 turnovers a game"],
               "Drives right: 12 of his 15 drives that end with a shot. After a screen his kick-outs are worth 77 points on 58 shots."),
        player("Spencer", "The center at the rim", "Rebounds, blocks and put-backs. No shot outside the paint.",
               ["6.5 rebounds in 22 minutes; 31 offensive rebounds", "70% from the field (28 of 40)", "12 blocks; 1.29 points per put-back (17 plays)"],
               ["4 of 12 on free throws", "5.5 points a game"],
               "Put-backs, rolls and cuts are 80% of his plays."),
        player("McGlynn", "The other center", "He starts; Spencer plays more.",
               ["1.40 points per cut (15 plays) and 1.04 as roll man (23)", "5.4 rebounds in 18 minutes", "12 of 14 on free throws"],
               ["0.50 points per post-up (16 plays)", "48% on two-point shots (29 of 60)"],
               "The most frequent screener of Calzavara and Sisko."),
        player("Bucarelli", "The second ball handler", "Twenty-two minutes in each of the last three games.",
               ["3.0 assists in 16 minutes", "33% from three (11 of 33), the best of the regular shooters"],
               ["0.63 points per play as pick-and-roll handler (35 plays)", "35% on two-point shots (11 of 31)",
                "Opponents score 1.13 points per play against him (77 plays)"],
               "8 turnovers at Virtus Bologna, in the last game."),
    ],
    "next_roles": {"Mobio": "Forward, starter", "Sisko": "Point guard, out since 8 Nov", "Bendzius": "Shooting forward, out of the last three games",
                   "Cavallero": "Forward off the bench", "Minchev": "Forward, two games so far"},
    "five": ("Habits and hidden value", "Three things a box score does not show."),
    "pnr_titles": ["Calzavara: the kick-out", "Sisko: the roll man (out since 8 Nov)", "Bucarelli: to the rim, with little", "Valentine: the three off the dribble"],
    "five_steps": [
        step("pnr-0", "After the screen: Calzavara", [
            "<strong>Half of the shots are kick-outs</strong>: 58 of 115, worth 77 points, 30 made.",
            "When he keeps it he drives (13 of 28 at the rim). His three off the dribble: 0 of 6."]),
        step("pnr-1", "After the screen: Sisko", [
            "<strong>He finds the roll man more than the others</strong>: 19 of 73 shots, 11 made.",
            "He has not played since 8 Nov; if he is back, this is his habit."]),
        step("pnr-2", "After the screen: Bucarelli", [
            "<strong>Twelve drives, four made</strong>, and 1 of 7 on floaters and mid-range shots.",
            "His kick-outs: 23 points on 22 shots."]),
        step("pnr-3", "After the screen: Valentine", [
            "<strong>Twenty threes off the dribble in 44 endings</strong>, 6 made.",
            "One pass to the roll man in eleven games."]),
        step("drives", "Which way they go", [
            "<strong>Calzavara goes right</strong>: 12 of 15. Battle goes left twice as often as right (15 and 7), Valentine too (11 and 4).",
            "Only drives that end with a shot are counted."]),
        step("onoff", "Who changes the team", [
            "<strong>Battle and Valentine are at the two ends.</strong> With Battle Udine is +2 per 100 possessions and -19 without him.",
            "With Valentine it is -10, and +12 in the 265 possessions without him. Eleven games: a question for the film, not a ranking."]),
    ],
    "six": ("A defense that closes the first option", "Second against the ball handler, second against the spot-up, first against cuts."),
    "six_steps": [
        step("schemes", "Where it is tested", [
            "No zone in eleven games. In the half court Udine allows <strong>0.89 points per possession</strong>; the league average is 0.95.",
            "In transition it allows 1.21, above the average, and opponents run on 15% of the possessions (5th highest share)."]),
        step("defense", "What is closed", [
            "<strong>The pick-and-roll ball handler</strong> (0.78 points, 2nd) and <strong>the spot-up</strong> (0.88, 2nd). Cuts: 1st.",
            "At the rim opponents make 57% (3rd lowest). The catch-and-shoot threes tagged as guarded go in at 25%, the lowest value of the league."],
            hl="P&R ball handler,Spot-up,Cut"),
        step("defense", "What is open", [
            "<strong>The fast break</strong> (1.21, 12th), the roll man (1.18, 12th), post-ups (14th) and put-backs (11th).",
            "When the shooter is left open the three goes in at 46% (37 of 80), the highest value allowed in the league. Post-ups draw 0.8 free throws per shot."],
            hl="Transition,P&R roll man,Post-up,Put-back", short="It closes the first option; it pays on the run, on the roll and on the open three."),
    ],
    "expect": [
        ("The best attack against a top-five defense", "BC Roma scores 105.3 points per 100 possessions (2nd), with the highest effective field-goal percentage of the league. Udine allows 94.2 (5th) and the 3rd lowest."),
        ("The ball handler", "BC Roma's pick-and-roll ball handler is worth 1.01 points (2nd); Udine allows him 0.78 (2nd)."),
        ("The fast break", "BC Roma runs on 16% of its possessions (4th highest share) for 1.10 points. Udine's defense is 12th there, and Udine itself runs less than anyone."),
        ("The roll man", "BC Roma's roll man ends 9% of the possessions (3rd highest share) for 1.08 points (7th). Udine is 12th against him."),
        ("Udine's threes", "Udine makes 30.0% (16th) on 45% of its shots. BC Roma allows 37.9% (14th), and 1.12 points per spot-up (15th)."),
        ("The second shot", "Udine takes 31% of its own misses (6th). BC Roma allows 1.38 points per put-back, the most in the league."),
    ],
    "watch": ["BC Roma's fast-break possessions and points.", "Points of BC Roma's ball handler and of its roll man.",
              "BC Roma's threes: guarded or open on the catch.", "Udine's three-point attempts and percentage.",
              "Udine's offensive rebounds and put-backs, Spencer first.", "Who runs Udine's attack: Calzavara, Bucarelli, or Sisko back."],
    "footer": "Tendencies, not predictions. Every number comes from the Synergy pull of 14 Dec 2026: 11 Serie A games of Udine (to 13 Dec) and 11 of BC Roma "
              "(to 12 Dec). Ranks are among the 16 Serie A teams, 1 = best. Minutes come from the Synergy box scores, roles are Synergy's offensive roles. "
              "Pick-and-roll endings and drive directions count only possessions that end with a shot; on/off values and fives come from the lineup "
              "possessions of 11 games: small samples.",
}

MANRESA = {
    "source": "synergy",
    "name": "Manresa", "league": "EuroCup", "teams": 32, "league_games": 10, "games": 10, "competitions": "EuroCup",
    "league_turnovers": 13.7, "weekday": "Tuesday",
    "title": "Manresa: the press, the rim, one scorer",
    "kicker": "Meet the opponent · Kids&Us Manresa · EuroCup, 22 Dec 2026, home · Synergy data only",
    "hero": "Five wins, five losses, the last three in a row. A defense that presses more than any other and takes the ball away, an attack that "
            "lives at the rim and on the run, and Allen back after five games out.",
    "tiles": [("28", 0, "%", "of the possessions defended with a press, the highest share of 32"),
              ("19.4", 1, "", "turnovers forced per 100 possessions, 2nd of 32"),
              ("1.03", 2, "", "points allowed per pick-and-roll ball handler, last of 32")],
    "notice": ["How fresh are these numbers",
               "Every number comes from Synergy and stops at <strong>15 Dec 2026</strong>: 10 EuroCup games of Manresa (last one against Bahcesehir) and 10 of BC Roma (last one at Balkan).",
               "Manresa also plays the Spanish league: those games are not in this page.",
               "Synergy has no substitutions, no passer of each basket and no shot-clock times, so this page has no rotation by minute, no passer and scorer pairs and no shot-clock chart."],
    "one": ("Ten games, five wins", "Fourth in the group, one win ahead of BC Roma. Four wins in a row, then three losses."),
    "results_title": "Ten EuroCup games, five wins",
    "results_sub": "Bars: points scored, in order of date. Gold line = points allowed.",
    "faces": None,
    "one_steps": [
        step("results", "The EuroCup so far", [
            "Manresa is <strong>5-5, fourth of the eight teams</strong> of the group. BC Roma is 4-6, fifth.",
            "Four wins in a row from 20 Oct to 10 Nov, then three losses: PAOK, at Ulm, Bahcesehir. The last two bars are its two lowest scores: 73 and 65."]),
        step("results", "The first game", [
            "The fourth bar is the first leg, on 20 Oct at Manresa: <strong>Manresa won 108-88</strong>.",
            "Its best night in attack: 1.20 points per possession, 13 threes, 26 assists. BC Roma lost the ball 24 times. Allen did not play."]),
        step("compare", "Next to BC Roma", [
            "<strong>Two teams with close numbers</strong>: 92.1 points per 100 possessions (26th) against 94.1 (18th); 94.9 allowed (14th) against 95.5 (17th).",
            "Manresa scores more in the paint: 36.8 points a game (9th) against 31.2 (22nd).",
            "Both lose the ball: Manresa 27th, BC Roma 32nd. Opponents shoot better against Manresa (27th) than against BC Roma (12th)."],
            short="Close to BC Roma at both ends; more points in the paint, a worse percentage allowed."),
    ],
    "two": ("Who is on the floor", "No fixed five: 246 different fives in ten games, and a roster that keeps changing."),
    "lineup_sub": "Synergy has no starters: these are the five players who shared the floor for most possessions in attack (35), "
                  "from point guard to center by Synergy role. 10 games.",
    "two_steps": [
        step("lineup", "The most used five", [
            "<strong>Villar, Notae, Allen, Agbo, Ongenda</strong>: 35 possessions together in attack, in ten games.",
            "It may not be the five of Tuesday: Villar and Allen missed five games each in the middle of the season, and Notae and Agbo did not play the last one."]),
        step("units", "Five fives", [
            "<strong>The two most used fives outscore their opponents</strong>: +37 per 100 possessions, and +72 for Benitez, Notae, Allen, Vila, Oriola (16 possessions).",
            "The other three are below zero. Samples of 10 to 35 possessions: a first look, not a ranking."]),
        step("minutes", "The minutes", [
            "<strong>Nobody plays 27 minutes.</strong> Allen 26.7, Benitez 22.6, Ongenda 21.7; then eight players between 17 and 20.",
            "In the last game: Allen 25, Benitez 24, Kolenda, Villar and Ongenda 22."]),
        step("minutes", "Who went out", [
            "<strong>Notae</strong> played 7 minutes at Ulm and none against Bahcesehir. Agbo and Beaufort did not play the last game either.",
            "Tamba has 3 minutes since 10 Nov, Minchev none. Scuka and Mobley first played in November. Check who is available."],
            hl="Notae,Agbo,Tamba,Minchev", short="Allen, Benitez and Ongenda carry the minutes; around them the rotation changes."),
    ],
    "three": ("Where the points come from", "At the rim and on the move. The two most frequent plays are at the bottom of the ranking."),
    "three_steps": [
        step("teamshots", "Every shot of the season", ["Each dot is a Manresa shot, filled if it went in. Ten games on one floor.", "Watch the rim first."], zoom="all"),
        step("teamshots", "Zoom in: the rim", [
            "Four shots in ten are at the rim, made at <strong>66%</strong>: 7th of 32.",
            "Ongenda takes 58 of them and makes 40; Oriola makes 26 of 32."],
            zoom="rim", note="At the rim: 66%, 7th of 32"),
        step("teamshots", "The arc", [
            "<strong>44% of the shots are threes</strong>, the 9th highest share, and 30.6% go in: 26th.",
            "Above the break 31.0% (23rd), in the corners 29.6% (28th). On the catch 31.2% (27th)."],
            zoom="three", note="Threes: 44% of the shots, 30.6% made, 26th of 32"),
        step("zones", "The whole menu", ["Five zones, one line each: how often Manresa shoots from there, and how well.",
                                         "Only the rim is in the top ten. The mid-range is 27th, on one shot in nine."]),
        step("offense", "The two most frequent plays", [
            "<strong>Spot-ups end 24% of the possessions</strong> and are worth 0.80 points: 28th of 32.",
            "The pick-and-roll ball handler is next: 19%, 0.68 points, 31st. He loses the ball on 31% of those plays, the highest rate of the 32."],
            hl="Spot-up,P&R ball handler"),
        step("offense", "What pays", [
            "<strong>The fast break</strong>: 15% of the possessions, 1.20 points (14th). Cuts: 1.33 (11th), the 4th highest share.",
            "The roll man is 10th (1.15), handoffs 7th, post-ups 5th on few plays.",
            "And the second shot: Manresa takes 34% of its own misses, 2nd of 32."],
            hl="Transition,Cut,P&R roll man,Handoff,Post-up"),
        step("turnovers", "The lost balls", [
            "<strong>24 turnovers in the last game</strong>, against Bahcesehir; fifteen or more in 4 games of 10.",
            "Benitez and Allen lose 3.0 a game, Bassas 2.5. Per 100 possessions Manresa is 27th; BC Roma is 32nd."],
            short="Strong at the rim, on the run and on the offensive glass; its ball handlers lose the ball."),
    ],
    "players": [
        player("Allen", "The scorer", "Twenty-two points a game in six games. He missed the first leg.",
               ["21.7 points in 27 minutes", "1.71 points per fast-break play (24 plays)", "43% from three (12 of 28) and 7.7 free throws a game"],
               ["0.69 points per play as pick-and-roll handler, on 32 plays", "3.0 turnovers a game", "0.75 points per spot-up (20 plays)"],
               "Drives left three times in four: 9 of 12. Back on 18 Nov after five games out: 24, 25 and 15 points since."),
        player("Benitez", "The point guard", "Half of his plays are pick-and-rolls. 24 points in the first leg.",
               ["4.9 assists a game, the most of the team", "1.21 points per spot-up (19 plays)", "13 of 14 on free throws"],
               ["0.60 points per play as pick-and-roll handler, on 45 plays", "3.0 turnovers a game", "As a defender on the ball handler he allows 1.14 points per play (35 plays)"],
               "Drives right: 11 of 15. After a ball screen he passes: 34 of the 71 shots that follow are kick-outs to a teammate, made 11 times."),
        player("Ongenda", "The center", "Ten games of ten: cuts, rolls, put-backs and blocks.",
               ["64% from the field (41 of 64), all twos", "1.75 points per fast-break play (12) and 1.58 per put-back (12)", "18 blocks and 20 offensive rebounds in 217 minutes"],
               ["1.9 turnovers a game", "0.90 points per post-up (10 plays)", "The team is 3 points per 100 possessions worse with him on the floor"],
               "58 of his 64 shots are at the rim. 20 points in the first leg."),
        player("Oriola", "The roll man", "Eighteen minutes, eleven points, the best efficiency of the team.",
               ["1.33 points per play, on 67 plays", "82% on two-point shots (27 of 33)", "The team is 20 points per 100 possessions better with him on the floor"],
               ["70% on free throws (23 of 33)", "3 points in 18 minutes in the last game"],
               "25 rolls at 1.28 points and 12 put-backs at 1.42. 19 points in the first leg."),
        player("Notae", "The guard who shoots", "The most used player of the team. Seven minutes in the last two games.",
               ["1.44 points per fast-break play (18 plays)", "75% at the rim (21 of 28)", "17 steals in 9 games"],
               ["29% from three (17 of 58)", "0.59 points per play as pick-and-roll handler, on 34 plays", "2 of 12 on threes off the dribble after a ball screen"],
               "Drives left: 7 of 10. Check if he plays: 7 minutes at Ulm, none against Bahcesehir."),
        player("Bassas", "The second point guard", "Seventeen minutes: threes and passes.",
               ["4.1 assists a game", "1.00 point per play as pick-and-roll handler (21 plays)", "5 of 6 on threes off the dribble after a ball screen"],
               ["2.5 turnovers a game", "The team is 19 points per 100 possessions worse with him on the floor",
                "As a defender on the ball handler he allows 1.43 points per play (28 plays)"],
               "33 of his 40 shots are threes (12 made). After a ball screen 20 of the 37 shots that follow are kick-outs, made 5 times."),
    ],
    "next_roles": {"Kolenda": "Guard, ten games of ten", "Vila": "Forward who spots up and runs", "Agbo": "Shooting wing, out of the last game",
                   "Beaufort": "Guard off the bench", "Villar": "Guard, back in the last two games", "Tamba": "Forward, out of the last two games"},
    "five": ("Habits and hidden value", "Three things a box score does not show."),
    "pnr_titles": ["Benitez: the pass first", "Notae: the three that does not fall", "Allen: the kick-out", "Bassas: pass or three"],
    "five_steps": [
        step("pnr-0", "After the screen: Benitez", [
            "<strong>He passes more than he shoots.</strong> Of the 71 shots that follow his ball screens, 34 are kick-outs to a teammate: 11 made, 28 points.",
            "When he keeps it: 7 of 10 at the rim, 5 of 14 on floaters and mid-range shots, 0 of 3 from three."]),
        step("pnr-1", "After the screen: Notae", [
            "<strong>Two of 12 on threes off the dribble</strong>, as frequent as his drives to the rim (6 of 13).",
            "His kick-outs pay most of the four: 18 points on 12 shots."]),
        step("pnr-2", "After the screen: Allen", [
            "<strong>Fifteen kick-outs in 39 shots</strong>, made 5 times. His own drives: 3 of 9.",
            "The pick-and-roll is his least paying play. In the open floor he is worth 1.71 points."]),
        step("pnr-3", "After the screen: Bassas", [
            "<strong>Twenty kick-outs in 37 shots</strong>, made only 5 times; the roll man makes 6 of 7.",
            "He shoots the three off the dribble 6 times and makes 5. Two drives to the rim in ten games."]),
        step("drives", "Which way they go", [
            "<strong>Benitez goes right</strong>: 11 of his 15 drives that end with a shot.",
            "Allen and Notae go left: 9 of 12 and 7 of 10."]),
        step("onoff", "Who changes the team", [
            "<strong>Oriola, Vila and Notae are on the positive side</strong>: with Oriola Manresa is +9 per 100 possessions and -10 without him.",
            "Bassas and Kolenda are at the bottom: -16 and -12 with them, above zero without. Tamba is first, on 206 possessions. Ten games: a question for the film, not a ranking."]),
    ],
    "six": ("A defense that presses", "First in share of possessions with a press, second in turnovers forced. Last against the pick-and-roll ball handler."),
    "six_steps": [
        step("schemes", "Where it is tested", [
            "<strong>It presses on 28% of the possessions</strong>, twice the EuroCup average (13%) and the highest share of the 32. One zone possession in ten games.",
            "Against the press opponents score 0.93 points and lose the ball on 21% of the possessions. Late in the clock Manresa allows 0.74 (average 0.80)."]),
        step("defense", "What is closed", [
            "<strong>The roll man</strong>: 0.92 points each time, 3rd best. Off-screen plays are 4th, put-backs 7th, isolations 11th.",
            "It takes the ball away: 19.4 turnovers forced per 100 possessions, 2nd of 32."],
            hl="P&R roll man,Off screen,Put-back,Isolation"),
        step("defense", "What is open", [
            "<strong>The pick-and-roll ball handler</strong>: 1.03 points, the most allowed of the 32, on 23% of the possessions. He makes one shot in two.",
            "Cuts are worth 1.44 (29th). Opponents shoot few threes, the lowest share of the 32, but make 36% (26th), and 46% when the catch is open."],
            hl="P&R ball handler,Cut", short="It presses and takes the roll man away; the ball handler and the cutter score."),
    ],
    "expect": [
        ("The ball against the press", "Manresa presses on 28% of the possessions and forces 19.4 turnovers per 100 (2nd). BC Roma loses 19.3 (32nd), and lost 24 balls in the first leg."),
        ("The ball handler", "Manresa allows 1.03 points to the pick-and-roll ball handler (32nd). BC Roma's ball handler scores 0.90 (7th). The roll man is closed (3rd); BC Roma's is 14th."),
        ("The cut and the rim", "Manresa allows 1.44 points per cut (29th), and 43% of the opponents' shots are at the rim (5th highest share). BC Roma's cuts are worth 1.17 (26th)."),
        ("The open three", "Opponents make 36.0% from three against Manresa (26th), 46% when the catch is open. BC Roma takes 45% of its shots from three (7th) and makes 30.7% (25th)."),
        ("The second shot", "Manresa takes 34% of its own misses (2nd). BC Roma takes 67% of the defensive rebounds (31st) and allows 1.40 points per put-back, the most of the 32."),
        ("The fast break", "Manresa runs on 15% of its possessions for 1.20 points (14th); Allen alone is worth 1.71. BC Roma's transition defense allows 1.05 (4th)."),
    ],
    "watch": ["BC Roma's turnovers, and how many against the press.", "Points of BC Roma's pick-and-roll ball handler.",
              "BC Roma's cuts and shots at the rim.", "BC Roma's catch-and-shoot threes: open or guarded.",
              "Manresa's offensive rebounds and put-backs, Ongenda and Oriola first.", "Allen's fast breaks and free throws; whether Notae plays."],
    "footer": "Tendencies, not predictions. Every number comes from the Synergy pull of 18 Dec 2026: 10 EuroCup games of Manresa and 10 of BC Roma "
              "(both to 15 Dec). The Spanish league games of Manresa are not in the numbers. Ranks are among the 32 EuroCup teams, 1 = best. Minutes come from the "
              "Synergy box scores, roles are Synergy's offensive roles. Pick-and-roll endings and drive directions count only possessions that end with a shot; "
              "on/off values and fives come from the lineup possessions of 10 games: small samples.",
}

PAGES = {"2026-12-09": LIETKABELIS, "2026-12-12": NAPOLI, "2026-12-15": BALKAN, "2026-12-19": UDINE, "2026-12-22": MANRESA}


def main(days: list[str]) -> None:
    """Write the story page of the games of ``days`` (every game of ``PAGES`` when empty), with an empty data block."""
    for day, texts in PAGES.items():
        if days and day not in days:
            continue
        target = ROOT / "weekly" / "games" / day / "story.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page(texts), encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1:])
