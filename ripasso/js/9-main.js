/* Percorsi e gesti. Indirizzi: #argomenti, #a-<argomento>, #teoria, #t-<domanda>, #modello, #q-<multipla>. */
const main = $('#main');
const smooth = () => (reduce() ? 'auto' : 'smooth');

function show(html, tab, top) {
  main.innerHTML = fx(html);
  $$('#tabs a').forEach(a => { const on = a.dataset.tab === tab; a.classList.toggle('on', on); if (on) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
  if (top !== false) window.scrollTo(0, 0);
  markOverflow(main);
}
function route() {
  const h = (location.hash || '#argomenti').slice(1);
  let m;
  if ((m = /^a-(.+)$/.exec(h)) && TM[m[1]]) return show(viewTopic(m[1]), 'argomenti');
  if ((m = /^q-(.+)$/.exec(h)) && QM[m[1]]) return show(viewQ(m[1]), 'modello');
  if (h === 'teoria' || ((m = /^t-(.+)$/.exec(h)) && (TQ[m[1]] || EXT.some(e => e.id === m[1])))) {
    const id = m ? m[1] : null;
    if (id) TQOPEN.add(id);
    show(viewTeoria(), 'teoria', !id);
    if (id) { const el = $('#tq-' + id); if (el) el.scrollIntoView({ block: 'start', behavior: 'auto' }); }
    return;
  }
  if (h === 'modello') return show(viewModello(), 'modello');
  return show(viewHome(), 'argomenti');
}
function go(h) { if (location.hash === h) route(); else location.hash = h; }

/* «Spiegamene uno»: un argomento non ancora riletto, di preferenza uno frequente nei fogli, mai lo stesso due volte di fila. */
function pickTopic(from) {
  let last = '';
  try { last = sessionStorage.getItem('ripasso-last') || ''; } catch (e) { /* ignora */ }
  let pool = TOP.filter(t => !on('seen', t.id) && t.id !== from && t.id !== last);
  if (!pool.length) pool = TOP.filter(t => t.id !== from && t.id !== last);
  const w = pool.map(t => 1 + Math.min(t.st.vf + t.st.mc, 20) / 4);
  let r = Math.random() * w.reduce((a, b) => a + b, 0), k = 0;
  while (k < pool.length - 1 && (r -= w[k]) > 0) k++;
  const id = pool[k].id;
  try { sessionStorage.setItem('ripasso-last', id); } catch (e) { /* ignora */ }
  return id;
}

document.addEventListener('click', ev => {
  const el = ev.target.closest('[data-act]');
  if (!el || el.tagName === 'INPUT') return;
  const act = el.dataset.act, id = el.dataset.id;

  if (act === 'pick') return go('#a-' + pickTopic(el.dataset.from || ''));
  if (act === 'seen') { const v = on('seen', id) ? 0 : 1; tick('seen', id, v); toast(v ? 'Segnato come riletto.' : 'Segno tolto.'); return route(); }

  /* un Vero/Falso reale dentro la scheda: si ridisegna solo la sua scheda */
  if (act === 'vf') {
    VST[id] = el.dataset.a;
    const card = $('#vq-' + id);
    if (card) { card.outerHTML = fx(vfCard(id)); markOverflow($('#vq-' + id)); const fb = $('#vq-' + id + ' .fb'); if (fb) fb.scrollIntoView({ block: 'nearest', behavior: smooth() }); }
    return;
  }

  /* teoria: aprire una domanda, segnare «la so», saltare a un capitolo */
  if (act === 'tog') {
    const row = $('#tq-' + id); if (!row) return;
    const open = !TQOPEN.has(id);
    if (open) TQOPEN.add(id); else TQOPEN.delete(id);
    row.classList.toggle('open', open);
    $('.tqb', row).hidden = !open;
    el.setAttribute('aria-expanded', String(open));
    if (open) markOverflow(row);
    return;
  }
  if (act === 'know') {
    const v = on('know', id) ? 0 : 1; tick('know', id, v);
    const row = $('#tq-' + id);
    if (row) { row.classList.toggle('got', !!v); el.setAttribute('aria-pressed', String(!!v)); el.setAttribute('aria-label', v ? 'La so. Tocca per togliere il segno' : 'Segna: la so'); }
    toast(v ? 'Segnata: la so.' : 'Segno tolto.');
    return;
  }
  if (act === 'jump') { const s = $('#tch-' + el.dataset.ch); if (s) s.scrollIntoView({ block: 'start', behavior: smooth() }); return; }

  /* modello: provare un'opzione o andare dritti allo svolgimento */
  if (act === 'opt') {
    S.mq[id] = { a: Number(el.dataset.i), t: Date.now() }; save();
    show(viewQ(id), 'modello', false);
    const f = $('.quest .fb'); if (f) f.scrollIntoView({ block: 'nearest', behavior: smooth() });
    return;
  }
  if (act === 'show') {
    QOPEN.add(id); S.mq[id] = S.mq[id] || { a: 0, t: Date.now() }; save();
    show(viewQ(id), 'modello', false);
    const s = $('.quest'); if (s) s.scrollIntoView({ block: 'start', behavior: smooth() });
  }
});
document.addEventListener('input', ev => {
  if (ev.target.id === 'find') { const g = $('#groups'); if (g) { g.innerHTML = fx(groupsHTML(ev.target.value)); markOverflow(g); } }
});
document.addEventListener('change', ev => {
  if (ev.target.id === 'only') { ONLY = ev.target.checked; show(viewTeoria(), 'teoria', false); }
});
window.addEventListener('hashchange', route);
route();
cloud();
