'use strict';
const controls = document.querySelector('[data-filters]');
const cards = [...document.querySelectorAll('[data-card]')];
if (controls && cards.length) {
  const search = controls.querySelector('[data-search]');
  const tag = controls.querySelector('[data-tag]');
  const result = controls.querySelector('[data-result]');
  const normalize = value => value.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().trim();
  // Build options from the rendered labels (works with all Liquid collection shapes).
  const labels = [...new Set(cards.flatMap(card => [...card.querySelectorAll('[data-label]')].map(el => el.dataset.label)))].sort((a,b)=>a.localeCompare(b,'fr'));
  tag.replaceChildren(new Option('Toutes',''),...labels.map(label=>new Option(label,label)));
  const update = () => {
    let count = 0;
    for (const card of cards) {
      const match = normalize(card.textContent).includes(normalize(search.value)) && (!tag.value || [...card.querySelectorAll('[data-label]')].some(el=>el.dataset.label===tag.value));
      card.hidden = !match;
      if (match) count++;
    }
    result.textContent = count + (count === 1 ? ' fiche' : ' fiches');
  };
  search.addEventListener('input',update);
  tag.addEventListener('change',update);
  controls.hidden = false;
  update();
}
