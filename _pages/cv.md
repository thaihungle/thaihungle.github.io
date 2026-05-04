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
<div style="background-color:LightGray">
{% assign numastar = 0  %}
{% assign numfirst = 0  %}
{% assign nips = 0  %}
{% assign iclr = 0  %}
{% assign icml = 0  %}
{% assign notastar = 0  %}
{% assign oral = 0  %}
{% assign totalp = site.publications.size  %}
{% for post in site.publications reversed %}
 {% if post.venue contains 'color:blue' %}
   {% assign numastar = numastar | plus:1 %}
{% endif %}
 {% if post.excerpt contains 'Authors: **Hung Le**' or post.excerpt contains 'Authors: **Hung Le†**' %}
   {% if post.venue contains 'NeurIPS' %}
       {% assign nips = nips | plus:1 %}
   {% endif %}
   {% if post.venue contains 'ICLR' %}
       {% assign iclr = iclr | plus:1 %}
   {% endif %}
   {% if post.venue contains 'ICML' %}
       {% assign icml = icml | plus:1 %}
   {% endif %}
   {% if post.venue contains 'color:blue' %}
       {% assign notastar = notastar | plus:1 %}
   {% endif %}
   {% if post.venue contains 'Oral' %}
       {% assign oral = oral | plus:1 %}
   {% endif %}
   {% if post.venue contains 'Spotlight' %}
       {% assign oral = oral | plus:1 %}
   {% endif %}
   {% assign numfirst = numfirst | plus:1 %}
{% endif %}
 {% endfor %}
{% assign other = notastar | minus:nips | minus:iclr | minus:icml %}
<ul>
  <li> Total number of <b>A* papers</b>: {{ numastar }} ({{ numastar | times:100 | divided_by:totalp }}%)</li>
  <li> Number of <b>first-author (or equal) papers</b>: {{ numfirst }} ({{ numfirst | times:100 | divided_by:totalp }}%):
<ul>
    <li>NeurIPS: {{ nips }} ({{ nips | times:100 | divided_by:numfirst }}%)</li>
    <li>ICLR: {{ iclr }} ({{ iclr | times:100 | divided_by:numfirst }}%)</li>
    <li>ICML: {{ icml }} ({{ icml | times:100 | divided_by:numfirst }}%)</li>
    <li>Other A*: {{ other }} ({{ other | times:100 | divided_by:numfirst }}%) </li>
    <li>Oral/Spotlight: {{ oral }} ({{ oral | times:100 | divided_by:numfirst }}%)</li>
  </ul>
</li>

</ul>
</div>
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
  
