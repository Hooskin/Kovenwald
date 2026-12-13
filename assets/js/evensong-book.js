(() => {
  'use strict';
  const body = document.body;
  const drawer = document.getElementById('ev-drawer');
  const handle = document.getElementById('ev-drawer-handle');
  const close = document.getElementById('ev-drawer-close');
  const shade = document.querySelector('.ev-drawer-shade');
  const page = document.querySelector('.ev-book-page');
  const main = document.getElementById('main-content');
  const nav = document.getElementById('ev-book-nav');
  const query = document.getElementById('ev-book-query');
  const results = document.getElementById('ev-search-results');
  const status = document.getElementById('ev-search-status');
  if (!drawer || !handle || !close || !page || !main || !nav || !query || !results || !status) return;
  const links = Array.from(nav.querySelectorAll('a[href^="#"]'));
  const desktopLinks = Array.from(document.querySelectorAll('#ev-astral-desktop-nav a[href^="#"]'));
  const sections = links.map(link => ({link, heading: document.getElementById(link.hash.slice(1))})).filter(s => s.heading);
  let opened = false;
  function setOpen(value, restoreFocus = true) {
    opened = value;
    body.classList.toggle('ev-drawer-open', value);
    handle.setAttribute('aria-expanded', String(value));
    handle.setAttribute('aria-label', value ? 'Fermer le sommaire' : 'Ouvrir le sommaire');
    drawer.inert = !value;
    drawer.setAttribute('aria-hidden', String(!value));
    page.inert = value;
    if (value) close.focus({preventScroll:true});
    else if (restoreFocus) handle.focus({preventScroll:true});
  }
  handle.hidden = false;
  close.hidden = false;
  query.closest('.ev-book-search').hidden = false;
  body.classList.add('ev-drawer-ready');
  setOpen(false, false);
  handle.addEventListener('click', () => setOpen(!opened));
  close.addEventListener('click', () => setOpen(false));
  shade.addEventListener('click', () => setOpen(false));
  document.addEventListener('keydown', e => {
    if (!opened) return;
    if (e.key === 'Escape') { e.preventDefault(); setOpen(false); return; }
    if (e.key !== 'Tab') return;
    const focusable = [handle, ...drawer.querySelectorAll('button:not([hidden]),input,a[href]')].filter(el => el.getClientRects().length);
    const first = focusable[0], last = focusable[focusable.length - 1];
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
  });
  drawer.addEventListener('click', e => {
    const link = e.target.closest('a[href^="#"]');
    if (!link || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey || e.button !== 0) return;
    const target = document.getElementById(decodeURIComponent(link.hash.slice(1)));
    if (!target) return;
    e.preventDefault();
    setOpen(false, false);
    history.pushState(null, '', link.hash);
    target.setAttribute('tabindex','-1');
    target.focus({preventScroll:true});
    target.scrollIntoView({block:'start', behavior:'instant'});
    updateActive();
  });
  let scheduled = false;
  function updateActive() {
    scheduled = false;
    let active = sections[0];
    const cutoff = Math.max(130, Math.min(180, window.innerHeight * .25));
    for (const section of sections) {
      if (section.heading.getBoundingClientRect().top <= cutoff) active = section;
      else break;
    }
    if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 3) active = sections[sections.length - 1];
    for (const section of sections) {
      if (section === active) section.link.setAttribute('aria-current','location');
      else section.link.removeAttribute('aria-current');
    }
    for (const link of desktopLinks) {
      if (active && link.hash === active.link.hash) link.setAttribute('aria-current','location');
      else link.removeAttribute('aria-current');
    }
  }
  function scheduleActive() { if (!scheduled) { scheduled = true; requestAnimationFrame(updateActive); } }
  window.addEventListener('scroll', scheduleActive, {passive:true});
  window.addEventListener('resize', scheduleActive);
  window.addEventListener('hashchange', scheduleActive);
  const normalize = value => value.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/œ/g,'oe').trim();
  const index = [];
  let record = null;
  for (const element of main.children) {
    if (/^H[1-6]$/.test(element.tagName) && element.id) {
      if (element.id === 'accueil') { record = null; continue; }
      record = {id:element.id, title:element.textContent.trim(), text:''};
      index.push(record);
    } else if (record && element.tagName !== 'FOOTER') record.text += ' ' + element.textContent;
  }
  query.addEventListener('input', () => {
    const terms = normalize(query.value).split(/\s+/).filter(Boolean);
    results.replaceChildren();
    if (!terms.length) { status.textContent = ''; return; }
    const matches = index.map(r => {
      const title = normalize(r.title), text = normalize(r.text);
      return {r, score:terms.every(t => title.includes(t) || text.includes(t)) ? terms.reduce((n,t)=>n+(title.includes(t)?3:1),0) : 0};
    }).filter(x=>x.score).sort((a,b)=>b.score-a.score);
    status.textContent = matches.length ? matches.length + (matches.length === 1 ? ' résultat' : ' résultats') : 'Aucun résultat';
    for (const {r} of matches) {
      const li = document.createElement('li');
      const a = document.createElement('a');
      a.href = '#' + encodeURIComponent(r.id);
      a.textContent = r.title;
      li.append(a); results.append(li);
    }
  });
  updateActive();
})();
