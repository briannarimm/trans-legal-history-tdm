#!/usr/bin/env python3
"""Build the three self-contained embed pages from results.json (made by analyze.py).

Usage: python3 build_embeds.py RESULTS_JSON OUT_DIR
The pages hold counts and codes only. No article text.
"""
import json, sys

res = json.load(open(sys.argv[1]))
out = sys.argv[2]

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lato:wght@400;700&display=swap">
<style>
  :root {
    --paper: #fffdf8; --fg: #15181d; --muted: #5d6670; --border: rgba(21, 24, 29, .10);
    --blue: #365f86; --pink: #94475f; --focus: #4a5fc9; --track: rgba(21, 24, 29, .06);
    --grey: #b9bec4;
  }
  * { box-sizing: border-box; }
  html, body { height: 100%%; margin: 0; }
  body {
    display: flex; flex-direction: column; gap: clamp(.2rem, 1.4vh, .8rem);
    padding: clamp(.4rem, 2.6vh, 1.5rem) clamp(.6rem, 3vw, 2rem);
    background: var(--paper); color: var(--fg); overflow: hidden;
    font: 400 clamp(.68rem, 4.2vh, 1.05rem)/1.3 Lato, system-ui, -apple-system, "Segoe UI", sans-serif;
  }
  h1 { margin: 0; font-size: 1.05em; font-weight: 700; line-height: 1.25; }
  .control { display: flex; align-items: center; gap: .5rem; flex-wrap: nowrap; }
  .control label { flex: none; color: var(--muted); font-size: .85em; }
  .control select, .control input { min-width: 0; min-height: 24px; font: inherit; font-size: .85em; color: var(--fg); }
  .control select { flex: 1; background: var(--paper); border: 1px solid var(--border); border-radius: 6px; padding: 0 .3rem; }
  .control input[type=range] { flex: 1; accent-color: var(--blue); }
  .control output { flex: none; min-width: 3.6em; text-align: right; font-weight: 700; font-variant-numeric: tabular-nums; }
  .summary { margin: 0; color: var(--fg); font-size: .85em; }
  .source { margin: 0; color: var(--muted); font-size: .68em; line-height: 1.25; }
  .a { color: var(--blue); font-weight: 700; } .b { color: var(--pink); font-weight: 700; }
  :focus-visible { outline: 2px solid var(--focus); outline-offset: 2px; border-radius: 4px; }
  @media (prefers-reduced-motion: reduce) { * { transition: none !important; animation: none !important; } }
  .cav { display: none; color: var(--muted); font-size: .68em; margin: 0; line-height: 1.1; }
  @media (max-height: 260px) { .source { display: none; } .tall { display: none !important; } .cav { display: block; } }
