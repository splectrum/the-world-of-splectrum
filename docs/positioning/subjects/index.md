---
layout: default
lastmod: 2026-12-28
title: "Subjects A–Z"
description: "Movements, theories and themes of importance to SPLectrum, from domain-specific languages and phenomenology to relational quantum mechanics."
---

[Home](/) > [Positioning](/positioning/) > Subjects

# Subjects A–Z

Meta subjects take a broad view: each looks at one subject across all the fields that use it.<br>
Click on the letter to expand the subjects with summaries.

{% assign subs = site.pages | where_exp: "p", "p.summary" | where_exp: "p", "p.url contains '/positioning/subjects/'" | sort_natural: "index_name" %}

{% assign metas = subs | where: "meta_subject", true %}**Meta subjects**&nbsp;&nbsp;{% for p in metas %}[{{ p.index_name }}]({{ p.url }}){% unless forloop.last %}&nbsp;· {% endunless %}{% endfor %}

{% assign letters = "A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V,W,X,Y,Z" | split: "," %}
{% for L in letters %}{% assign group = "" | split: "" %}{% for p in subs %}{% assign first = p.index_name | slice: 0 | upcase %}{% if first == L %}{% assign group = group | push: p %}{% endif %}{% endfor %}{% if group.size > 0 %}
## {{ L }}

{% for p in group %}[{{ p.index_name | replace: " ", "&nbsp;" }}]({{ p.url }}){% unless forloop.last %}&nbsp;· {% endunless %}{% endfor %}
{: .roster}

{% for p in group %}
- [{{ p.index_name }}]({{ p.url }}) · {{ p.field }}{% if p.home %}{% assign h = subs | where: "url", p.home | first %} · under [{{ h.index_name }}]({{ h.url }}){% endif %}<span class="kw">{{ p.summary | markdownify | remove: "<p>" | remove: "</p>" | strip }}</span>
{%- endfor %}
{% endif %}{% endfor %}

{% include az-collapse.html %}
