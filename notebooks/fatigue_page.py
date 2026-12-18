"""The fatigue page (docs/fatigue/): time on court against production, per player and per pair.

The numbers come from ``data/fatigue/fatigue.json``, written by the smart-advisor repo
(``python -m smart_advisor.fatigue``). The page draws them in the browser: a dropdown picks the
player or the pair, checkboxes pick the variables.
"""
from __future__ import annotations

import json
from pathlib import Path

DATA_FILE = Path("fatigue") / "fatigue.json"
TITLE = "Fatigue"

TEMPLATE = """
<style>
  .fq-controls { display:flex; flex-wrap:wrap; gap:10px 22px; align-items:end; margin:1rem 0 .6rem; }
  .fq-controls label, .fq-kind { display:flex; flex-direction:column; gap:3px; font-size:.82rem; color:var(--muted); }
  .fq-controls select { font:inherit; font-size:.95rem; padding:5px 8px; border:1px solid var(--line); border-radius:6px;
                        background:var(--paper); color:var(--ink); min-width:13rem; }
  .fq-kind span { display:flex; gap:0; }
  .fq-kind button, .fq-vars button { font:inherit; font-size:.9rem; padding:5px 14px; border:1px solid var(--line);
                        background:var(--paper); color:var(--ink); cursor:pointer; }
  .fq-kind button:first-child { border-radius:6px 0 0 6px; } .fq-kind button:last-child { border-radius:0 6px 6px 0; border-left:0; }
  .fq-kind button[aria-pressed="true"] { background:var(--tint); border-color:var(--gold); font-weight:600; }
  .fq-vars { border:1px solid var(--line); border-radius:8px; padding:8px 12px 10px; margin:.4rem 0 1rem; display:flex;
             flex-wrap:wrap; gap:6px 16px; align-items:center; }
  .fq-vars legend { font-size:.82rem; color:var(--muted); padding:0 6px; }
  .fq-vars label { font-size:.9rem; white-space:nowrap; cursor:pointer; }
  .fq-vars button { border-radius:6px; padding:2px 10px; font-size:.8rem; }
  .fq-facts { color:var(--muted); font-size:.9rem; margin:.2rem 0 .8rem; }
  .fq-grid { display:grid; grid-template-columns:repeat(auto-fill, minmax(290px, 1fr)); gap:14px; }
  .fq-grid svg { width:100%; height:auto; display:block; border:1px solid var(--line); border-radius:8px; background:#fff; }
  .fq-grid text { font:11px system-ui, -apple-system, "Segoe UI", sans-serif; fill:#666666; }
  .fq-grid .fq-title { font-size:13px; font-weight:700; fill:#191919; }
  .fq-grid .fq-note { fill:#191919; }
  .fq-empty { color:var(--muted); font-style:italic; }
  .doc table.fq-table { font-size:.88rem; }
  .doc table.fq-table td, .doc table.fq-table th { text-align:center; vertical-align:middle; white-space:nowrap; }
  .doc table.fq-table td:first-child, .doc table.fq-table th:first-child { text-align:left; }
  table.fq-table tr { cursor:pointer; } table.fq-table tr.fq-on td { background:var(--flag); font-weight:600; }
  table.fq-table td.fq-weak { background:#f9dede; } table.fq-table td.fq-strong { background:#ee9b9b; }
  .fq-key { display:inline-block; width:.9em; height:.9em; border-radius:2px; vertical-align:-1px; margin:0 3px 0 8px; }
</style>
<div class="doc">
<h1>Fatigue: time on court against production</h1>
<p>Does a player, or a pair of players, do worse the longer it stays on court? <span id="fq-lead"></span></p>
<div class="fq-controls">
  <div class="fq-kind">Show<span><button type="button" data-kind="player">Players</button><button type="button" data-kind="pair">Pairs</button></span></div>
  <label><span id="fq-subject-label">Player</span><select id="fq-subject"></select></label>
  <label id="fq-clock-wrap">Clock<select id="fq-clock"></select></label>
</div>
<fieldset class="fq-vars" id="fq-vars"><legend>Variables</legend></fieldset>
<p class="fq-facts" id="fq-facts"></p>
<div class="fq-grid" id="fq-grid"></div>
<h2>Worse from which minute</h2>
<p id="fq-table-note"></p>
<table class="fq-table" id="fq-table"></table>
<details><summary>How to read this page</summary>
<ul>
<li><strong>Clocks.</strong> <em>Minutes since he came on</em> restarts every time the player comes on and at every period break, so it
never passes 10. <em>Minutes played so far in the game</em> adds up all his shifts. For a pair the clock is the time since both are
on court together; it restarts when either one leaves and at every period break.</li>
<li><strong>Curves.</strong> Each point is a 2-minute window (5 minutes on the game clock) that moves one minute at a time, so
neighbouring points share data. Rates are per minute on court; eFG% is per shot. The shaded band is where the value falls in
90% of 2,000 resamples of whole shifts: a wide band means little data. A point is hidden when it has less than 20 minutes on
court (10 shots for eFG%) behind it. The dashed line is the average over all his minutes.</li>
<li><strong>Worse from.</strong> For every minute from 2 on, what happens after it is compared with what happens before it. The
red line is the minute where the drop is clearest, drawn only when it is at least 2 standard errors and both sides have 30
minutes on court (15 shots for eFG%). A solid line holds even after counting that several minutes were tried; a dashed one is
weaker. The red band is where that minute lands in 80% of the resamples.</li>
<li><strong>Pairs.</strong> Individual numbers (shots, points, lost balls, val...) are the two players added together; team and
opponent points are the ones scored while both are on court.</li>
<li><strong>Caution.</strong> Samples are small and many minutes and variables are tested, so a few red lines appear by chance.
A coach also keeps a player on longer when he is playing well, which makes long stretches look better than they are.</li>
</ul></details>
</div>
<script type="application/json" id="fq-data">__DATA__</script>
<script>
(function () {
  "use strict";
  var DATA = JSON.parse(document.getElementById("fq-data").textContent);
  var KEY = "fq-state", SCAN_Z = 2.45, NS = "http://www.w3.org/2000/svg";
  var W = 340, H = 214, LEFT = 42, RIGHT = 12, TOP = 44, BOTTOM = 30;
  var BLUE = "#257de0", WORSE = "#dc3c3d", MUTED = "#666666", GRID = "#e6e6e6";
  var KIND_CLOCKS = {player: ["shift", "game"], pair: ["together"]};
  var byKind = {player: [], pair: []};
  DATA.subjects.forEach(function (s) { byKind[s.kind].push(s); });
  var state = {kind: "player", subject: {}, clock: "shift", metrics: DATA.metrics.map(function (m) { return m.key; })};
  try { Object.assign(state, JSON.parse(localStorage.getItem(KEY) || "{}")); } catch (e) { console.warn("fatigue: saved choices ignored", e); }
  var $ = function (id) { return document.getElementById(id); };

  function el(name, attrs, text) {
    var node = document.createElementNS(NS, name);
    Object.keys(attrs || {}).forEach(function (k) { node.setAttribute(k, attrs[k]); });
    if (text !== undefined) node.textContent = text;
    return node;
  }
  function fmt(v) { var a = Math.abs(v); return v.toFixed(a >= 10 ? 0 : a >= 1 ? 1 : 2); }
  function current() {
    var list = byKind[state.kind];
    return list.find(function (s) { return s.id === state.subject[state.kind]; }) || list[0];
  }
  function clockKey() { return KIND_CLOCKS[state.kind].indexOf(state.clock) >= 0 ? state.clock : KIND_CLOCKS[state.kind][0]; }
  function ticks(lo, hi) {
    var raw = (hi - lo) / 3, pow = Math.pow(10, Math.floor(Math.log10(raw))), step = [1, 2, 5, 10].map(function (m) { return m * pow; })
      .find(function (s) { return s >= raw; }), out = [];
    for (var v = Math.ceil(lo / step) * step; v <= hi + step * 1e-9; v += step) out.push(v);
    return out;
  }

  function chart(metric, data, clock) {
    var m = data.metrics[metric.key], svg = el("svg", {viewBox: "0 0 " + W + " " + H, role: "img", "aria-label": metric.label});
    var known = m.curve.map(function (v, i) { return v === null ? null : i; }).filter(function (i) { return i !== null; });
    svg.appendChild(el("text", {x: 12, y: 19, "class": "fq-title"}, metric.label));
    var trend = m.trend_z === null ? "" : " \\u00b7 trend " + (m.trend >= 0 ? "+" : "\\u2212") + fmt(Math.abs(m.trend)) + " per min (z " + m.trend_z.toFixed(1) + ")";
    svg.appendChild(el("text", {x: 12, y: 34}, (m.overall === null ? "no data" : "average " + fmt(m.overall)) + trend));
    if (!known.length) { svg.appendChild(el("text", {x: W / 2, y: H / 2 + 14, "text-anchor": "middle"}, "too little time on court")); return svg; }
    var values = known.reduce(function (all, i) { return all.concat(m.curve[i], m.lo[i], m.hi[i]); }, [m.overall]);
    var lo = Math.min.apply(null, values), hi = Math.max.apply(null, values), pad = (hi - lo || Math.abs(hi) || 1) * 0.08;
    lo -= pad; hi += pad;
    var xMax = clock.open ? clock.centers[clock.centers.length - 1] + clock.centers[0] : clock.last;
    var x = function (v) { return LEFT + v / xMax * (W - LEFT - RIGHT); };
    var y = function (v) { return H - BOTTOM - (v - lo) / (hi - lo) * (H - TOP - BOTTOM); };
    ticks(lo, hi).forEach(function (t) {
      svg.appendChild(el("line", {x1: LEFT, x2: W - RIGHT, y1: y(t), y2: y(t), stroke: GRID}));
      svg.appendChild(el("text", {x: LEFT - 6, y: y(t) + 4, "text-anchor": "end"}, fmt(t)));
    });
    for (var t = 0; t <= xMax; t += clock.open ? 5 : 2) svg.appendChild(el("text", {x: x(t), y: H - BOTTOM + 15, "text-anchor": "middle"}, t + "'"));
    if (m.worse) {
      var w = m.worse, strong = w.z >= SCAN_Z, right = w.minute > xMax / 2;
      svg.appendChild(el("rect", {x: x(w.lo), width: Math.max(x(w.hi) - x(w.lo), 1), y: TOP, height: H - TOP - BOTTOM, fill: WORSE, opacity: 0.1}));
      var line = el("line", {x1: x(w.minute), x2: x(w.minute), y1: TOP, y2: H - BOTTOM, stroke: WORSE, "stroke-width": strong ? 2 : 1.5});
      if (!strong) line.setAttribute("stroke-dasharray", "5 3");
      svg.appendChild(line);
      svg.appendChild(el("text", {x: x(w.minute) + (right ? -5 : 5), y: TOP + 11, "text-anchor": right ? "end" : "start", "class": "fq-note"},
        "worse from " + w.minute + "' (" + (w.lo === w.hi ? w.lo : w.lo + "\\u2013" + w.hi) + ")"));
    }
    svg.appendChild(el("line", {x1: LEFT, x2: W - RIGHT, y1: y(m.overall), y2: y(m.overall), stroke: MUTED, "stroke-dasharray": "2 3"}));
    var runs = known.reduce(function (all, i) { if (all.length && all[all.length - 1].slice(-1)[0] === i - 1) all[all.length - 1].push(i); else all.push([i]); return all; }, []);
    runs.forEach(function (run) {
      var at = function (series) { return function (i) { return x(clock.centers[i]).toFixed(1) + "," + y(series[i]).toFixed(1); }; };
      svg.appendChild(el("polygon", {points: run.map(at(m.hi)).concat(run.slice().reverse().map(at(m.lo))).join(" "), fill: BLUE, opacity: 0.14}));
      svg.appendChild(el("polyline", {points: run.map(at(m.curve)).join(" "), fill: "none", stroke: BLUE, "stroke-width": 2, "stroke-linejoin": "round"}));
    });
    known.forEach(function (i) {
      var dot = el("circle", {cx: x(clock.centers[i]), cy: y(m.curve[i]), r: 4, fill: BLUE, stroke: "#fff", "stroke-width": 1.5});
      dot.appendChild(el("title", {}, "minutes " + clock.labels[i] + ": " + fmt(m.curve[i]) + " (" + fmt(m.lo[i]) + " to " + fmt(m.hi[i]) + "), "
        + (metric.key === "efg" ? data.n_fga[i] + " shots" : Math.round(data.expo_min[i]) + " min on court")));
      svg.appendChild(dot);
    });
    return svg;
  }

  function table(clock) {
    var metrics = DATA.metrics.filter(function (m) { return m.bad && state.metrics.indexOf(m.key) >= 0; }), chosen = current();
    var head = "<tr><th>" + (state.kind === "pair" ? "Pair" : "Player") + "</th><th>Min</th><th>" + (state.kind === "pair" ? "Stretches" : "Shifts")
      + "</th><th>6'+</th>" + metrics.map(function (m) { return "<th>" + m.label.replace(" per min", "") + "</th>"; }).join("") + "</tr>";
    $("fq-table").innerHTML = head + byKind[state.kind].map(function (s) {
      var cells = metrics.map(function (m) {
        var w = s.clocks[clock].metrics[m.key].worse;
        return w ? '<td class="' + (w.z >= SCAN_Z ? "fq-strong" : "fq-weak") + '" title="z ' + w.z.toFixed(1) + ", range " + w.lo + "-" + w.hi + '">' + w.minute + "'</td>" : "<td></td>";
      }).join("");
      return '<tr data-id="' + s.id + '"' + (s === chosen ? ' class="fq-on"' : "") + "><td>" + s.name + "</td><td>" + s.minutes + "</td><td>" + s.shifts
        + "</td><td>" + s.shifts_6plus + "</td>" + cells + "</tr>";
    }).join("");
    $("fq-table-note").innerHTML = "The minute from which each ticked variable gets significantly worse, on the clock <em>" + DATA.clocks[clock].title.toLowerCase()
      + '</em>. Empty: no clear drop. <span class="fq-key" style="background:#ee9b9b"></span>clear <span class="fq-key" style="background:#f9dede"></span>weaker. Click a row to see its curves.';
  }

  function render() {
    var subject = current(), key = clockKey(), clock = DATA.clocks[key], pair = state.kind === "pair";
    document.querySelectorAll(".fq-kind button").forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.kind === state.kind)); });
    $("fq-subject-label").textContent = pair ? "Pair" : "Player";
    $("fq-subject").innerHTML = byKind[state.kind].map(function (s) {
      return '<option value="' + s.id + '"' + (s === subject ? " selected" : "") + ">" + s.name + " (" + s.minutes + " min)</option>";
    }).join("");
    $("fq-clock-wrap").hidden = pair;
    $("fq-clock").innerHTML = KIND_CLOCKS[state.kind].map(function (k) {
      return '<option value="' + k + '"' + (k === key ? " selected" : "") + ">" + DATA.clocks[k].title + "</option>";
    }).join("");
    $("fq-facts").textContent = subject.name + ": " + subject.minutes + " minutes " + (pair ? "together in " + subject.shifts + " stretches" : "in " + subject.shifts + " shifts")
      + ", " + subject.shifts_6plus + " of them of 6 minutes or more. Clock: " + clock.title.toLowerCase() + ".";
    var grid = $("fq-grid"), shown = DATA.metrics.filter(function (m) { return state.metrics.indexOf(m.key) >= 0; });
    grid.textContent = "";
    shown.forEach(function (m) { grid.appendChild(chart(m, subject.clocks[key], clock)); });
    if (!shown.length) grid.innerHTML = '<p class="fq-empty">Tick at least one variable.</p>';
    table(key);
    try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) { console.warn("fatigue: choices not saved", e); }
  }

  $("fq-lead").textContent = DATA.games + " games (LBA and EuroCup) through " + new Date(DATA.through + "T12:00:00").toLocaleDateString("en-GB", {day: "numeric", month: "long", year: "numeric"}) + ".";
  var vars = $("fq-vars");
  DATA.metrics.forEach(function (m) {
    var label = document.createElement("label"), box = document.createElement("input");
    box.type = "checkbox"; box.value = m.key; box.checked = state.metrics.indexOf(m.key) >= 0;
    label.appendChild(box); label.appendChild(document.createTextNode(" " + m.label)); vars.appendChild(label);
  });
  [["All", true], ["None", false]].forEach(function (choice) {
    var button = document.createElement("button");
    button.type = "button"; button.textContent = choice[0];
    button.addEventListener("click", function () {
      vars.querySelectorAll("input").forEach(function (box) { box.checked = choice[1]; });
      vars.dispatchEvent(new Event("change"));
    });
    vars.appendChild(button);
  });
  vars.addEventListener("change", function () {
    state.metrics = Array.prototype.filter.call(vars.querySelectorAll("input"), function (box) { return box.checked; }).map(function (box) { return box.value; });
    render();
  });
  document.querySelectorAll(".fq-kind button").forEach(function (b) { b.addEventListener("click", function () { state.kind = b.dataset.kind; render(); }); });
  $("fq-subject").addEventListener("change", function (e) { state.subject[state.kind] = e.target.value; render(); });
  $("fq-clock").addEventListener("change", function (e) { state.clock = e.target.value; render(); });
  $("fq-table").addEventListener("click", function (e) {
    var row = e.target.closest("tr[data-id]");
    if (row) { state.subject[state.kind] = row.dataset.id; render(); $("fq-subject").scrollIntoView({behavior: "smooth", block: "center"}); }
  });
  render();
})();
</script>
"""


def page_html(data_dir: Path) -> str | None:
    """Return the body of the fatigue page, or None while there is no data file.

    Args:
        data_dir: The repository's ``data`` folder.

    Returns:
        HTML with the numbers embedded as JSON and the script that draws them.

    Raises:
        json.JSONDecodeError: If the data file is not valid JSON.
    """
    path = data_dir / DATA_FILE
    if not path.exists():
        return None
    data = json.dumps(json.loads(path.read_text(encoding="utf-8")), separators=(",", ":"))
    return TEMPLATE.replace("__DATA__", data.replace("</", "<\\/"))
