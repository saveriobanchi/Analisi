'use strict';
/* Percorsi e gesti. L'indirizzo è un nome semplice (#giorno, #diagnosi, #capitoli, #c-3, #domande, #vf, #giro, #frecce, #prova, #prova-run, #errori, #pronto, #esame). */
const main = $('#main');
const TAB = { giorno: 'giorno', diagnosi: 'giorno', domande: 'giorno', errori: 'giorno', pronto: 'giorno', capitoli: 'capitoli', vf: 'vf', giro: 'vf', frecce: 'vf', prova: 'prova', 'prova-run': 'prova', esame: 'esame' };

/* La prova in corso si ricorda finché la scheda resta aperta, così un ricaricamento non la perde. */
const SIMKEY = 'teoria-sim';
function saveSim() { try { sessionStorage.setItem(SIMKEY, SIM ? JSON.stringify(SIM) : ''); } catch (e) { /* ignora */ } }
function loadSim() {
  try {
    const s = JSON.parse(sessionStorage.getItem(SIMKEY) || 'null');
    if (s && Array.isArray(s.ids) && s.ids.length === 18 && s.ids.every(i => VF[i]) && Date.now() - s.t0 < 6 * 3600000) SIM = s;
  } catch (e) { /* ignora */ }
}
loadSim();