%(css)s
</style>
</head>
<body>
"""

LABEL_NAMES = {
    "sex_change": "sex change", "transvestite": "transvestite", "transsexual": "transsexual",
    "transgender": "transgender", "transgendered": "transgendered", "gender_identity": "gender identity",
    "trans_noun": "trans woman / trans man", "nonbinary": "nonbinary", "cisgender": "cisgender",
    "gender_affirming_care": "gender-affirming care", "biological_sex": "biological sex / biological male",
    "bathroom_bill": "bathroom bill", "gender_ideology": "gender ideology", "gender_dysphoria": "gender dysphoria",
}
FRAME_NAMES = {"CIV": "Civil rights", "SPE": "Curiosity or celebrity", "CRI": "Crime or deviance",
               "MED": "Medical", "MOR": "Morality or religion", "CHI": "Risk to children",
               "SPO": "Fairness in sport", "PRI": "Privacy in spaces", "LEG": "Technical legal"}
SHORT = {"E01": "Jorgensen story", "E02": "Anonymous v. Weiner", "E03": "Corbett v. Corbett", "E04": "Minneapolis ordinance",
         "E05": "M.T. v. J.T.", "E06": "Richards v. USTA", "E07": "Ulane v. Eastern Airlines", "E08": "Price Waterhouse v. Hopkins",
         "E09": "Minnesota Human Rights Act", "E10": "Farmer v. Brennan", "E11": "Littleton v. Prange", "E12": "Estate of Gardiner",
         "E13": "Smith v. City of Salem", "E14": "Macy v. Holder", "E15": "DSM-5", "E16": "North Carolina HB2",
         "E17": "Title IX Dear Colleague letter", "E18": "Military ban announcement", "E19": "Idaho HB 500", "E20": "Bostock v. Clayton County",
         "E21": "Arkansas HB 1570", "E22": "Missouri SB 49 and SB 39", "E23": "Executive Order 14168", "E24": "United States v. Skrmetti",
         "E25": "West Virginia v. B.P.J."}

# ---------------------------------------------------------------- labels
MIN_N = 30
years = [r for r in res["label_by_year"] if r["n_any_core"] >= MIN_N and r["year"] >= 1968]
ldata = {"years": [r["year"] for r in years], "n": [r["n_any_core"] for r in years],
         "labels": {k: [r[k] for r in years] for k in LABEL_NAMES},
         "names": LABEL_NAMES,
         "events": [{"y": int(e["date"][:4]), "t": SHORT[e["event_id"]]} for e in res["events"]]}

labels_css = """
  .chart { flex: 1; min-height: 0; width: 100%; }
  svg { display: block; width: 100%; height: 100%; overflow: visible; }
  .grid { stroke: var(--border); stroke-width: 1; }
  .ax { fill: var(--muted); font-size: 10px; }
  .bg { fill: none; stroke: var(--grey); stroke-width: 1; opacity: .55; }
  .la { fill: none; stroke: var(--blue); stroke-width: 2.4; stroke-linejoin: round; stroke-linecap: round; }
  .lb { fill: none; stroke: var(--pink); stroke-width: 2.4; stroke-linejoin: round; stroke-linecap: round; }
  .ev { stroke: var(--muted); stroke-width: 1; }
  .cur { stroke: var(--fg); stroke-width: 1; stroke-dasharray: 2 3; }
  .controls { display: flex; gap: .6rem; }
  .controls .control { flex: 1; min-width: 0; }
"""
labels_body = """  <h1>Which word did the press use? Two labels, 1968 to 2026</h1>
  <div class="controls">
    <div class="control"><label for="la" class="a">Label A</label><select id="la"></select></div>
    <div class="control"><label for="lb" class="b">Label B</label><select id="lb"></select></div>
  </div>
  <div class="control tall"><label for="yr">Year</label><input id="yr" type="range" step="1"><output for="yr" id="yr-out"></output></div>
  <div class="chart"><svg id="svg" role="img" aria-labelledby="summary" preserveAspectRatio="none"></svg></div>
  <p class="summary" id="summary" aria-live="polite"></p>
  <p class="summary tall" id="yearline" aria-live="polite"></p>
  <p class="source">Share of documents that use the label, among documents with one or more labels. Exact string matches in 95,394 documents on trans people and law (ProQuest TDM Studio, dataset legal-core-voices). Grey lines: the other labels. Ticks at the bottom: legal events. Years with fewer than 30 documents are not shown.</p>
