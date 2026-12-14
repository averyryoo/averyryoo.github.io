---
layout: page
title: here are some of my favourite...
bg_image: /assets/images/bg-personal.jpg
permalink: /personal
---

## <span class="section-heading">films</span>
<div class="media-grid">
  <img src="/assets/images/personal/films/about_time.jpg">
  <img src="/assets/images/personal/films/handmaiden.jpg">
  <img src="/assets/images/personal/films/theory.jpg">
  <img src="/assets/images/personal/films/truman.jpg">
  <img src="/assets/images/personal/films/incendies.jpg">
  <img src="/assets/images/personal/films/budapest.jpg">
</div>

## <span class="section-heading">albums</span>
<div class="media-grid">
  <img src="/assets/images/personal/albums/atliens.jpg">
  <img src="/assets/images/personal/albums/explorations.jpg">
  <img src="/assets/images/personal/albums/for_emma.jpg">
  <img src="/assets/images/personal/albums/kid_a.jpg">
  <img src="/assets/images/personal/albums/blonde.jpg">
  <img src="/assets/images/personal/albums/bssm.jpg">
</div>

## <span class="section-heading">places</span>
<p><strong>{{ site.data.travel.size }}</strong> countries visited.</p>

<div id="travel-map" class="travel-map-container"></div>

{% include travel-modal.html %}

<script>
  // Inject travel data from Jekyll
  window.travelData = [
    {% for country in site.data.travel %}
    {
      code: "{{ country.code }}",
      name: "{{ country.name }}",
      year: {{ country.year | default: "null" }},
      photos: [{% for photo in country.photos %}"{{ photo }}"{% unless forloop.last %}, {% endunless %}{% endfor %}],
      caption: "{{ country.caption | default: '' }}"
    }{% unless forloop.last %},{% endunless %}
    {% endfor %}
  ];
</script>
<script src="/assets/js/travel-map.js"></script>
