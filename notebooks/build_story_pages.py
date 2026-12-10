"""Write the story pages of Lietkabelis (9 Dec) and Napoli (12 Dec) from the layout of the Trento page.

The head (styles) and the drawing script come from weekly/games/2026-12-06/story.html; the script is made
data-driven (league, drives, screens, numbers of games) and the texts below are written by hand from the
numbers of the Hudl feed. The data block is left empty: ``python -m hudl.story_data`` fills it.

    python notebooks/build_story_pages.py
    python -m hudl.story_data "BC Lietkabelis Panevezys" 2026-12-09 --league EuroCup --role "Milos Ilic=Center"
    python -m hudl.story_data "GeVi Napoli" 2026-12-12 --roster "Napoli Basketball"
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
SOURCE = (ROOT / "weekly/games/2026-12-06/story.html").read_text(encoding="utf-8")
ORDINALS = ["one", "two", "three", "four", "five", "six", "seven"]
PNR_SUB = ("How his pick-and-rolls end, {games} games: share of the endings, shots made of taken, points per play. "
           "Only those that end with his shot or the screener's are in the feed: no kick-outs, no turnovers. "
           "A shooting foul is a play, not a shot.")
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
    body += [part(1, *t["two"]), scrolly(t["two_steps"], [
        figure("lineup", "The five on the floor at the tip",
               f"Most frequent players in the first minute, with the share of that minute they are on the court. {all_games} games.",
               '<div class="courtbox" data-chart="lineup"></div>', wide=True),
        figure("minutes", "Who plays, and how much", f"Minutes and points per game, {league}, {games} games. Players with 3 games or more.",
               rows("minutes", 120)),
    ])]
    body.append(part(None, "Who is on the floor, minute by minute",
                     "Pick a player to see when he plays. Tap a minute to see who else could be there. The stronger the colour, "
                     "the more often he is on the court at that moment.", kicker="Try it"))
    body.append('<section class="rotation" id="rotation" data-reveal>\n  <div class="rot-top"><div class="chips" id="rotation-chips"></div>\n'
                '  <div class="info" id="rotation-info"></div></div>\n  <div class="qscroll" id="rotation-grid"></div>\n</section>\n')
    body += [part(2, *t["three"]), scrolly(t["three_steps"], [
        figure("teamshots", f"Every {name} shot", f"{t['competitions']}, {all_games} games. Basket at the top.",
               legend(("teal", "made"), ("ring", "missed")) + '<div class="courtbox zoom" data-chart="teamshots"></div>\n      <p class="zoomnote" id="zoomnote"></p>',
               wide=True),
        figure("zones", "Five zones", f"Bar = share of the shots. Number = percentage made, with the rank in the {league} ({t['teams']} teams).",
               rows("zones", 150)),
        figure("offense", f"How {name} ends its possessions",
               f"Bar = share of the possessions. Number = points per possession, with the rank in the {league}.", rows("offense", 150)),
        figure("clock", "When the shot comes", "Share of the plays by seconds into the possession, and points per play (league average in brackets).",
               legend(("white", name), ("violet", f"{league} average")) + rows("clock", 70)),
        figure("turnovers", "Turnovers, game by game", f"{league}, {games} games. Gold line = {t['league_turnovers']} a game, the league average.",
               '<div class="results" data-chart="turnovers"></div>'),
        figure("assists", "Favourite connections",
               "Most frequent passer and scorer pairs, number of assists. Under each pair: how the pass and the basket are connected "
               f"(the three most frequent ways), and the kind of shot when one prevails. {all_games} games.", '<div class="pairs" data-chart="assists"></div>', wide=True),
    ])]
    body.append(part(3, "Six players to know", "They take most of the shots. For each one: where he shoots from, the play he uses most and "
                     "the one that pays most, what he does best, and where his numbers drop."))
    body.append('<div class="legend keyline"><span><i class="sw teal"></i>made</span><span><i class="sw ring"></i>missed</span></div>\n'
                '<div id="players"></div>\n<details class="nextsix">\n  <summary>The next six players<small>The rest of the rotation, by minutes played. '
                'Open to see their cards.</small></summary>\n  <div id="players-next"></div>\n</details>\n')
    pnr = [figure(f"pnr-{i}", title, PNR_SUB.format(games=all_games), rows(f"pnr-{i}", 160)) for i, title in enumerate(t["pnr_titles"])]
    body += [part(4, *t["five"]), scrolly(t["five_steps"], pnr + [
        figure("drives", "Left or right", f"Direction of the drives, {all_games} games, players with 15 drives or more. The darker side is the one he prefers.",
               rows("drives", 120)),
        figure("onoff", "The team with him, minus the team without him",
               f"Points per 100 possessions, scored minus allowed. Players with 100 minutes or more, {all_games} games.", rows("onoff", 120, cls="rows onoff")),
    ])]
    body += [part(5, *t["six"]), scrolly(t["six_steps"], [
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

PAGES = {"2026-12-09": LIETKABELIS, "2026-12-12": NAPOLI}


def main() -> None:
    """Write the story page of every game in ``PAGES``, with an empty data block."""
    for day, texts in PAGES.items():
        target = ROOT / "weekly" / "games" / day / "story.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page(texts), encoding="utf-8")


if __name__ == "__main__":
    main()