/* A quale passo del piano appartiene la pagina: la barra in alto e il «prossimo» in fondo dipendono da questo. */
function stepOf(h) {
  const m = /^c-(\d+)$/.exec(h);
  if (m) return partChs(0).includes(Number(m[1])) ? 'ca' : 'cb';
  if (h === 'capitoli') return partDone(0) ? 'cb' : 'ca';
  return { diagnosi: 'diag', domande: 'dom', vf: 'vf', giro: 'vf', frecce: 'vf', prova: 'prova', 'prova-run': 'prova', errori: 'err', pronto: 'pron' }[h] || '';
}
function show(html, tab, top) {
  const sid = stepOf((location.hash || '#giorno').slice(1));
  $('#stepbar').innerHTML = sid ? stepBar(sid) : '';
  document.body.classList.toggle('hasbar', !!sid);
  main.innerHTML = fx(html) + (sid && DONE[sid]() ? nextUp(sid) : '');
  $$('#tabs a').forEach(a => { const on = a.dataset.tab === tab; a.classList.toggle('on', on); if (on) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
  if (top !== false) window.scrollTo(0, 0);
  markOverflow(main);
  const c = $('#calc'); if (c) c.innerHTML = calcHTML();
}
function route() {
  const h = (location.hash || '#giorno').slice(1), m = /^c-(\d+)$/.exec(h);
  if (m) return show(viewCap(Number(m[1])), 'capitoli');
  switch (h) {
    case 'diagnosi': return show(viewDiag(), 'giorno');
    case 'capitoli': return show(viewCapitoli(), 'capitoli');
    case 'domande': return show(viewDomande(), 'giorno');
    case 'vf': return show(viewVF(), 'vf');
    case 'giro': return show(viewGiro(), 'vf', false);
    case 'frecce': return show(viewFrecce(), 'vf');
    case 'prova': show(viewProva(), 'prova'); return;
    case 'prova-run': {
      show(viewProvaRun(), 'prova');
      clearInterval(SIMT); SIMT = 0;
      if (SIM && SIM.limit && !SIM.res) { SIMT = setInterval(simTick, 1000); simTick(); }
      return;
    }
    case 'errori': return show(viewErrori(), 'giorno');
    case 'pronto': return show(viewPronto(), 'giorno');
    case 'esame': return show(viewEsame(), 'esame');
    default: return show(viewGiorno(), 'giorno');
  }
}
function go(h) { if (location.hash === h) route(); else location.hash = h; }
const smooth = () => (reduce() ? 'auto' : 'smooth');
const toFb = sel => { const fb = $(sel || '.fb'); if (fb) fb.scrollIntoView({ block: 'nearest', behavior: smooth() }); };

document.addEventListener('click', ev => {
  const el = ev.target.closest('[data-act]');
  if (!el || el.tagName === 'INPUT') return;
  const act = el.dataset.act;

  /* capitoli (c1..c10) e «Le frecce» (fr) */
  if (act === 'flag') {
    const id = el.dataset.id, v = Number(el.dataset.v), ord = orderCh(), n = /^c(\d+)$/.test(id) ? Number(id.slice(1)) : 0, nx = n ? ord[ord.indexOf(n) + 1] : null;
    if (flag(id) === v) { setFlag(id, 0); return route(); }
    setFlag(id, v);
    if (id === 'fr') { toast('Segnato.'); return go('#vf'); }
    toast(v === 1 ? 'Segnato: mi viene.' : 'Segnato: da riparare.');
    return go(nx ? '#c-' + nx : '#giorno');
  }
  if (act === 'ss') { const id = el.dataset.id; tick('ss', id, on('ss', id) ? 0 : 1); if (on('ss', id)) toast('Segnato.'); return route(); }
  if (act === 'rv') { S.rv[el.dataset.id] = { v: 1, t: Date.now() }; save(); toast('Capito.'); return route(); }

  /* domande di teoria: «La so» / «Da rivedere», senza ridisegnare la pagina */
  if (act === 'tq') {
    const id = el.dataset.id, v = Number(el.dataset.v);
    setTq(id, tqFlag(id) === v ? 0 : v);
    const f = tqFlag(id), card = $('#tq-' + id);
    if (card) {
      card.classList.toggle('got', f === 1); card.classList.toggle('redo', f === 2);
      const mk = $('.mk', card); if (mk) mk.textContent = f === 1 ? '✓' : f === 2 ? '↻' : '';
      $$('.vbtns .btn', card).forEach(b => b.classList.toggle('on', Number(b.dataset.v) === f));
    }
    toast(f === 1 ? 'Segnata: la so.' : f === 2 ? 'Segnata: da rivedere.' : 'Segno tolto.');
    return;
  }

  /* diagnosi */
  if (act === 'dans') {
    const id = el.dataset.id, a = el.dataset.a, ok = recVF(id, a, 'd') ? 1 : 0;
    S.dq[id] = { ok, a, t: Date.now() }; DG.cur = id; save();
    show(viewDiag(), 'giorno', false); toFb();
    return;
  }
  if (act === 'dnext') { DG.cur = null; return show(viewDiag(), 'giorno'); }

  /* «Ora tu» nelle pagine dei capitoli */
  if (act === 'tans') {
    const id = el.dataset.id; recVF(id, el.dataset.a, 't'); save(); redrawVf(id);
    toFb('#vf-' + id + ' .fb');
    return;
  }

  /* giri di Vero/Falso */
  if (act === 'newround') { ev.preventDefault(); ROUND.ids = []; return go('#giro'); }
  if (act === 'ans') {
    const id = ROUND.ids[ROUND.i], a = el.dataset.a;
    ROUND.res[ROUND.i] = { a }; ROUND.answered = true; recVF(id, a, 'r'); save();
    show(viewGiro(), 'vf', false); toFb();
    return;
  }
  if (act === 'nextq') {
    ROUND.i++; ROUND.answered = false;
    if (ROUND.i >= ROUND.ids.length) { S.rd[TODAY()] = (S.rd[TODAY()] || 0) + 1; save(); }
    return show(viewGiro(), 'vf');
  }

  /* prova di teoria */
  if (act === 'simstart') {
    const t = $('#simTimer');
    SIM = buildSheet(); SIM.limit = t && t.checked ? SIMMIN * 60000 : 0; SIM.t0 = Date.now(); saveSim();
    return go('#prova-run');
  }
  if (act === 'sv') {
    const id = el.dataset.id, a = el.dataset.a, card = $('#sq-' + id);
    SIM.ans[id] = SIM.ans[id] === a ? '' : a; saveSim();
    if (card) card.outerHTML = fx(simQ(id, SIM.ids.indexOf(id)));
    const c = $('#simcount'); if (c) c.textContent = SIM.ids.filter(i => SIM.ans[i]).length + ' risposte su ' + SIM.ids.length;
    return;
  }
  if (act === 'simfin') {
    const blank = SIM.ids.filter(i => !SIM.ans[i]).length;
    if (blank && !el.dataset.sure) {
      el.dataset.sure = '1'; el.textContent = 'Hai lasciato ' + (blank === 1 ? '1 domanda' : blank + ' domande') + ' in bianco: tocca ancora per consegnare';
      return;
    }
    clearInterval(SIMT); SIMT = 0; simFinish(); saveSim();
    return go('#prova');
  }
  if (act === 'simagain') { SIM = null; saveSim(); return go('#prova'); }

  if (act === 'calc') {
    const k = el.dataset.k; CALC[k] = Math.max(0, CALC[k] + Number(el.dataset.d));
    if (CALC.mg + CALC.ms > 7) CALC[k] = 7 - (k === 'mg' ? CALC.ms : CALC.mg);
    if (CALC.vg + CALC.vs > 6) CALC[k] = 6 - (k === 'vg' ? CALC.vs : CALC.vg);
    $('#calc').innerHTML = calcHTML();
  }
});
document.addEventListener('change', ev => {
  const t = ev.target;
  if (t.id === 'examDate') { S.exam = t.value; S.mt = Date.now(); save(); route(); }
  else if (t.id === 'startAt') { if (/^\d\d:\d\d$/.test(t.value)) { S.start = t.value; S.mt = Date.now(); save(); route(); } }
  else if (t.dataset && t.dataset.act === 'ck') { tick('ck', t.dataset.id, t.checked ? 1 : 0); show(viewPronto(), 'giorno', false); }
});
window.addEventListener('hashchange', route);
route();
cloud();
