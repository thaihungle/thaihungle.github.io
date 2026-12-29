---
title: "First-Author Ranking: ICLR, ICML and NeurIPS"
permalink: /first-author-ranking/
author_profile: true
---

{% include base_path %}
{% assign s = site.data.first_author_ranking %}

ICLR, ICML and NeurIPS are the three main machine learning conferences. This page ranks researchers by how many accepted main-track papers they wrote as first author at these conferences, from {{ s.first_year }} to {{ s.last_year }}. Use the filters to rank within a country, an institution, a conference or a period.

<style>
  .fa { --accent: #ee5f5b; --c-iclr: #ee5f5b; --c-icml: #83342f; --c-nips: #b8862b; --hairline: rgba(127,127,127,.28); --soft: rgba(127,127,127,.07); margin: 1em 0 2em; }
  .fa-kpis { display: grid; grid-template-columns: repeat(4, 1fr); gap: .75em; margin-bottom: 1.25em; }
  @media (max-width: 700px) { .fa-kpis { grid-template-columns: repeat(2, 1fr); } }
  .fa-kpi { display: flex; flex-direction: column; gap: .3em; min-width: 0; padding: 1em 1.1em; border-radius: 12px; border: 1px solid var(--hairline); border-color: color-mix(in srgb, var(--accent) 25%, transparent); background: var(--soft); background: color-mix(in srgb, var(--accent) 5%, transparent); }
  .fa-kpi__value { font-size: 1.7em; font-weight: 700; line-height: 1.1; letter-spacing: -.01em; color: var(--accent); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .fa-kpi__value--name { font-size: 1.15em; line-height: 1.5; }
  .fa-kpi__label { font-size: .72em; font-weight: 600; letter-spacing: .06em; text-transform: uppercase; color: var(--accent); opacity: .85; }
  .fa-kpi__sub { font-size: .7em; opacity: .65; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .fa-card { padding: 1em 1.1em; border: 1px solid var(--hairline); border-radius: 12px; margin-bottom: .75em; }
  .fa-card__head { display: flex; justify-content: space-between; align-items: baseline; flex-wrap: wrap; gap: .4em 1em; margin-bottom: .8em; }
  .fa-card__title { margin: 0; font-size: .85em; font-weight: 600; }
  .fa-card__note { margin: .7em 0 0; font-size: .68em; opacity: .65; }
  .fa-grid { display: grid; grid-template-columns: 1fr 1fr; gap: .75em; margin-bottom: .75em; }
  .fa-grid .fa-card { margin-bottom: 0; min-width: 0; }
  .fa-grid .fa-card--wide { grid-column: 1 / -1; }
  @media (max-width: 700px) { .fa-grid { grid-template-columns: 1fr; } }
  .fa-legend { display: flex; flex-wrap: wrap; gap: .4em 1em; font-size: .72em; opacity: .85; }
  .fa-legend span { display: inline-flex; align-items: center; gap: .35em; }
  .fa-sw { display: inline-block; width: .7em; height: .7em; border-radius: 2px; }
  .fa-iclr { background: var(--c-iclr); }
  .fa-icml { background: var(--c-icml); }
  .fa-nips { background: var(--c-nips); }

  /* controls */
  .fa-controls { display: flex; flex-wrap: wrap; align-items: center; gap: .5em .6em; margin-bottom: .9em; font-size: .78em; }
  .fa-search { flex: 1 1 100%; min-width: 0; width: auto; margin: 0; padding: .5em .8em; border: 1px solid var(--hairline); border-radius: 8px; font: inherit; background: transparent; box-shadow: none; }
  .fa-search:focus, .fa-select:focus, .fa-chip:focus-visible, .fa-row__main:focus-visible, .fa-more:focus-visible { outline: 2px solid var(--accent); outline-offset: 1px; }
  .fa-select { width: auto; max-width: 16em; margin: 0; padding: .4em .5em; border: 1px solid var(--hairline); border-radius: 8px; font: inherit; background: transparent; }
  .fa-chips { display: inline-flex; gap: .3em; }
  .fa-chip { display: inline-flex; align-items: center; gap: .35em; padding: .38em .7em; border: 1px solid var(--hairline); border-radius: 999px; background: transparent; font: inherit; color: inherit; cursor: pointer; opacity: .5; }
  .fa-chip[aria-pressed="true"] { opacity: 1; border-color: var(--accent); background: color-mix(in srgb, var(--accent) 8%, transparent); }
  .fa-label { opacity: .7; }
  .fa-reset { padding: .38em .7em; border: 0; background: transparent; font: inherit; color: var(--accent); cursor: pointer; }
  .fa-status { display: flex; justify-content: space-between; flex-wrap: wrap; gap: .3em 1em; margin-bottom: .4em; font-size: .7em; opacity: .7; }

  /* ranking rows */
  .fa-row { margin: 0 -.4em; }
  .fa-row__main { display: grid; grid-template-columns: 3em minmax(8em, 16em) 1fr; align-items: center; gap: .6em; width: 100%; margin: 0; padding: .35em .4em; border: 0; border-radius: 8px; background: transparent; font: inherit; font-size: .8em; color: inherit; text-align: left; cursor: pointer; }
  .fa-row__main:hover { background: var(--soft); }
  .fa-row__rank { text-align: right; opacity: .7; font-variant-numeric: tabular-nums; }
  .fa-row__name { min-width: 0; }
  .fa-row__name span, .fa-row__name small { display: block; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .fa-row__name small { font-weight: 400; font-size: .85em; opacity: .65; }
  .fa-row--shared .fa-row__name span { opacity: .75; }
  .fa-tag { display: inline-block; margin-left: .4em; padding: 0 .4em; border: 1px solid var(--hairline); border-radius: 4px; font-size: .78em; font-weight: 400; opacity: .8; }
  .fa-row__track { display: flex; align-items: center; gap: .45em; min-width: 0; }
  .fa-bar { display: flex; gap: 2px; height: 12px; min-width: 3px; }
  .fa-bar i { height: 100%; }
  .fa-bar i:last-child { border-radius: 0 4px 4px 0; }
  .fa-row__value { font-weight: 600; font-variant-numeric: tabular-nums; white-space: nowrap; }
  .fa-row__papers { margin: .15em 0 .7em 4em; padding: 0; list-style: none; font-size: .72em; }
  .fa-row__papers li { display: grid; grid-template-columns: 7em 1fr; gap: .5em; margin: .25em 0; }
  .fa-row__papers li > span:first-child { opacity: .7; font-variant-numeric: tabular-nums; }
  .fa-row__papers small { opacity: .6; }
  .fa mark { background: color-mix(in srgb, var(--c-nips) 30%, transparent); color: inherit; padding: 0; }
  .fa-empty { padding: 1em .4em; font-size: .8em; opacity: .7; }
  .fa-more { display: block; margin: .6em auto 0; padding: .45em 1.1em; border: 1px solid var(--accent); border-radius: 999px; background: transparent; font: inherit; font-size: .75em; color: var(--accent); cursor: pointer; }

  /* papers per year */
  .fa-cols { display: flex; align-items: stretch; gap: 2px; height: 160px; border-bottom: 1px solid var(--hairline); }
  .fa-col { flex: 1 1 0; display: flex; flex-direction: column-reverse; gap: 2px; }
  .fa-col i { display: block; width: 100%; flex: none; }
  .fa-col i:last-child { border-radius: 3px 3px 0 0; }
  .fa-col:hover { background: var(--soft); }
  .fa-col--gap { background: repeating-linear-gradient(135deg, transparent 0 4px, rgba(127,127,127,.16) 4px 5px); }
  .fa-axis { display: flex; gap: 2px; margin-top: .3em; font-size: .62em; opacity: .6; }
  .fa-axis span { flex: 1 1 0; text-align: center; white-space: nowrap; }
  .fa-gapkey { display: inline-block; width: .9em; height: .9em; border: 1px solid var(--hairline); background: repeating-linear-gradient(135deg, transparent 0 3px, rgba(127,127,127,.4) 3px 4px); }

  /* horizontal bars */
  .fa-hbar { display: grid; grid-template-columns: minmax(6em, 12em) 1fr; align-items: center; gap: .6em; margin: .3em 0; font-size: .75em; }
  .fa-hbar__label { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .fa-hbar__track { display: flex; align-items: center; gap: .45em; }
  .fa-hbar__bar { height: 12px; min-width: 2px; border-radius: 0 4px 4px 0; background: var(--accent); }
  .fa-hbar__value { font-weight: 600; font-variant-numeric: tabular-nums; }

  .fa-tip { position: fixed; z-index: 50; pointer-events: none; max-width: 18em; padding: .45em .65em; border-radius: 6px; background: #333; color: #fff; font-size: .7em; line-height: 1.45; box-shadow: 0 2px 8px rgba(0,0,0,.2); opacity: 0; transition: opacity .1s; }
  .fa-tip.is-on { opacity: 1; }
  .fa-loading { padding: 2em 0; text-align: center; font-size: .8em; opacity: .7; }
</style>

<div class="fa" markdown="0">
  <div class="fa-kpis">
    <div class="fa-kpi"><span class="fa-kpi__value" id="k-people">{{ s.researchers }}</span><span class="fa-kpi__label">Researchers</span><span class="fa-kpi__sub">with at least one paper</span></div>
    <div class="fa-kpi"><span class="fa-kpi__value" id="k-papers">{{ s.papers }}</span><span class="fa-kpi__label">Papers</span><span class="fa-kpi__sub">accepted, main track</span></div>
    <div class="fa-kpi"><span class="fa-kpi__value" id="k-where">{{ s.countries }}</span><span class="fa-kpi__label" id="k-where-label">Countries</span><span class="fa-kpi__sub" id="k-where-sub">of the first authors</span></div>
    <div class="fa-kpi"><span class="fa-kpi__value fa-kpi__value--name" id="k-top">&nbsp;</span><span class="fa-kpi__label">Most papers</span><span class="fa-kpi__sub" id="k-top-sub">&nbsp;</span></div>
  </div>

  <div class="fa-card" id="ranking">
    <div class="fa-card__head">
      <h3 class="fa-card__title">Ranking</h3>
      <div class="fa-legend">
        <span><i class="fa-sw fa-iclr"></i>ICLR</span>
        <span><i class="fa-sw fa-icml"></i>ICML</span>
        <span><i class="fa-sw fa-nips"></i>NeurIPS</span>
      </div>
    </div>
    <div class="fa-controls">
      <input class="fa-search" id="f-q" type="search" placeholder="Search a researcher, institution or paper title" aria-label="Search">
      <select class="fa-select" id="f-country" aria-label="Country"><option value="">All countries</option></select>
      <select class="fa-select" id="f-inst" aria-label="Institution"><option value="">All institutions</option></select>
      <span class="fa-label">Years</span>
      <select class="fa-select" id="f-from" aria-label="From year"></select>
      <span class="fa-label">to</span>
      <select class="fa-select" id="f-to" aria-label="To year"></select>
      <span class="fa-chips" role="group" aria-label="Conferences">
        <button class="fa-chip" type="button" data-conf="0" aria-pressed="true"><i class="fa-sw fa-iclr"></i>ICLR</button>
        <button class="fa-chip" type="button" data-conf="1" aria-pressed="true"><i class="fa-sw fa-icml"></i>ICML</button>
        <button class="fa-chip" type="button" data-conf="2" aria-pressed="true"><i class="fa-sw fa-nips"></i>NeurIPS</button>
      </span>
      <span class="fa-label">Show</span>
      <select class="fa-select" id="f-top" aria-label="How many to show">
        <option value="10">Top 10</option>
        <option value="100" selected>Top 100</option>
        <option value="1000">Top 1,000</option>
        <option value="0">Everyone</option>
      </select>
      <button class="fa-reset" id="f-reset" type="button" hidden>Reset</button>
    </div>
    <div class="fa-status"><span id="f-count"></span><span>Click a name to see the papers</span></div>
    <div id="f-list"><p class="fa-loading">Loading the ranking…</p></div>
    <noscript><p class="fa-empty">The ranking needs JavaScript.</p></noscript>
    <p class="fa-card__note">Ranks are worked out again for the filters you pick, and equal counts share a rank. Search only hides rows and does not change ranks. A paper counts for a country or institution when its first author lists it on that paper. Names marked “several people” are papers that can’t be assigned to one person, because several researchers share that name. They are listed but not ranked.</p>
  </div>

  <div class="fa-grid">
    <div class="fa-card fa-card--wide">
      <div class="fa-card__head">
        <h3 class="fa-card__title" id="c-years-title">Papers per year</h3>
        <div class="fa-legend">
          <span><i class="fa-sw fa-iclr"></i>ICLR</span>
          <span><i class="fa-sw fa-icml"></i>ICML</span>
          <span><i class="fa-sw fa-nips"></i>NeurIPS</span>
          <span id="c-gapkey" hidden><i class="fa-gapkey"></i>country unknown for many papers</span>
        </div>
      </div>
      <div class="fa-cols" id="c-years"></div>
      <div class="fa-axis" id="c-years-axis"></div>
      <p class="fa-card__note" id="c-years-note">All papers that match the filters. Hover a year for the numbers.</p>
    </div>
    <div class="fa-card">
      <div class="fa-card__head"><h3 class="fa-card__title" id="c-where-title">Top countries</h3></div>
      <div id="c-where"></div>
      <p class="fa-card__note">Papers whose first author lists the country or institution. A joint affiliation counts for each.</p>
    </div>
    <div class="fa-card">
      <div class="fa-card__head"><h3 class="fa-card__title">Researchers by number of papers</h3></div>
      <div id="c-dist"></div>
      <p class="fa-card__note">For the current filters. Most researchers have one first-author paper.</p>
    </div>
  </div>
  <div class="fa-tip" id="fa-tip" role="tooltip"></div>
</div>

## How this was counted

- **Counted:** accepted main-track papers at ICLR (2013–2026), ICML (1988–2026) and NeurIPS (1987–2026). Workshop, dataset-track and rejected papers are not counted, nor are papers titled “Position: …” from 2024 onwards.
- **First author:** the person listed first on the paper. Shared first authorship is not counted, because the sources only give author order.
- **People:** papers are grouped by OpenReview profile where there is one, and otherwise by name, ignoring middle initials. A name used by more than one OpenReview profile is kept apart, and papers with that name but no profile are marked “several people”. A few duplicate profiles of the same person were merged by hand.
- **Country and institution:** taken from the affiliation the first author gives on the paper, as recorded in the conference paper lists. Some lists have no affiliations (ICLR before 2021 and in 2025–26, ICML and NeurIPS in 2026, and part of the older ICML and NeurIPS lists). For a paper in those years, the country is taken from the same author's paper of the year before or after, when all of those give one country. Otherwise the paper counts in the overall ranking but not for any country. So rankings within a country miss some papers, mostly from 2025–26.
- **Australia, checked by hand:** for Australia, every paper was checked for an Australian affiliation of the first author, and every paper of researchers with three or more Australian papers was checked against its PDF (or, where no PDF was online, against the affiliation in the conference record). This fixed older NeurIPS papers where the online proceedings give the wrong first author, and removed papers from a Danish university whose web domain ends in “.au”. The checked papers are in [this CSV file]({{ base_path }}/files/au_first_author_papers.csv). Other countries were not checked by hand, and about 1 in 20 older NeurIPS papers may have the wrong first author in the source lists.
- **Sources:** [Paper Copilot](https://github.com/papercopilot/paperlists) paper lists, the NeurIPS proceedings, arXiv and [OpenAlex](https://openalex.org). ICML papers before 2013 come from OpenAlex, which is missing some of them. Last updated {{ s.updated }}.

<script>
(function () {
  var BASE = '{{ base_path }}', DIR = BASE + '/files/first-author-ranking/';
  var S = {{ site.data.first_author_ranking | jsonify }};
  var CONFS = ['ICLR', 'ICML', 'NeurIPS'], CCLS = ['fa-iclr', 'fa-icml', 'fa-nips'];
  var Y0 = S.first_year, Y1 = S.last_year;
  function $(id) { return document.getElementById(id); }
  function each(sel, f) { Array.prototype.forEach.call(document.querySelectorAll(sel), f); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function fmt(n) { return n.toLocaleString('en-US'); }
  function plural(n, w) { return fmt(n) + ' ' + w + (n === 1 ? '' : 's'); }
  function arr(v) { return Array.isArray(v) ? v : [v]; }
  function hl(s, q) {
    s = String(s); var i = q ? s.toLowerCase().indexOf(q) : -1;
    return i < 0 ? esc(s) : esc(s.slice(0, i)) + '<mark>' + esc(s.slice(i, i + q.length)) + '</mark>' + esc(s.slice(i + q.length));
  }
  /* compact data -> [name, flag, papers]; paper = [conf, year, countries, institutions, title id, inferred] */
  function decode(raw) {
    raw.people = raw.people.map(function (r) {
      return [r[0], r[1], r[3].map(function (p, k) {
        var cs = arr(p[1]), inf = cs.length === 1 && cs[0] < 0;
        return [p[0] % 3, 1900 + Math.floor(p[0] / 3), inf ? [-1 - cs[0]] : cs, arr(p[2]), r[2] + k, inf ? 1 : 0];
      })];
    });
    return raw;
  }
  /* tooltip */
  var tip = $('fa-tip');
  function moveTip(e) { var w = tip.offsetWidth, x = e.clientX + 14; if (x + w > window.innerWidth - 8) x = e.clientX - w - 14; tip.style.left = x + 'px'; tip.style.top = (e.clientY + 14) + 'px'; }
  function hover(el, html) {
    el.addEventListener('mouseenter', function (e) { tip.innerHTML = html; tip.classList.add('is-on'); moveTip(e); });
    el.addEventListener('mousemove', moveTip);
    el.addEventListener('mouseleave', function () { tip.classList.remove('is-on'); });
  }
  for (var y = Y0; y <= Y1; y++) {
    [$('f-from'), $('f-to')].forEach(function (sel) { var o = document.createElement('option'); o.value = o.textContent = y; sel.appendChild(o); });
  }
  S.country_counts.forEach(function (c) { var o = document.createElement('option'); o.value = c[0]; o.textContent = c[0] + ' (' + fmt(c[1]) + ')'; $('f-country').appendChild(o); });
  /* data: the default view is in the page; everything else loads when needed */
  var D = decode(S.initial), FULL = false, fullLoading = null;
  function loadFull() {
    if (FULL || fullLoading) return fullLoading;
    $('f-count').textContent = 'Loading all researchers…';
    fullLoading = fetch(DIR + 'people.json').then(function (r) { return r.json(); }).then(function (raw) {
      D = decode(raw); FULL = true; fillInst(st.country ? D.countries.indexOf(st.country) : -1); render();
    }).catch(function () { fullLoading = null; $('f-count').textContent = 'The full ranking could not be loaded.'; });
    return fullLoading;
  }
  var TITLES = {}, shardLoading = {}, nShards = Math.ceil(S.papers / S.initial.shard);
  function title(t) { var s = TITLES[Math.floor(t / S.initial.shard)]; return s ? s[t % S.initial.shard] : null; }
  function loadShard(k) {
    if (TITLES[k] || shardLoading[k]) return shardLoading[k];
    shardLoading[k] = fetch(DIR + 'titles-' + k + '.json').then(function (r) { return r.json(); }).then(function (t) { TITLES[k] = t; render(); });
    return shardLoading[k];
  }
  function allTitles() { var ok = true; for (var k = 0; k < nShards; k++) { if (!TITLES[k]) { ok = false; loadShard(k); } } return ok; }
  function fresh() { return { q: '', country: '', inst: '', from: Y0, to: Y1, confs: [true, true, true], top: 100 }; }
  var st = fresh(), open = {}, extra = 0;
  function isDefault() { return !st.q && !st.country && !st.inst && st.from === Y0 && st.to === Y1 && st.confs.every(Boolean) && st.top === 100; }
  /* filters in the address bar, so a view can be shared */
  function readHash() {
    var h = decodeURIComponent(location.hash.slice(1)); if (!h) return;
    h.split('&').forEach(function (kv) {
      var p = kv.split('='), k = p[0], v = p.slice(1).join('=');
      if (k === 'country') st.country = v; else if (k === 'inst') st.inst = v; else if (k === 'q') st.q = v;
      else if (k === 'from') st.from = +v || Y0; else if (k === 'to') st.to = +v || Y1;
      else if (k === 'top') st.top = +v; else if (k === 'conf') st.confs = [0, 1, 2].map(function (c) { return v.split(',').indexOf(CONFS[c]) >= 0; });
    });
    if (!st.confs.some(Boolean)) st.confs = [true, true, true];
  }
  function writeHash() {
    var p = [];
    if (st.country) p.push('country=' + st.country); if (st.inst) p.push('inst=' + st.inst);
    if (st.from !== Y0) p.push('from=' + st.from); if (st.to !== Y1) p.push('to=' + st.to);
    if (!st.confs.every(Boolean)) p.push('conf=' + CONFS.filter(function (c, i) { return st.confs[i]; }).join(','));
    if (st.top !== 100) p.push('top=' + st.top); if (st.q) p.push('q=' + st.q);
    history.replaceState(null, '', p.length ? '#' + p.map(function (x) { return x.split('=').map(encodeURIComponent).join('='); }).join('&') : location.pathname + location.search);
  }
  function keep(p, ci, ii) {
    return st.confs[p[0]] && p[1] >= st.from && p[1] <= st.to && (ci < 0 || p[2].indexOf(ci) >= 0) && (ii < 0 || p[3].indexOf(ii) >= 0);
  }
  function fillInst(ci) {
    var sel = $('f-inst'); sel.length = 1;
    if (!FULL) return;
    var counts = {};
    D.people.forEach(function (r) { r[2].forEach(function (p) { if (ci < 0 || p[2].indexOf(ci) >= 0) p[3].forEach(function (i) { counts[i] = (counts[i] || 0) + 1; }); }); });
    Object.keys(counts).sort(function (a, b) { return counts[b] - counts[a]; }).slice(0, 300)
      .sort(function (a, b) { return D.insts[a].localeCompare(D.insts[b]); }).forEach(function (i) {
        var o = document.createElement('option'); o.value = D.insts[i]; o.textContent = D.insts[i] + ' (' + fmt(counts[i]) + ')'; sel.appendChild(o);
      });
    sel.value = st.inst; if (sel.value !== st.inst) st.inst = '';
  }
  function render() {
    if (!FULL && !isDefault()) { loadFull(); return; }
    var ci = st.country ? D.countries.indexOf(st.country) : -1, ii = st.inst ? D.insts.indexOf(st.inst) : -1;
    var q = st.q.trim().toLowerCase();
    var rows = [], papers = [];
    D.people.forEach(function (r) {
      var ps = r[2].filter(function (p) { return keep(p, ci, ii); });
      if (ps.length) { rows.push({ r: r, ps: ps }); Array.prototype.push.apply(papers, ps); }
    });
    rows.sort(function (a, b) { return b.ps.length - a.ps.length || a.r[1] - b.r[1] || a.r[0].localeCompare(b.r[0]); });
    var rank = 0, seen = 0, last = -1;
    rows.forEach(function (x) {
      if (x.r[1]) { x.rank = null; return; }
      seen++; if (x.ps.length !== last) { rank = seen; last = x.ps.length; } x.rank = rank;
    });
    var ranked = rows.filter(function (x) { return x.rank; });
    var max = rows.length ? rows[0].ps.length : 1;
    var total = FULL ? rows.length : S.researchers;
    /* KPIs */
    var where = {};
    papers.forEach(function (p) { (ci < 0 ? p[2] : p[3]).forEach(function (k) { where[k] = 1; }); });
    $('k-people').textContent = fmt(total); $('k-papers').textContent = fmt(FULL ? papers.length : S.papers);
    $('k-where').textContent = fmt(FULL ? Object.keys(where).length : S.countries);
    $('k-where-label').textContent = ci < 0 ? 'Countries' : 'Institutions';
    $('k-where-sub').textContent = ci < 0 ? 'of the first authors' : 'in ' + st.country;
    if (ranked.length) {
      var tops = ranked.filter(function (x) { return x.ps.length === ranked[0].ps.length; });
      $('k-top').textContent = tops[0].r[0] + (tops.length > 1 ? ' +' + (tops.length - 1) : '');
      $('k-top').title = tops.map(function (x) { return x.r[0]; }).join(', ');
      $('k-top-sub').textContent = plural(ranked[0].ps.length, 'paper') + (tops.length > 1 ? ', tied' : '');
    } else { $('k-top').textContent = '–'; $('k-top').title = ''; $('k-top-sub').textContent = ''; }
    /* list */
    function where1(x) {
      var c = {}, best = null, cc = {}, bc = null;
      x.ps.forEach(function (p) {
        p[3].forEach(function (i) { c[i] = (c[i] || 0) + 1; if (best === null || c[i] > c[best]) best = i; });
        p[2].forEach(function (i) { cc[i] = (cc[i] || 0) + 1; if (bc === null || cc[i] > cc[bc]) bc = i; });
      });
      return [best !== null ? D.insts[best] : '', bc !== null ? D.countries[bc] : ''].filter(Boolean).join(', ');
    }
    var titlesReady = !q || q.length < 3 || allTitles();
    function hitTitle(x) { return q.length >= 3 && titlesReady && x.ps.some(function (p) { var t = title(p[4]); return t && t.toLowerCase().indexOf(q) >= 0; }); }
    var shown = q ? rows.filter(function (x) { return x.r[0].toLowerCase().indexOf(q) >= 0 || where1(x).toLowerCase().indexOf(q) >= 0 || hitTitle(x); }) : rows;
    var list;
    if (q) list = shown.slice(0, 500);
    else if (!st.top) list = shown.slice(0, 1000 + extra);
    else {
      var cut = ranked.length >= st.top ? ranked[st.top - 1].ps.length : 0;   /* Top N keeps ties at the boundary */
      list = shown.filter(function (x) { return x.rank ? x.rank <= st.top : x.ps.length >= cut; });
    }
    $('f-list').innerHTML = list.map(function (x) {
      var r = x.r, n = [0, 0, 0], key = r[0] + '|' + r[2][0][4];
      x.ps.forEach(function (p) { n[p[0]]++; });
      var isOpen = open[key] || hitTitle(x), body = '';
      var cs = [0, 1, 2].filter(function (c) { return n[c]; });
      if (isOpen) {
        x.ps.forEach(function (p) { if (title(p[4]) === null) loadShard(Math.floor(p[4] / S.initial.shard)); });
        body = '<ul class="fa-row__papers">' + x.ps.map(function (p) {
          var t = title(p[4]), w = p[3].map(function (i) { return D.insts[i]; }).concat(p[2].map(function (i) { return D.countries[i] + (p[5] ? ' (from nearby papers)' : ''); })).join(', ');
          return '<li><span>' + p[1] + ' ' + CONFS[p[0]] + '</span><span>' + (t === null ? '…' : hl(t, q)) + (w ? ' <small>(' + esc(w) + ')</small>' : '') + '</span></li>';
        }).join('') + '</ul>';
      }
      return '<div class="fa-row' + (r[1] ? ' fa-row--shared' : '') + '">' +
        '<button class="fa-row__main" type="button" aria-expanded="' + !!isOpen + '" data-key="' + esc(key) + '" title="' + esc(cs.map(function (c) { return CONFS[c] + ' ' + n[c]; }).join(' · ')) + '">' +
          '<span class="fa-row__rank">' + (x.rank || '–') + '</span>' +
          '<span class="fa-row__name"><span>' + hl(r[0], q) + (r[1] ? '<i class="fa-tag">several people</i>' : '') + '</span><small>' + hl(where1(x), q) + '</small></span>' +
          '<span class="fa-row__track"><span class="fa-bar" style="width:' + (85 * x.ps.length / max).toFixed(1) + '%">' +
            cs.map(function (c) { return '<i class="' + CCLS[c] + '" style="flex:' + n[c] + ' 1 0"></i>'; }).join('') + '</span>' +
          '<span class="fa-row__value">' + x.ps.length + '</span></span>' +
        '</button>' + body + '</div>';
    }).join('') || '<p class="fa-empty">No researcher matches. Try another search or clear the filters.</p>';
    if (!q && st.top === 0 && list.length < shown.length) $('f-list').insertAdjacentHTML('beforeend', '<button class="fa-more" type="button" id="f-more">Show 1,000 more (' + fmt(shown.length - list.length) + ' left)</button>');
    $('f-count').textContent = (q ? fmt(shown.length) + ' of ' : '') + plural(total, 'researcher') +
      (q && !titlesReady ? ' · searching titles…' : '') + (q && shown.length > 500 ? ' · showing the first 500' : (!q && list.length < total ? ' · showing ' + fmt(list.length) : ''));
    $('f-reset').hidden = isDefault();
    /* charts: worked out from the data, or taken from the page for the default view */
    var byY = {}, unk = {}, all = {}, wc = [], dist = {};
    if (FULL) {
      papers.forEach(function (p) { (byY[p[1]] = byY[p[1]] || [0, 0, 0])[p[0]]++; });
      if (ci >= 0) D.people.forEach(function (r) { r[2].forEach(function (p) { if (st.confs[p[0]]) { all[p[1]] = (all[p[1]] || 0) + 1; if (!p[2].length) unk[p[1]] = (unk[p[1]] || 0) + 1; } }); });
      var c = {};
      papers.forEach(function (p) { (ci >= 0 ? p[3] : p[2]).forEach(function (k) { c[k] = (c[k] || 0) + 1; }); });
      wc = Object.keys(c).sort(function (a, b) { return c[b] - c[a]; }).slice(0, 12).map(function (k) { return [ci >= 0 ? D.insts[k] : D.countries[k], c[k]]; });
      ranked.forEach(function (x) { var k = Math.min(x.ps.length, 10); dist[k] = (dist[k] || 0) + 1; });
    } else {
      S.initial.years.forEach(function (v) { byY[v[0]] = v.slice(1); });
      wc = S.initial.where; S.initial.dist.forEach(function (v) { dist[v[0]] = v[1]; });
    }
    renderCharts(byY, unk, all, wc, dist, ci);
    writeHash();
  }
  function renderCharts(byY, unk, all, wc, dist, ci) {
    var ys = []; for (var y = st.from; y <= st.to; y++) ys.push(y);
    var ymax = Math.max.apply(null, ys.map(function (y) { var v = byY[y] || [0, 0, 0]; return v[0] + v[1] + v[2]; }).concat([1]));
    var box = $('c-years'), axis = $('c-years-axis'); box.innerHTML = ''; axis.innerHTML = '';
    var anyGap = false, step = ys.length > 30 ? 5 : (ys.length > 12 ? 2 : 1);
    ys.forEach(function (y) {
      var v = byY[y] || [0, 0, 0], tot = v[0] + v[1] + v[2], gap = ci >= 0 && all[y] && (unk[y] || 0) / all[y] > 0.25;
      anyGap = anyGap || gap;
      var col = document.createElement('div'); col.className = 'fa-col' + (gap ? ' fa-col--gap' : '');
      [0, 1, 2].forEach(function (c) { if (!v[c]) return; var i = document.createElement('i'); i.className = CCLS[c]; i.style.height = Math.max(2, Math.round(150 * v[c] / ymax)) + 'px'; col.appendChild(i); });
      hover(col, '<b>' + y + ': ' + plural(tot, 'paper') + '</b><br>ICLR ' + fmt(v[0]) + ' · ICML ' + fmt(v[1]) + ' · NeurIPS ' + fmt(v[2]) +
        (gap ? '<br><i>Country unknown for ' + Math.round(100 * unk[y] / all[y]) + '% of this year’s papers</i>' : ''));
      box.appendChild(col);
      var a = document.createElement('span'); a.textContent = (y % step === 0) ? y : ''; axis.appendChild(a);
    });
    $('c-gapkey').hidden = !anyGap;
    $('c-years-title').textContent = 'Papers per year' + (st.inst ? ', ' + st.inst : st.country ? ', ' + st.country : '');
    $('c-years-note').textContent = anyGap ? 'In striped years more than a quarter of the papers have no country in the source lists, so counts for one country are too low there.' : 'All papers that match the filters. Hover a year for the numbers.';
    $('c-where-title').textContent = ci >= 0 ? 'Top institutions in ' + st.country : 'Top countries';
    hbars($('c-where'), wc.map(function (x) { return { label: x[0], v: x[1], tip: '<b>' + esc(x[0]) + '</b><br>' + plural(x[1], 'paper') }; }));
    hbars($('c-dist'), Object.keys(dist).sort(function (a, b) { return a - b; }).map(function (k) {
      var lab = (+k === 10 ? '10 or more' : k) + (+k === 1 ? ' paper' : ' papers');
      return { label: lab, v: dist[k], tip: '<b>' + plural(dist[k], 'researcher') + '</b> with ' + lab };
    }));
  }
  function hbars(el, items) {
    el.innerHTML = '';
    var m = Math.max.apply(null, items.map(function (x) { return x.v; }).concat([1]));
    items.forEach(function (x) {
      var row = document.createElement('div'); row.className = 'fa-hbar';
      row.innerHTML = '<span class="fa-hbar__label">' + esc(x.label) + '</span><span class="fa-hbar__track"><span class="fa-hbar__bar" style="width:' + (78 * x.v / m).toFixed(1) + '%"></span><span class="fa-hbar__value">' + fmt(x.v) + '</span></span>';
      hover(row, x.tip); el.appendChild(row);
    });
    if (!items.length) el.innerHTML = '<p class="fa-empty">No papers for these filters.</p>';
  }
  function syncControls() {
    $('f-q').value = st.q; $('f-country').value = st.country; $('f-from').value = st.from; $('f-to').value = st.to; $('f-top').value = st.top;
    each('.fa-chip', function (b) { b.setAttribute('aria-pressed', String(st.confs[+b.getAttribute('data-conf')])); });
  }
  var timer;
  $('f-q').addEventListener('input', function () { var v = this.value; clearTimeout(timer); timer = setTimeout(function () { st.q = v; render(); }, 150); });
  $('f-country').addEventListener('change', function () { st.country = this.value; st.inst = ''; extra = 0; fillInst(FULL && st.country ? D.countries.indexOf(st.country) : -1); render(); });
  $('f-inst').addEventListener('change', function () { st.inst = this.value; extra = 0; render(); });
  $('f-from').addEventListener('change', function () { st.from = +this.value; if (st.to < st.from) { st.to = st.from; $('f-to').value = st.to; } render(); });
  $('f-to').addEventListener('change', function () { st.to = +this.value; if (st.from > st.to) { st.from = st.to; $('f-from').value = st.from; } render(); });
  $('f-top').addEventListener('change', function () { st.top = +this.value; extra = 0; render(); });
  each('.fa-chip', function (b) {
    b.addEventListener('click', function () {
      var c = +b.getAttribute('data-conf');
      if (st.confs[c] && st.confs.filter(Boolean).length === 1) return;
      st.confs[c] = !st.confs[c]; b.setAttribute('aria-pressed', String(st.confs[c])); render();
    });
  });
  $('f-reset').addEventListener('click', function () { st = fresh(); open = {}; extra = 0; syncControls(); fillInst(-1); render(); });
  $('f-list').addEventListener('click', function (e) {
    if (e.target.id === 'f-more') { extra += 1000; render(); return; }
    var b = e.target.closest('.fa-row__main'); if (!b) return;
    var k = b.getAttribute('data-key'); open[k] = b.getAttribute('aria-expanded') !== 'true'; render();
  });
  /* start fetching the full data as soon as someone reaches for a control */
  each('.fa-controls input, .fa-controls select', function (el) { el.addEventListener('focus', loadFull); el.addEventListener('pointerdown', loadFull); });
  readHash();
  if (st.country && !S.country_counts.some(function (c) { return c[0] === st.country; })) st.country = '';
  syncControls(); render();
})();
</script>
