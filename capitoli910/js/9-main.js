/* ---------------------------------------------------------------- percorso (hash), barra, eventi */
const main = $('#main');
const TABS = [['home', 'Mappa', '#/'], ['esame', 'Esame', '#/esame'], ['tools', 'Strumenti', '#/tools'], ['sim', 'Simula', '#/sim'], ['rev', 'Rivedi', '#/rev']];
function parseRoute() {
  let h = location.hash.replace(/^#\/?/, '');
  try { h = decodeURIComponent(h); } catch (e) { /* ignora */ }
  const p = h.split('/');
  switch (p[0]) {
    case 's': return SECBY[p[1]] ? { k: 'sec', g: 'home', id: p[1], st: p[2] || '' } : { k: 'home', g: 'home' };
    case 'c': return CONBY[p[1]] ? { k: 'concept', g: 'home', id: p[1] } : { k: 'home', g: 'home' };
    case 'm': return METBY[p[1]] ? { k: 'method', g: 'home', id: p[1] } : { k: 'home', g: 'home' };
    case 'g': return GD[p[1]] ? { k: 'guide', g: 'home', id: p[1] } : { k: 'home', g: 'home' };
    case 'q': return EX[p[1]] && EX[p[1]].k === 'mc' ? { k: 'q', g: 'home', id: p[1] } : { k: 'home', g: 'home' };
    case 'play': return { k: 'play', g: 'home' };
    case 'sim': return { k: p[1] === 'run' ? 'simrun' : p[1] === 'res' ? 'simres' : 'sim', g: 'sim' };
    case 'rev': return { k: 'rev', g: 'rev' };
    case 'esame': return { k: 'esame', g: 'esame' };
    case 'tools': return { k: 'tools', g: 'tools' };
    case 't': return TOOLS[p[1]] ? { k: 'tool', g: 'tools', id: p[1] } : { k: 'tools', g: 'tools' };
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
function defaultStage(s) { for (const [g] of STAGES) { const p = stageProg(s, g); if (p.tot && p.state !== 'done') return g; } return 't'; }
function titleOf() {
  switch (CUR.k) {
    case 'sec': return 'Sezione ' + CUR.id + (CUR.st ? ' · ' + STNAME[CUR.st] : '');
    case 'concept': return plain(CONBY[CUR.id].t);
    case 'method': return plain(METBY[CUR.id].t);
    case 'guide': return plain(GD[CUR.id].t);
    case 'q': return 'Multipla, sezione ' + EX[CUR.id].sec;
    case 'tools': return 'Strumenti'; case 'tool': return TOOLS[CUR.id].n;
    case 'esame': return 'Esame'; case 'sim': case 'simrun': case 'simres': return 'Simula';
    case 'rev': return 'Rivedi'; case 'info': return 'Come funziona'; case 'play': return 'Allenamento';
    default: return 'Mappa';
  }
}
function lastLabel() {
  switch (CUR.k) {
    case 'sec': return 'Sezione ' + CUR.id + ' · ' + STNAME[CUR.st || defaultStage(SECBY[CUR.id])];
    case 'concept': return 'Vero/Falso · ' + plain(CONBY[CUR.id].t);
    case 'method': return 'Metodo · ' + plain(METBY[CUR.id].t);
    case 'guide': return 'Esempio svolto · ' + plain(GD[CUR.id].t);
    case 'q': return 'Quesito della sezione ' + EX[CUR.id].sec;
    case 'tool': return 'Strumento · ' + TOOLS[CUR.id].n;
    default: return null;
  }
}
function view() {
  switch (CUR.k) {
    case 'sec': return viewSection(CUR.id, CUR.st || defaultStage(SECBY[CUR.id]));
    case 'concept': return viewConcept(CUR.id); case 'method': return viewMethod(CUR.id);
    case 'guide': return viewGuide(CUR.id); case 'q': return viewQ(CUR.id); case 'play': return viewPlay();
    case 'sim': return viewSimSetup(); case 'simrun': return viewSimRun(); case 'simres': return viewSimRes();
    case 'rev': return viewRev(); case 'esame': return viewEsame(); case 'info': return viewInfo();
    case 'tools': return viewTools(); case 'tool': return viewTool(CUR.id);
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
  document.title = titleOf() + ' · Cap. 9 e 10';
  markOverflow(main);
  if (CUR.k === 'simrun') { simTick(); SIMT = setInterval(simTick, 1000); }
  if (!keep) {
    window.scrollTo(0, 0); main.focus({ preventScroll: true });
    const lb = lastLabel();
    if (lb && (!S.last || S.last.h !== location.hash)) { S.last = { h: location.hash, t: lb }; save(); }
  }
}
function rerender() { const y = window.scrollY; main.innerHTML = view(); paintTabs(); markOverflow(main); window.scrollTo(0, y); }
window.addEventListener('hashchange', () => { const nx = parseRoute(); if (nx.k !== 'play' && nx.k !== 'q') ANS = {}; render(); });

/* ---------------------------------------------------------------- eventi */
let armed = 0;
document.addEventListener('click', ev => {
  const th = ev.target.closest('button.tc'); if (th) { openTh(th.dataset.t); return; }
  const b = ev.target.closest('[data-act]'); if (!b) return;
  const a = b.dataset.act, id = b.dataset.id, v = b.dataset.v, k = b.dataset.k;
  switch (a) {
    case 'ans': answer(id, v); break;
    case 'next': SES.i++; rerender(); window.scrollTo(0, 0); break;
    case 'redo': startSession(SES.title, SES.ids.filter(i => !(ANS[i] && ANS[i].ok)), SES.back); break;
    case 'playc': { const c = CONBY[b.dataset.c]; startSession(plain(c.t), order(c.real.length ? c.real : c.extra), '#/c/' + c.id); break; }
    case 'playcx': { const c = CONBY[b.dataset.c]; startSession(plain(c.t) + ' · nuovi', order(c.extra), '#/c/' + c.id); break; }
    case 'playrule': { const c = CONBY[b.dataset.c]; startSession(plain(c.t), order(c.rules[+b.dataset.r].q), '#/c/' + c.id); break; }
    case 'playm': { const m = METBY[b.dataset.m]; startSession(plain(m.t), order(m.tocca), '#/m/' + m.id); break; }
    case 'playmn': { const m = METBY[b.dataset.m]; startSession(plain(m.t) + ' · nuovi', order(m.nuovi), '#/m/' + m.id); break; }
    case 'plays': { const s = SECBY[b.dataset.n]; startSession('Sezione ' + s.n + ' · multiple' + (b.dataset.w === 'new' ? ' nuove' : ''), order(b.dataset.w === 'new' ? s.mcNew : s.tocca), '#/s/' + s.n + '/m'); break; }
    case 'due': startSession('Ripasso del giorno', dueIds().slice(0, 15), '#/rev'); break;
    case 'wrong': startSession('Rifai le sbagliate', wrongIds().slice(0, 20), '#/rev'); break;
    case 'gpick': if (!GPICK[id]) { GPICK[id] = v; record(id, v === rightOf(id)); rerender(); } break;
    case 'gnext': { const n0 = S.gp[id] || 0; S.gp[id] = Math.min(GD[id].s.length, n0 + 1); save();
      main.innerHTML = viewGuide(id, n0); markOverflow(main);
      const el = $('#gs-' + n0); if (el) el.scrollIntoView({ block: 'start', behavior: reduce() ? 'auto' : 'smooth' }); break; }
    case 'gall': S.gp[id] = GD[id].s.length; save(); rerender(); break;
    case 'gst': S.g[id] = S.g[id] === v ? 0 : v; bump(); save(); rerender();
      if (S.g[id] === 'ok') toast('Guida segnata come capita.', 2000); break;
    case 'tseen': S.t[b.dataset.n] = S.t[b.dataset.n] ? 0 : 1; bump(); save(); rerender(); if (S.t[b.dataset.n]) toast('Teoria segnata come letta.', 2000); break;
    case 'erev': REV[k] = 1; rerender(); break;
    case 'ehide': REV[k] = 0; rerender(); break;
    case 'emark': S.k[k] = S.k[k] === v ? 0 : v; bump(); save(); rerender(); break;
    case 'orev': REV['o' + id] = 1; rerender(); break;
    case 'ohide': REV['o' + id] = 0; rerender(); break;
    case 'omark': S.o[id] = S.o[id] === v ? 0 : v; bump(); save(); rerender(); if (S.o[id] === 'ok') toast('Domanda segnata come sapendola.', 2000); break;
    case 'reset1': delete ANS[id]; rerender(); break;
    case 'tnode': treeStep(b.dataset.tool, +b.dataset.i); rerender(); break;
    case 'tback': { const st = TREES[b.dataset.tool]; if (st) st.path.pop(); rerender(); break; }
    case 'tjump': { const st = TREES[b.dataset.tool]; if (st) st.path = st.path.slice(0, +b.dataset.i); rerender(); break; }
    case 'refsel': REFSEL = +b.dataset.i; rerender(); break;
    case 'comppre': TV.composta = Object.assign({}, COMP_PRE[+b.dataset.i][1]); rerender(); break;
    case 'simstart': simStart(); break;
    case 'simans': simAns(id, v); break;
    case 'simfin': simFinish(); break;
    case 'simwrong': { const ids = SIM.ids.filter(i => SIM.ans[i] !== rightOf(i)); startSession('Rifai dalla simulazione', ids, '#/sim'); break; }
    case 'reset':
      if (!armed || Date.now() - armed > 5000) { armed = Date.now(); b.textContent = 'Tocca ancora per confermare'; setTimeout(() => { if (b.isConnected) b.textContent = 'Azzera tutti i progressi'; }, 5000); break; }
      armed = 0; { const keep = Date.now(); S = blank(); S.rst = keep; S.upd = keep; try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { /* ignora */ }
        Object.keys(REV).forEach(x => delete REV[x]); Object.keys(KCS).forEach(x => delete KCS[x]); Object.keys(TREES).forEach(x => delete TREES[x]); Object.keys(TV).forEach(x => delete TV[x]); GPICK = {};
        if (CLOUD.db) push(); toast('Progressi azzerati.'); render(); }
      break;
    default: break;
  }
});
function onField(ev) {
  const t = ev.target.closest('[data-tv]'); if (t) { toolInput(t); return; }
  const c = ev.target.closest('[data-kc]'); if (c) { const arr = KCS[c.dataset.id] || (KCS[c.dataset.id] = []); arr[+c.dataset.kc] = c.checked; return; }
  const i = ev.target.closest('[data-pf]'); if (!i || ev.type !== 'change') return;
  const k = i.dataset.pf;
  S.pf[k] = i.type === 'checkbox' ? i.checked : i.value;
  save();
  if (k === 'src') rerender();
}
document.addEventListener('input', onField);
document.addEventListener('change', onField);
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
