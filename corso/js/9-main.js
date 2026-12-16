/* Navigazione: #piano, #giorno-N, #sim-N, #teoria-N, #analisi. Un solo punto che disegna la pagina. */

function parseRoute() {
  const h = (location.hash || '').replace(/^#/, '');
  const m = h.match(/^(giorno|sim|teoria)-(\d{1,2})$/);
  if (m) {
    const n = +m[2];
    if (n < 1 || n > NDAYS) return { v: 'piano' };
    if (m[1] === 'giorno') return { v: 'giorno', n };
    if (!DAYS[n] || !DAYS[n][m[1] === 'sim' ? 'sim' : 'th']) return { v: 'giorno', n };
    return { v: m[1], n };
  }
  return { v: h === 'analisi' ? 'analisi' : 'piano' };
}
function show(html) {
  const main = $('#main');
  main.innerHTML = fx(html);
  markOverflow(main);
}
let LASTV = '';
function route() {
  const r = parseRoute();
  const key = r.v + (r.n || '');
  stopClock();
  EXAMING = false;
  let html;
  if (r.v === 'piano') html = viewPiano();
  else if (r.v === 'analisi') html = viewAnalisi();
  else if (r.v === 'giorno') html = viewGiorno(r.n);
  else if (r.v === 'sim') html = showSim(r.n);
  else html = viewTeoria(r.n);
  document.body.classList.toggle('examing', EXAMING);
  $$('#tabs a').forEach(a => { const on = a.dataset.tab === (r.v === 'analisi' ? 'analisi' : 'piano'); a.classList.toggle('on', on); if (on) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
  show(html);
  if (EXAMING && r.v === 'sim') startClock(r.n);
  if (key !== LASTV) { window.scrollTo(0, 0); LASTV = key; }
}

document.addEventListener('click', e => {
  const el = e.target.closest('[data-act]');
  if (!el) return;
  const act = el.dataset.act;
  if (act === 'ana') { e.preventDefault(); ANA_ALL = el.dataset.v === 'all'; route(); return; }
  if (act.startsWith('sim-')) { if (simClick(act, el)) e.preventDefault(); return; }
  if (act.startsWith('th-')) { if (thClick(act, el)) e.preventDefault(); }
});
document.addEventListener('change', e => {
  if (e.target.name === 'ans' && EXAMING) { const m = location.hash.match(/sim-(\d+)/); if (m) answer(+m[1], e.target.value); }
});
document.addEventListener('toggle', e => { if (e.target.tagName === 'DETAILS' && e.target.open) markOverflow(e.target); }, true);
window.addEventListener('hashchange', route);
document.addEventListener('visibilitychange', () => { if (!document.hidden && EXAMING) { const m = location.hash.match(/sim-(\d+)/); if (m) tickClock(+m[1]); } });

route();
cloud();
