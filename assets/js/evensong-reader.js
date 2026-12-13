(() => {
  'use strict';
  const toggle = document.getElementById('evensong-reader-toggle');
  const sidebar = document.querySelector('.side-bar');
  if (!toggle || !sidebar) return;
  const desktop = window.matchMedia('(min-width: 50rem)');
  sidebar.id = sidebar.id || 'evensong-sidebar';
  toggle.setAttribute('aria-controls', sidebar.id);
  let open = false;
  function render() {
    document.body.classList.toggle('ev-reader-ready', desktop.matches);
    document.body.classList.toggle('ev-reader-open', desktop.matches && open);
    toggle.hidden = !desktop.matches;
    toggle.setAttribute('aria-expanded', String(desktop.matches && open));
    toggle.querySelector('span').textContent = open ? 'Masquer le sommaire' : 'Sommaire';
  }
  toggle.addEventListener('click', () => { open = !open; render(); });
  document.addEventListener('keydown', (event) => {
    if (event.key !== 'Escape' || !desktop.matches || !open) return;
    if (!sidebar.contains(document.activeElement) && document.activeElement !== toggle) return;
    open = false;
    render();
    toggle.focus();
  });
  const resize = () => {
    const focusInSidebar = sidebar.contains(document.activeElement);
    const focusOnToggle = document.activeElement === toggle;
    if (desktop.matches && focusInSidebar) open = true;
    if (!desktop.matches) open = false;
    render();
    if (!desktop.matches && focusOnToggle) document.getElementById('menu-button')?.focus();
  };
  if (desktop.addEventListener) desktop.addEventListener('change', resize);
  else desktop.addListener(resize);
  render();
})();
