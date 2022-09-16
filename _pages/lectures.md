---
layout: archive
title: "Lecture Notes"
permalink: /lectures/
author_profile: true
---

{% if author.googlescholar %}
  You can also find my articleFR CV4s on <u><a href="{{author.googlescholar}}">my Google Scholar profile</a>.</u>
{% endif %}

{% include base_path %}

{% for post in site.lectures reversed %}
  {% include archive-single.html %}
{% endfor %}
