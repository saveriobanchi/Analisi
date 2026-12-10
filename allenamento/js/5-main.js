/* ---------------------------------------------------------------- percorso (hash), barra, eventi */
const main = $('#main');
const TABS = [['home', 'Oggi', '#/'], ['vf', 'Vero/Falso', '#/vf'], ['mc', 'Multiple', '#/mc'], ['sim', 'Simula', '#/sim'], ['rev', 'Rivedi', '#/rev']];
function parseRoute() {
  let h = location.hash.replace(/^#\/?/, '');
  try { h = decodeURIComponent(h); } catch (e) { /* ignora */ }
  const p = h.split('/');
  switch (p[0]) {
    case 'vf': return p[1] ? { k: 'concept', g: 'vf', id: p[1] } : { k: 'vf', g: 'vf' };
    case 'mc': return p[1] ? { k: 'method', g: 'mc', id: p[1] } : { k: 'mc', g: 'mc' };
    case 'g': return { k: 'guide', g: 'mc', id: p[1] };
    case 'q': return { k: 'q', g: 'mc', id: p[1] };
    case 'play': return { k: 'play', g: SES && SES.ids[0] && EX[SES.ids[0]].k === 'vf' ? 'vf' : 'mc' };
    case 'sim': return { k: p[1] === 'run' ? 'simrun' : p[1] === 'res' ? 'simres' : 'sim', g: 'sim' };
    case 'rev': return { k: 'rev', g: 'rev' };
    case 'info': return { k: 'info', g: '' };
    default: return { k: 'home', g: 'home' };
  }
}
let CUR = { k: 'home', g: 'home' };
function paintTabs() {
  const n = wrongIds().length;
  $('#tabs').innerHTML = TABS.map(([g, t, h]) => '<a class="tab" href="' + h + '"' + (CUR.g === g ? ' aria-current="page"' : '') + '>' + t + (g === 'rev' && n ? '<span class="cnt" aria-label="' + n + ' da rivedere">' + (n > 99 ? '99+' : n) + '</span>' : '') + '</a>').join('');
}
const setHH = () => document.documentElement.style.setProperty('--hh', ($('.top').offsetHeight || 54) + 'px');
window.addEventListener('resize', setHH);
function titleOf() {
  switch (CUR.k) {
    case 'concept': return CONBY[CUR.id] ? plain(CONBY[CUR.id].t) : 'Vero/Falso';
    case 'method': return METBY[CUR.id] ? plain(METBY[CUR.id].t) : 'Multiple';
    case 'guide': return GD[CUR.id] ? plain(GD[CUR.id].t) : 'Multiple';
    case 'vf': return 'Vero/Falso'; case 'mc': return 'Multiple'; case 'sim': case 'simrun': case 'simres': return 'Simula';
    case 'rev': return 'Rivedi'; case 'info': return 'Come funziona'; case 'play': return 'Allenamento';
    default: return 'Oggi';
  }
}
function view() {
  switch (CUR.k) {
    case 'vf': return viewVF(); case 'concept': return viewConcept(CUR.id); case 'mc': return viewMC(); case 'method': return viewMethod(CUR.id);
    case 'guide': return viewGuide(CUR.id); case 'q': return viewQ(CUR.id); case 'play': return viewPlay();
    case 'sim': return viewSimSetup(); case 'simrun': return viewSimRun(); case 'simres': return viewSimRes();
    case 'rev': return viewRev(); case 'info': return viewInfo();
    default: return viewHome();
  }
}
function render(keep) {
  CUR = parseRoute();
  if (keep && (CUR.k === 'play' || CUR.k === 'simrun')) return;
  clearInterval(SIMT);
  main.innerHTML = view();
  CUR = parseRoute();
  paintTabs();
  document.title = titleOf() + ' · Allenamento Analisi 2';
  markOverflow(main);
  if (CUR.k === 'simrun') { simTick(); SIMT = setInterval(simTick, 1000); }
  if (!keep) { window.scrollTo(0, 0); main.focus({ preventScroll: true }); }
}
function rerender() { const y = window.scrollY; main.innerHTML = view(); paintTabs(); markOverflow(main); window.scrollTo(0, y); }
window.addEventListener('hashchange', () => { const nx = parseRoute(); if (nx.k !== 'play' && nx.k !== 'q') ANS = {}; render(); });

/* ---------------------------------------------------------------- eventi */
let armed = 0;
document.addEventListener('click', ev => {
  const th = ev.target.closest('button.tc'); if (th) { openTh(th.dataset.t); return; }
  const b = ev.target.closest('[data-act]'); if (!b) return;
  const a = b.dataset.act, id = b.dataset.id, v = b.dataset.v;
  switch (a) {
    case 'ans': answer(id, v); break;
    case 'next': SES.i++; rerender(); window.scrollTo(0, 0); break;
    case 'redo': startSession(SES.title, SES.ids.filter(i => !(ANS[i] && ANS[i].ok)), SES.back); break;
    case 'playc': { const c = CONBY[b.dataset.c]; startSession(plain(c.t), order(c.real), '#/vf/' + c.id); break; }
    case 'playcx': { const c = CONBY[b.dataset.c]; startSession(plain(c.t) + ' · nuovi', order(c.extra), '#/vf/' + c.id); break; }
    case 'playrule': { const c = CONBY[b.dataset.c]; startSession(plain(c.t), order(c.rules[+b.dataset.r].q), '#/vf/' + c.id); break; }
    case 'playm': { const m = METBY[b.dataset.m]; startSession(plain(m.t), order(m.tocca), '#/mc/' + m.id); break; }
    case 'due': startSession('Ripasso del giorno', dueIds().slice(0, 15), '#/rev'); break;
    case 'wrong': startSession('Rifai le sbagliate', wrongIds().slice(0, 20), '#/rev'); break;
    case 'vfsort': VFSORT = v; rerender(); break;
    case 'mcsort': MCSORT = v; rerender(); break;
    case 'gpick': if (!GPICK[id]) { GPICK[id] = v; record(id, v === rightOf(id)); rerender(); } break;
    case 'gnext': { const k = S.gp[id] || 0; S.gp[id] = Math.min(GD[id].s.length, k + 1); save();
      main.innerHTML = viewGuide(id, k); markOverflow(main);
      const el = $('#gs-' + k); if (el) el.scrollIntoView({ block: 'start', behavior: reduce() ? 'auto' : 'smooth' }); break; }
    case 'gall': S.gp[id] = GD[id].s.length; save(); rerender(); break;
    case 'gst': S.g[id] = S.g[id] === v ? 0 : v; if (!S.g[id]) delete S.g[id]; bump(); save(); rerender();
      if (S.g[id] === 'ok') toast('Guida segnata come capita.', 2000); break;
    case 'reset1': delete ANS[id]; rerender(); break;
    case 'simstart': simStart(); break;
    case 'simans': simAns(id, v); break;
    case 'simfin': simFinish(); break;
    case 'simwrong': { const ids = SIM.ids.filter(i => SIM.ans[i] !== rightOf(i)); startSession('Rifai dalla simulazione', ids, '#/sim'); break; }
    case 'reset':
      if (!armed || Date.now() - armed > 5000) { armed = Date.now(); b.textContent = 'Tocca ancora per confermare'; setTimeout(() => { if (b.isConnected) b.textContent = 'Azzera tutti i progressi'; }, 5000); break; }
      armed = 0; { const keep = Date.now(); S = blank(); S.rst = keep; S.upd = keep; try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { /* ignora */ } if (CLOUD.db) push(); toast('Progressi azzerati.'); render(); }
      break;
    default: break;
  }
});
document.addEventListener('change', ev => {
  const i = ev.target.closest('[data-pf]'); if (!i) return;
  const k = i.dataset.pf;
  S.pf[k] = i.type === 'checkbox' ? i.checked : i.value;
  save();
  if (k === 'src') rerender();
});
document.addEventListener('keydown', ev => {
  if (ev.metaKey || ev.ctrlKey || ev.altKey || ev.target.closest('input,select,textarea') || $('#dlg').open) return;
  if (CUR.k !== 'play' || !SES || SES.i >= SES.ids.length) return;
  const id = SES.ids[SES.i], k = ev.key.toLowerCase(), e = EX[id];
  if (!ANS[id]) {
    if (e.k === 'vf' && (k === 'v' || k === 'f')) answer(id, k.toUpperCase());
    else if (e.k === 'mc' && /^[1-5]$/.test(k) && +k <= e.o.length) answer(id, k);
  } else if (k === 'n' || k === 'arrowright') { SES.i++; rerender(); window.scrollTo(0, 0); }
});

/* ---------------------------------------------------------------- avvio */
setHH();
render();
cloud();