<script>
  // Counts only. No article text. No network requests, no storage.
  const D = __DATA__;
  const NS = 'http://www.w3.org/2000/svg';
  const svg = document.getElementById('svg'), la = document.getElementById('la'), lb = document.getElementById('lb'), yr = document.getElementById('yr');
  const keys = Object.keys(D.names);
  for (const sel of [la, lb]) for (const k of keys) { const o = document.createElement('option'); o.value = k; o.textContent = '\\u201c' + D.names[k] + '\\u201d'; sel.appendChild(o); }
  la.value = 'transsexual'; lb.value = 'transgender';
  const Y0 = D.years[0], Y1 = D.years[D.years.length - 1];
  yr.min = Y0; yr.max = Y1; yr.value = 2003;
  const share = (k, i) => 100 * D.labels[k][i] / D.n[i];
  const fmt = (v) => v.toFixed(1) + '%';
  function el(tag, attrs, text) { const e = document.createElementNS(NS, tag); for (const a in attrs) e.setAttribute(a, attrs[a]); if (text != null) e.textContent = text; return e; }

  function draw() {
    const box = svg.getBoundingClientRect(), W = Math.max(120, box.width), H = Math.max(40, box.height);
    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H); svg.setAttribute('preserveAspectRatio', 'none');
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    const L = 30, R = 6, T = 4, B = 14, x = (y) => L + (W - L - R) * (y - Y0) / (Y1 - Y0), yv = (v) => T + (H - T - B) * (1 - v / 100);
    for (const g of [0, 50, 100]) { svg.appendChild(el('line', { class: 'grid', x1: L, x2: W - R, y1: yv(g), y2: yv(g) })); svg.appendChild(el('text', { class: 'ax', x: L - 4, y: yv(g) + 3, 'text-anchor': 'end' }, g + '%')); }
    for (const t of [1970, 1980, 1990, 2000, 2010, 2020]) svg.appendChild(el('text', { class: 'ax', x: x(t), y: H - 2, 'text-anchor': 'middle' }, t));
    for (const e of D.events) if (e.y >= Y0) { const l = el('line', { class: 'ev', x1: x(e.y), x2: x(e.y), y1: yv(0), y2: yv(0) - 5 }); l.appendChild(el('title', {}, e.y + ': ' + e.t)); svg.appendChild(l); }
    const path = (k) => D.years.map((y, i) => (i ? 'L' : 'M') + x(y).toFixed(1) + ' ' + yv(share(k, i)).toFixed(1)).join('');
    for (const k of keys) if (k !== la.value && k !== lb.value) svg.appendChild(el('path', { class: 'bg', d: path(k) }));
    svg.appendChild(el('path', { class: 'lb', d: path(lb.value) }));
    svg.appendChild(el('path', { class: 'la', d: path(la.value) }));
    const cy = Number(yr.value);
    if (getComputedStyle(yr.parentElement).display !== 'none') svg.appendChild(el('line', { class: 'cur', x1: x(cy), x2: x(cy), y1: T, y2: yv(0) }));
  }
  function peak(k) { let b = 0; D.years.forEach((y, i) => { if (share(k, i) > share(k, b)) b = i; }); return b; }
  function update() {
    const a = la.value, b = lb.value, pa = peak(a), pb = peak(b);
    let cross = null;  // first year after which B stays above A to the end
    for (let i = D.years.length - 1; i >= 0; i--) { if (share(b, i) > share(a, i)) cross = D.years[i]; else break; }
    const q = (k) => '\\u201c' + D.names[k] + '\\u201d';
    let s = '<span class="a">' + q(a) + '</span> peaks at ' + fmt(share(a, pa)) + ' in ' + D.years[pa] + ' (n = ' + D.n[pa].toLocaleString('en-US') + '). <span class="b">' + q(b) + '</span> peaks at ' + fmt(share(b, pb)) + ' in ' + D.years[pb] + ' (n = ' + D.n[pb].toLocaleString('en-US') + ').';
    if (a !== b && cross !== null && cross > Y0) s += ' From ' + cross + ', B stays above A.';
    document.getElementById('summary').innerHTML = s;
    const cy = Number(yr.value), i = D.years.indexOf(cy);
    document.getElementById('yr-out').textContent = cy;
    const evs = D.events.filter((e) => e.y === cy).map((e) => e.t);
    document.getElementById('yearline').textContent = i < 0 ? cy + ': fewer than 30 documents.' :
      cy + ': ' + q(a) + ' ' + fmt(share(a, i)) + ', ' + q(b) + ' ' + fmt(share(b, i)) + ', n = ' + D.n[i].toLocaleString('en-US') + '.' + (evs.length ? ' Legal events: ' + evs.join('; ') + '.' : '');
    draw();
  }
  la.addEventListener('change', update); lb.addEventListener('change', update); yr.addEventListener('input', update);
  window.addEventListener('resize', draw);
  update();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(draw);
