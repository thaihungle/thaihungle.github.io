---
title: "CURRICULUM VITAE"
permalink: /cv/
author_profile: true
redirect_from:
  - /resume
---

{% include base_path %}
<a href="../files/hungle_cv.pdf" itemprop="url">Full CV</a>
## Education
* *Deakin University*, Australia. **PhD.** in Information Technology, 2017-2020
* *Hanoi University of Science and Technology*, Vietnam. **Master** in Computer Science (drop out), 2016-2017
* *Hanoi University of Science and Technology*, Vietnam. **Bachelor** in Information Technology-Center for the Gifted Student, 2010-2015
* *Hanoi Amsterdam High School for The Gifted Student*, Vietnam. Mathematics, graduate of 2010



## Work experience
* *Deakin University*, Australia. **Senior Lecturer**, 2026-now
* *Deakin University*, Australia. **Research Lecturer**, 2022-2025
* *Deakin University*, Australia. **Associate Research Fellow**, 2019-2022
* *Cinnamon AI*, Vietnam. **AI Researcher**, 2017
* *Viettel R&D*, Vietnam. **ML Engineer**, 2015-2017


## Research Statistics

{% comment %}
  Same rules as the Publications and Grants pages:
  - A* = venue coloured blue; Spotlight/Oral = venue text contains "Spotlight" or "Oral"
  - First author = listed first in "Authors: ...", or marked "Hung Le†" (equal contribution)
  - Last author = listed last (and not first)
  - Grant amounts from "Amount: $..." in the excerpt; lead = first name on the "Investigator:" line
{% endcomment %}
{%- assign my_name = "Hung Le" -%}
{%- assign equal_mark = "†" -%}
{% capture nl %}
{% endcapture %}
{%- assign total_pubs = site.publications.size -%}
{%- assign n_astar = 0 -%}
{%- assign n_spot = 0 -%}
{%- assign n_first = 0 -%}
{%- assign n_last = 0 -%}
{%- assign v_nips = 0 -%}
{%- assign v_iclr = 0 -%}
{%- assign v_icml = 0 -%}
{%- assign v_other = 0 -%}
{%- for p in site.publications -%}
  {%- assign venue_html = p.venue | append: "" | downcase | remove: " " | remove: '"' | remove: "'" -%}
  {%- assign venue_text = p.venue | append: "" | strip_html | downcase -%}
  {%- assign is_astar = false -%}
  {%- if venue_html contains "color:blue" or venue_html contains "color=blue" or venue_html contains "color:#0000ff" or venue_html contains "color:#00f;" -%}
    {%- assign is_astar = true -%}
  {%- endif -%}
  {%- if venue_text contains "spotlight" or venue_text contains "(oral" or venue_text contains " oral" -%}
    {%- assign n_spot = n_spot | plus: 1 -%}
  {%- endif -%}
  {%- assign author_line = p.excerpt | split: "<br" | first | replace: "Authors:", "" | replace: "Author:", "" | replace: "**", "" | remove: "\" | strip_html | replace: " and ", ", " | replace: " & ", ", " | strip -%}
  {%- assign names = author_line | split: "," -%}
  {%- assign last_index = names.size | minus: 1 -%}
  {%- assign my_pos = -1 -%}
  {%- assign my_marked = false -%}
  {%- for t in names -%}
    {%- assign clean = t | remove: equal_mark | remove: "*" | strip -%}
    {%- if clean == my_name -%}
      {%- assign my_pos = forloop.index0 -%}
      {%- if t contains equal_mark -%}{%- assign my_marked = true -%}{%- endif -%}
    {%- endif -%}
  {%- endfor -%}
  {%- assign is_first = false -%}
  {%- assign is_last = false -%}
  {%- if my_pos == 0 or my_marked -%}
    {%- assign is_first = true -%}
  {%- elsif my_pos > 0 and my_pos == last_index -%}
    {%- assign is_last = true -%}
  {%- endif -%}
  {%- if is_astar -%}
    {%- assign n_astar = n_astar | plus: 1 -%}
    {%- if is_first -%}
      {%- assign n_first = n_first | plus: 1 -%}
      {%- if venue_text contains "neurips" or venue_text contains "nips" -%}{%- assign v_nips = v_nips | plus: 1 -%}
      {%- elsif venue_text contains "iclr" -%}{%- assign v_iclr = v_iclr | plus: 1 -%}
      {%- elsif venue_text contains "icml" -%}{%- assign v_icml = v_icml | plus: 1 -%}
      {%- else -%}{%- assign v_other = v_other | plus: 1 -%}{%- endif -%}
    {%- elsif is_last -%}
      {%- assign n_last = n_last | plus: 1 -%}
    {%- endif -%}
  {%- endif -%}
{%- endfor -%}
{%- assign n_mid = n_astar | minus: n_first | minus: n_last -%}
{%- assign astar_pct = 0 -%}
{%- if total_pubs > 0 -%}{%- assign astar_pct = n_astar | times: 100 | divided_by: total_pubs -%}{%- endif -%}
{%- assign v_max = v_nips -%}
{%- if v_iclr > v_max -%}{%- assign v_max = v_iclr -%}{%- endif -%}
{%- if v_icml > v_max -%}{%- assign v_max = v_icml -%}{%- endif -%}
{%- if v_other > v_max -%}{%- assign v_max = v_other -%}{%- endif -%}
{%- if v_max == 0 -%}{%- assign v_max = 1 -%}{%- endif -%}
{%- comment -%} Publications per year, oldest to newest {%- endcomment -%}
{%- assign pubs_by_year = site.publications | sort: "date" | group_by_exp: "p", "p.date | date: '%Y'" -%}
{%- assign year_max = 1 -%}
{%- for y in pubs_by_year -%}{%- if y.size > year_max -%}{%- assign year_max = y.size -%}{%- endif -%}{%- endfor -%}
{%- comment -%} Grants: total value, value as lead {%- endcomment -%}
{%- assign grant_total = 0 -%}
{%- assign grant_lead = 0 -%}
{%- assign n_grant_lead = 0 -%}
{%- for g in site.grants -%}
  {%- assign raw = "" -%}
  {%- if g.amount -%}
    {%- assign raw = g.amount | append: "" -%}
  {%- else -%}
    {%- assign text = g.excerpt | append: nl | append: g.content | strip_html | remove: "*" -%}
    {%- if text contains "Amount:" -%}{%- assign found = text | split: "Amount:" -%}{%- assign raw = found[1] -%}
    {%- elsif text contains "Funding:" -%}{%- assign found = text | split: "Funding:" -%}{%- assign raw = found[1] -%}{%- endif -%}
  {%- endif -%}
  {%- assign token = raw | split: nl | first | replace: "AUD", " " | replace: "USD", " " | remove: "$" | remove: "," | strip | split: " " | first -%}
  {%- assign unit = 1 -%}
  {%- assign unit_char = token | slice: -1, 1 | upcase -%}
  {%- if unit_char == "M" -%}{%- assign unit = 1000000 -%}{%- assign token = token | remove: "M" | remove: "m" -%}
  {%- elsif unit_char == "K" -%}{%- assign unit = 1000 -%}{%- assign token = token | remove: "K" | remove: "k" -%}{%- endif -%}
  {%- assign amt = token | times: unit -%}
  {%- assign grant_total = grant_total | plus: amt -%}
  {%- assign is_lead = false -%}
  {%- if g.role -%}
    {%- if g.role == "lead" -%}{%- assign is_lead = true -%}{%- endif -%}
  {%- else -%}
    {%- assign parts = g.content | strip_html | remove: "*" | replace: "Investigators:", "Investigator:" | split: "Investigator:" -%}
    {%- if parts.size > 1 -%}
      {%- assign first_investigator = parts[1] | split: nl | first | strip -%}
      {%- assign start = first_investigator | slice: 0, my_name.size -%}
      {%- if start == my_name -%}{%- assign is_lead = true -%}{%- endif -%}
    {%- endif -%}
  {%- endif -%}
  {%- if is_lead -%}{%- assign grant_lead = grant_lead | plus: amt -%}{%- assign n_grant_lead = n_grant_lead | plus: 1 -%}{%- endif -%}
{%- endfor -%}
{%- for i in (0..1) -%}
  {%- if i == 0 -%}{%- assign v = grant_total -%}{%- else -%}{%- assign v = grant_lead -%}{%- endif -%}
  {%- if v >= 1000000 -%}{%- assign n = v | divided_by: 1000000.0 | round: 1 -%}{%- assign size_suffix = "M" -%}
  {%- elsif v >= 1000 -%}{%- assign n = v | divided_by: 1000.0 | round -%}{%- assign size_suffix = "K" -%}
  {%- else -%}{%- assign n = v -%}{%- assign size_suffix = "" -%}{%- endif -%}
  {%- assign n_int = n | floor -%}
  {%- if n == n_int -%}{%- assign n = n_int -%}{%- endif -%}
  {%- capture money -%}A${{ n }}{{ size_suffix }}{%- endcapture -%}
  {%- if i == 0 -%}{%- assign grant_total_money = money -%}{%- else -%}{%- assign grant_lead_money = money -%}{%- endif -%}
{%- endfor -%}
{% assign stats_ready = true %}

<style>
  .cv-stats { --accent: var(--page-link-color, var(--global-link-color, #c0392b)); --muted-fill: rgba(127,127,127,.32); --hairline: rgba(127,127,127,.28); margin: 1em 0 2.5em; }
  .cv-kpis { display: grid; grid-template-columns: repeat(3, 1fr); gap: .75em; margin-bottom: .75em; }
  @media (max-width: 600px) { .cv-kpis { grid-template-columns: repeat(2, 1fr); } }
  .cv-kpi { display: flex; flex-direction: column; gap: .3em; padding: 1em 1.1em; border-radius: 12px; border: 1px solid var(--hairline); border-color: color-mix(in srgb, var(--accent) 25%, transparent); background: rgba(127,127,127,.06); background: color-mix(in srgb, var(--accent) 5%, transparent); }
  .cv-kpi--hero { border-color: var(--accent); background: color-mix(in srgb, var(--accent) 11%, transparent); }
  .cv-kpi__value { font-size: 1.7em; font-weight: 700; line-height: 1.1; letter-spacing: -.01em; color: var(--accent); }
  .cv-kpi__label { font-size: .72em; font-weight: 600; letter-spacing: .06em; text-transform: uppercase; color: var(--accent); opacity: .85; }
  .cv-kpi__sub { font-size: .7em; opacity: .65; }
  .cv-charts { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: .75em; }
  .cv-chart { padding: 1em 1.1em; border: 1px solid var(--hairline); border-radius: 12px; }
  .cv-chart--wide { grid-column: 1 / -1; }
  .cv-chart__head { display: flex; justify-content: space-between; align-items: baseline; flex-wrap: wrap; gap: .4em 1em; margin-bottom: .9em; }
  .cv-chart__title { margin: 0; font-size: .85em; font-weight: 600; }
  .cv-legend { display: flex; flex-wrap: wrap; gap: .4em 1em; font-size: .72em; opacity: .85; }
  .cv-legend span { display: inline-flex; align-items: center; gap: .35em; }
  .cv-sw { display: inline-block; width: .7em; height: .7em; border-radius: 2px; }
  .cv-fill-a { background: var(--accent); }
  .cv-fill-b { background: #6e1a12; background: color-mix(in srgb, var(--accent) 55%, #000); }
  .cv-fill-m { background: var(--muted-fill); }
  .cv-cols { display: flex; align-items: flex-end; }
  .cv-col { flex: 1; min-width: 0; display: flex; flex-direction: column; align-items: center; }
  .cv-col__plot { width: 100%; height: 150px; display: flex; flex-direction: column; justify-content: flex-end; align-items: center; border-bottom: 1px solid var(--hairline); }
  .cv-col__cap { font-size: .68em; opacity: .75; margin-bottom: .25em; }
  .cv-col__bar { width: 60%; max-width: 24px; display: flex; flex-direction: column-reverse; gap: 2px; border-radius: 4px 4px 0 0; overflow: hidden; }
  .cv-col__year { margin-top: .4em; font-size: .65em; opacity: .7; }
  .cv-share { display: flex; gap: 2px; height: 14px; border-radius: 4px; overflow: hidden; margin: .2em 0 .9em; }
  .cv-hbar { display: flex; align-items: center; gap: .6em; margin: .5em 0; font-size: .8em; }
  .cv-hbar__label { flex: none; width: 5.5em; opacity: .85; }
  .cv-hbar__track { flex: 1; display: flex; align-items: center; gap: .45em; }
  .cv-hbar__bar { height: 12px; min-width: 2px; border-radius: 0 4px 4px 0; background: var(--accent); }
  .cv-hbar__value { font-weight: 600; }
  .cv-table summary { margin-top: .8em; font-size: .72em; opacity: .75; cursor: pointer; }
  .cv-table table { margin-top: .5em; font-size: .75em; }
  .cv-rank { display: flex; align-items: center; gap: .9em; margin-bottom: .75em; padding: .8em 1.1em; border-radius: 12px; border: 1px solid var(--accent); background: rgba(127,127,127,.06); background: color-mix(in srgb, var(--accent) 8%, transparent); color: inherit; text-decoration: none; }
  .cv-rank:hover { background: color-mix(in srgb, var(--accent) 14%, transparent); }
  .cv-rank__text { display: flex; flex-direction: column; gap: .15em; font-size: .8em; }
  .cv-rank__text b { color: var(--accent); }
  .cv-rank__text span { opacity: .7; }
  .cv-rank__go { margin-left: auto; font-size: .75em; color: var(--accent); white-space: nowrap; }
</style>

<div class="cv-stats" markdown="0">
  <div class="cv-kpis">
    <div class="cv-kpi">
      <span class="cv-kpi__value">{{ total_pubs }}</span>
      <span class="cv-kpi__label">Publications</span>
    </div>
    <div class="cv-kpi cv-kpi--hero">
      <span class="cv-kpi__value">{{ n_astar }}</span>
      <span class="cv-kpi__label">A* papers</span>
      <span class="cv-kpi__sub">{{ astar_pct }}% of all papers</span>
    </div>
    <div class="cv-kpi">
      <span class="cv-kpi__value">{{ n_first }}</span>
      <span class="cv-kpi__label">A* first author</span>
      <span class="cv-kpi__sub">incl. equal contribution</span>
    </div>
    <div class="cv-kpi">
      <span class="cv-kpi__value">{{ n_last }}</span>
      <span class="cv-kpi__label">A* last author</span>
    </div>
    <div class="cv-kpi">
      <span class="cv-kpi__value">{{ n_spot }}</span>
      <span class="cv-kpi__label">Spotlight / Oral</span>
    </div>
    <div class="cv-kpi">
      <span class="cv-kpi__value">{{ grant_total_money }}</span>
      <span class="cv-kpi__label">Grant value</span>
      <span class="cv-kpi__sub">{{ site.grants.size }} grants · {{ grant_lead_money }} as lead</span>
    </div>
  </div>

  {%- assign fr = site.data.first_author_ranking %}
  {%- if fr %}
  <a class="cv-rank" href="{{ base_path }}/first-author-ranking/">
    <span class="cv-rank__text">
      <b>First-author ranking at ICLR, ICML and NeurIPS</b>
      <span>{{ fr.researchers_text }} researchers and {{ fr.papers_text }} papers, {{ fr.first_year }}–{{ fr.last_year }}, with filters by country, institution and year</span>
    </span>
    <span class="cv-rank__go">Open ranking &rarr;</span>
  </a>
  {%- endif %}

  <div class="cv-charts">
    <div class="cv-chart cv-chart--wide">
      <div class="cv-chart__head">
        <h3 class="cv-chart__title">Publications per year</h3>
        <div class="cv-legend">
          <span><i class="cv-sw cv-fill-a"></i>A*</span>
          <span><i class="cv-sw cv-fill-m"></i>Other</span>
        </div>
      </div>
      <div class="cv-cols">
        {%- for y in pubs_by_year -%}
          {%- assign y_astar = 0 -%}
          {%- for p in y.items -%}
            {%- assign vh = p.venue | append: "" | downcase | remove: " " | remove: '"' | remove: "'" -%}
            {%- if vh contains "color:blue" or vh contains "color=blue" or vh contains "color:#0000ff" or vh contains "color:#00f;" -%}{%- assign y_astar = y_astar | plus: 1 -%}{%- endif -%}
          {%- endfor -%}
          {%- assign y_other = y.size | minus: y_astar -%}
          {%- assign y_height = y.size | times: 85.0 | divided_by: year_max | round: 1 %}
        <div class="cv-col" title="{{ y.name }}: {{ y.size }} papers, {{ y_astar }} A*">
          <div class="cv-col__plot">
            <span class="cv-col__cap">{{ y.size }}</span>
            <div class="cv-col__bar" style="height: {{ y_height }}%;">
              {%- if y_astar > 0 %}<span class="cv-fill-a" style="flex: {{ y_astar }} 1 0;"></span>{% endif -%}
              {%- if y_other > 0 %}<span class="cv-fill-m" style="flex: {{ y_other }} 1 0;"></span>{% endif -%}
            </div>
          </div>
          <span class="cv-col__year">{{ y.name }}</span>
        </div>
        {%- endfor %}
      </div>
      <details class="cv-table">
        <summary>Show as table</summary>
        <table>
          <tr><th>Year</th><th>Papers</th><th>A*</th></tr>
          {%- for y in pubs_by_year -%}
            {%- assign y_astar = 0 -%}
            {%- for p in y.items -%}
              {%- assign vh = p.venue | append: "" | downcase | remove: " " | remove: '"' | remove: "'" -%}
              {%- if vh contains "color:blue" or vh contains "color=blue" or vh contains "color:#0000ff" or vh contains "color:#00f;" -%}{%- assign y_astar = y_astar | plus: 1 -%}{%- endif -%}
            {%- endfor %}
          <tr><td>{{ y.name }}</td><td>{{ y.size }}</td><td>{{ y_astar }}</td></tr>
          {%- endfor %}
        </table>
      </details>
    </div>

    <div class="cv-chart">
      <div class="cv-chart__head">
        <h3 class="cv-chart__title">My role on A* papers</h3>
      </div>
      <div class="cv-share" title="First author {{ n_first }} · Last author {{ n_last }} · Co-author {{ n_mid }}">
        {%- if n_first > 0 %}<span class="cv-fill-a" style="flex: {{ n_first }} 1 0;"></span>{% endif -%}
        {%- if n_last > 0 %}<span class="cv-fill-b" style="flex: {{ n_last }} 1 0;"></span>{% endif -%}
        {%- if n_mid > 0 %}<span class="cv-fill-m" style="flex: {{ n_mid }} 1 0;"></span>{% endif -%}
      </div>
      <div class="cv-legend">
        <span><i class="cv-sw cv-fill-a"></i>First author <b>{{ n_first }}</b></span>
        <span><i class="cv-sw cv-fill-b"></i>Last author <b>{{ n_last }}</b></span>
        <span><i class="cv-sw cv-fill-m"></i>Co-author <b>{{ n_mid }}</b></span>
      </div>
    </div>

    <div class="cv-chart">
      <div class="cv-chart__head">
        <h3 class="cv-chart__title">First-author A* papers by venue</h3>
      </div>
      <div class="cv-hbar"><span class="cv-hbar__label">NeurIPS</span><span class="cv-hbar__track"><span class="cv-hbar__bar" style="width: {{ v_nips | times: 85.0 | divided_by: v_max | round: 1 }}%;"></span><span class="cv-hbar__value">{{ v_nips }}</span></span></div>
      <div class="cv-hbar"><span class="cv-hbar__label">ICLR</span><span class="cv-hbar__track"><span class="cv-hbar__bar" style="width: {{ v_iclr | times: 85.0 | divided_by: v_max | round: 1 }}%;"></span><span class="cv-hbar__value">{{ v_iclr }}</span></span></div>
      <div class="cv-hbar"><span class="cv-hbar__label">ICML</span><span class="cv-hbar__track"><span class="cv-hbar__bar" style="width: {{ v_icml | times: 85.0 | divided_by: v_max | round: 1 }}%;"></span><span class="cv-hbar__value">{{ v_icml }}</span></span></div>
      <div class="cv-hbar"><span class="cv-hbar__label">Other A*</span><span class="cv-hbar__track"><span class="cv-hbar__bar" style="width: {{ v_other | times: 85.0 | divided_by: v_max | round: 1 }}%;"></span><span class="cv-hbar__value">{{ v_other }}</span></span></div>
    </div>
  </div>
</div>

<script>
  // Match the statistics colour to the site's hyperlink colour
  (function () {
    var link = document.querySelector('.page__content a');
    if (link) document.documentElement.style.setProperty('--page-link-color', getComputedStyle(link).color);
  })();
</script>

## Grants ({{ site.grants.size }})
  <ul>{% for post in site.grants reversed %}
    {% include archive-single-cv.html %}
  {% endfor %}</ul>

## Publications ({{ site.publications.size }})
  <ul>{% for post in site.publications reversed %}
    {% include archive-single-cv.html %}
  {% endfor %}</ul>
  
## Talks ({{ site.talks.size }})
  <ul>{% for post in site.talks reversed %}
    {% include archive-single-cv.html %}
  {% endfor %}</ul>
  
## Teaching ({{ site.teaching.size }})
  <ul>{% for post in site.teaching reversed %}
    {% include archive-single-cv.html %}
  {% endfor %}</ul>