</script>
</body>
</html>
"""

# ---------------------------------------------------------------- frames
fr = [r for r in res["frame_by_decade"]]
fdata = {"decades": [r["decade"] for r in fr], "n": [r["n"] for r in fr],
         "counts": {k: [r[k + "_n"] for r in fr] for k in FRAME_NAMES}, "names": FRAME_NAMES}
frames_css = """
  .bars { flex: 1; min-height: 0; display: flex; flex-direction: column; justify-content: space-evenly; margin: 0; padding: 0; list-style: none; }
  .bar { display: grid; grid-template-columns: 10.5em minmax(0, 1fr) 7.2em; align-items: center; gap: .5rem; font-size: .82em; line-height: 1.1; }
  .track { height: clamp(.3rem, 3.2vh, 1rem); border-radius: 6px; background: var(--track); overflow: hidden; }
  .fill { display: block; height: 100%; border-radius: 6px; background: var(--grey); transition: width .25s ease-out; }
  .bar.civ .fill { background: var(--blue); } .bar.spe .fill { background: var(--pink); }
  .value { font-weight: 700; font-variant-numeric: tabular-nums; text-align: right; white-space: nowrap; }
  .value small { font-weight: 400; color: var(--muted); }
  @media (max-height: 260px) { .bar.minor { display: none; } .bar { grid-template-columns: 9.5em minmax(0, 1fr) 6.6em; } }
"""
frames_body = """  <h1>What kind of story is it? The frame of each decade</h1>
  <p class="cav">Machine coding data. Not human-reviewed.</p>
  <div class="control">
    <label for="dec">Decade</label>
    <input id="dec" type="range" min="0" step="1">
    <output for="dec" id="dec-out"></output>
  </div>
  <ul class="bars" id="bars" aria-label="Share of each frame in the selected decade"></ul>
  <p class="summary" id="summary" aria-live="polite"></p>
  <p class="source">Machine coding data. Not human-reviewed. Main frame of each document, coded by gpt-4o-mini in the ProQuest TDM Studio Research Assistant (run R03). Documents that the model coded as relevant: 28,592 of 46,970 kept rows. The 1950s and 1960s have fewer than 35 documents each.</p>
<script>
  // Codes and counts only. No article text. No network requests, no storage.
  const D = __DATA__;
  const order = ['CIV', 'SPE', 'CRI', 'MED', 'MOR', 'CHI', 'SPO', 'PRI', 'LEG'];
  const dec = document.getElementById('dec'), bars = document.getElementById('bars');
  dec.max = D.decades.length - 1; dec.value = 2;
  bars.innerHTML = order.map((k) => '<li class="bar ' + (k === 'CIV' ? 'civ' : k === 'SPE' ? 'spe' : k === 'CRI' ? '' : 'minor') + '"><span class="label">' + D.names[k] + '</span><span class="track" aria-hidden="true"><span class="fill"></span></span><span class="value"></span></li>').join('');
  function update() {
    const i = Number(dec.value), n = D.n[i];
    document.getElementById('dec-out').textContent = D.decades[i];
    dec.setAttribute('aria-valuetext', D.decades[i]);
    [...bars.children].forEach((row, j) => {
      const c = D.counts[order[j]][i], p = 100 * c / n;
      row.querySelector('.fill').style.width = p + '%';
      row.querySelector('.value').innerHTML = p.toFixed(1) + '% <small>(' + c.toLocaleString('en-US') + ')</small>';
    });
    const civ = 100 * D.counts.CIV[i] / n, spe = 100 * D.counts.SPE[i] / n;
    document.getElementById('summary').textContent = 'In the ' + D.decades[i] + ', the model gave the civil-rights frame to ' + civ.toFixed(1) + '% of ' + n.toLocaleString('en-US') + ' relevant documents and the curiosity frame to ' + spe.toFixed(1) + '%.' + (n < 35 ? ' This decade has too few documents for a trend.' : '');
  }
  dec.addEventListener('input', update);
  update();
</script>
</body>
</html>
"""

# ---------------------------------------------------------------- events
ev = {e["event_id"]: e for e in res["events"]}
cp = {p["period_id"]: p for p in res["combined_periods"]}
TOP = list(LABEL_NAMES)


def label_change(before, after):
    """Largest changes in label share between the year before and the year after."""
    if not before or not after:
        return None
    rows = []
    for k in TOP:
        pb = 100 * before["counts"].get(k, 0) / before["n"]; pa = 100 * after["counts"].get(k, 0) / after["n"]
        rows.append((abs(pa - pb), k, round(pb, 1), round(pa, 1)))
    rows.sort(reverse=True)
    return {"yb": before["year"], "ya": after["year"], "nb": before["n"], "na": after["n"],
            "top": [{"k": LABEL_NAMES[k], "b": b, "a": a} for _, k, b, a in rows[:2]]}


def item(name, date_text, src, lab_before, lab_after, note=""):
    return {"name": name, "date": date_text, "nb": src["n_before"], "na": src["n_after"],
            "fb": src["frames_before"], "fa": src["frames_after"],
            "civ": [src["CIV_before"], src["CIV_after"], src["CIV_diff"]] + src["CIV_ci"],
            "spe": [src["SPE_before"], src["SPE_after"], src["SPE_diff"]] + src["SPE_ci"],
            "g": [src["G_before"], src["G_after"], src["G_diff"]] + src["G_ci"],
            "lab": label_change(lab_before, lab_after), "note": note}


EVENT_LIST = sys.argv[3].split(",") if len(sys.argv) > 3 else ["E06", "E11", "E13", "P2016", "E18", "P2020", "E22", "P2025", "E25"]
DATES = {"E06": "16 Aug 1977", "E11": "27 Oct 1999", "E13": "5 Aug 2004", "E18": "26 Jul 2017", "E22": "7 Jun 2023", "E25": "30 Jun 2026",
         "P2016": "23 Mar and 13 May 2016", "P2020": "30 Mar and 15 Jun 2020", "P2025": "20 Jan and 18 Jun 2025"}
PNAMES = {"P2016": "North Carolina HB2 and the Title IX letter", "P2020": "Idaho HB 500 and Bostock", "P2025": "Executive Order 14168 and Skrmetti"}
items = []
for i in EVENT_LIST:
    if i.startswith("P"):
        p = cp[i]; a, b = p["events"].split("+")
        items.append(item(PNAMES[i], DATES[i], p, ev[a]["labels"].get("before"), ev[b]["labels"].get("after"), "Two events with windows that overlap. Before: 180 days before the first. After: 180 days after the second."))
    else:
        e = ev[i]
        note = "" if e["after_window_complete"] else "The after window has 165 days. The data stops on 12 Dec 2026."
        items.append(item(SHORT[i], DATES[i], e, e["labels"].get("before"), e["labels"].get("after"), note))
edata = {"items": items, "names": FRAME_NAMES}
events_css = """
  .cols { flex: 1; min-height: 0; display: flex; flex-direction: column; justify-content: space-evenly; margin: 0; padding: 0; list-style: none; }
  .row { display: grid; grid-template-columns: 9.5em minmax(0, 1fr) 9.6em; align-items: center; gap: .5rem; font-size: .82em; line-height: 1.1; }
  .pair { display: flex; flex-direction: column; gap: 2px; }
  .track { height: clamp(.22rem, 2.3vh, .7rem); border-radius: 6px; background: var(--track); overflow: hidden; }
  .fill { display: block; height: 100%; border-radius: 6px; transition: width .25s ease-out; }
  .fill.b { background: var(--grey); } .fill.a { background: var(--blue); }
  .value { font-variant-numeric: tabular-nums; text-align: right; white-space: nowrap; }
  .value b { color: var(--blue); }
  .key { display: flex; gap: .9rem; font-size: .75em; color: var(--muted); margin: 0; }
  .key i { display: inline-block; width: .9em; height: .55em; border-radius: 3px; margin-right: .3em; }
  @media (max-height: 260px) { .key { display: none; } }
"""
events_body = """  <h1>Before and after a legal event: does the frame move?</h1>
  <p class="cav">Machine coding data. Not human-reviewed.</p>
  <div class="control">
    <label for="ev">Event</label>
    <select id="ev"></select>
  </div>
  <p class="key"><span><i style="background:var(--grey)"></i>180 days before</span><span><i style="background:var(--blue)"></i>180 days after</span></p>
  <ul class="cols" id="rows" aria-label="Share before and after the selected event"></ul>
  <p class="summary" id="summary" aria-live="polite"></p>
  <p class="summary tall" id="labels" aria-live="polite"></p>
  <p class="source">Machine coding data. Not human-reviewed. Frames and document types: gpt-4o-mini in the ProQuest TDM Studio Research Assistant (run R03). Interval: 95% bootstrap, 2,000 resamples. Labels: exact string matches, calendar year before against calendar year after. A change near a date does not prove that the event caused it.</p>
<script>
  // Codes and counts only. No article text. No network requests, no storage.
  const D = __DATA__;
  const sel = document.getElementById('ev'), rows = document.getElementById('rows');
  D.items.forEach((it, i) => { const o = document.createElement('option'); o.value = i; o.textContent = it.name + ' (' + it.date.slice(-4) + ')'; sel.appendChild(o); });
  const R = [['civ', 'Civil-rights frame'], ['spe', 'Curiosity frame'], ['g', 'Law or policy story']];
  rows.innerHTML = R.map((r) => '<li class="row"><span class="label">' + r[1] + '</span><span class="pair" aria-hidden="true"><span class="track"><span class="fill b"></span></span><span class="track"><span class="fill a"></span></span></span><span class="value"></span></li>').join('');
  const sign = (v) => (v > 0 ? '+' : v < 0 ? '\\u2212' : '') + Math.abs(v).toFixed(1);
  function update() {
    const it = D.items[Number(sel.value)];
    [...rows.children].forEach((row, j) => {
      const v = it[R[j][0]];
      row.querySelector('.fill.b').style.width = v[0] + '%'; row.querySelector('.fill.a').style.width = v[1] + '%';
      row.querySelector('.value').innerHTML = v[0].toFixed(1) + '% to <b>' + v[1].toFixed(1) + '%</b>';
    });
    const c = it.civ, clear = (c[3] > 0 || c[4] < 0);
    document.getElementById('summary').textContent = it.name + ', ' + it.date + '. Civil-rights frame: ' + sign(c[2]) + ' points (95% interval ' + sign(c[3]) + ' to ' + sign(c[4]) + '). ' + (clear ? 'The interval does not include zero.' : 'The interval includes zero: no clear change.') + ' n = ' + it.nb.toLocaleString('en-US') + ' before, ' + it.na.toLocaleString('en-US') + ' after.' + (it.note ? ' ' + it.note : '');
    const l = it.lab;
    document.getElementById('labels').textContent = l ? 'Labels, ' + l.yb + ' against ' + l.ya + ': ' + l.top.map((t) => '\\u201c' + t.k + '\\u201d ' + t.b.toFixed(1) + '% to ' + t.a.toFixed(1) + '%').join('; ') + '.' : 'Labels: no full calendar year after this event yet.';
  }
  sel.addEventListener('change', update);
  update();
</script>
</body>
</html>
"""

for name, title, css, body, data in (
        ("labels", "Label shares in press coverage of trans people and law, 1968 to 2026", labels_css, labels_body, ldata),
        ("frames", "Frame of press coverage of trans people and law, by decade", frames_css, frames_body, fdata),
        ("events", "Press coverage before and after legal events", events_css, events_body, edata)):
    html = HEAD % {"title": title, "css": css} + body.replace("__DATA__", json.dumps(data, separators=(",", ":")))
    open(f"{out}/{name}.html", "w").write(html)
    print(name, len(html))
