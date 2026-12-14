'use strict';
/* Percorsi e gesti. L'indirizzo è un nome semplice (#giorno, #diagnosi, #multiple, #m-superfici, #vf, #giro, #frecce, #formulario, #prova, #prova-run, #errori, #pronto, #esame). */
const main = $('#main');
const TAB = { diagnosi: 'giorno', formulario: 'giorno', errori: 'giorno', pronto: 'giorno', giorno: 'giorno', multiple: 'multiple', vf: 'vf', giro: 'vf', frecce: 'vf', prova: 'prova', 'prova-run': 'prova', esame: 'esame' };

/* La prova in corso si ricorda finché la scheda resta aperta, così un ricaricamento non la perde. */
const SIMKEY = 'giorno-sim';
function saveSim() { try { sessionStorage.setItem(SIMKEY, SIM ? JSON.stringify(SIM) : ''); } catch (e) { /* ignora */ } }
function loadSim() {
  try {
    const s = JSON.parse(sessionStorage.getItem(SIMKEY) || 'null');
    if (s && Array.isArray(s.ids) && s.ids.every(i => VF[i] || MCX[i]) && Date.now() - s.t0 < 6 * 3600000) SIM = s;
  } catch (e) { /* ignora */ }
}
loadSim();

function revealStep(all) {
  const art = $('.stp');
  if (!art) return;
  const gid = art.dataset.gd, g = GD[gid], walk = $('#walk');
  const upto = all ? g.s.length : Math.min(g.s.length, STEPPER.i + 1);
  while (STEPPER.i < upto) { walk.insertAdjacentHTML('beforeend', fx(stepHTML(g.s[STEPPER.i]))); STEPPER.i++; }
  markOverflow(walk);
  const act = $('#stpAct');
  if (STEPPER.i >= g.s.length) {
    if (act) act.remove();
    $('#stpEnd').innerHTML = fx(stepEnd(gid)); markOverflow($('#stpEnd'));
  } else if (act) {
    $('[data-act="next"]', act).textContent = 'Mostra il passo ' + (STEPPER.i + 1) + ' di ' + g.s.length;
    $('.what', act).textContent = 'Prima prova a dire qual è, poi tocca.';
  }
  const last = walk.lastElementChild;
  if (last) last.scrollIntoView({ block: 'nearest', behavior: reduce() ? 'auto' : 'smooth' });
}
/* A quale passo del piano appartiene la pagina: la barra in alto e il «prossimo» in fondo dipendono da questo. */
function stepOf(h) {
  if (/^m-/.test(h) || h === 'multiple') return 'mult';
  return { diagnosi: 'diag', vf: 'vf', giro: 'vf', frecce: 'vf', formulario: 'form', prova: 'prova', 'prova-run': 'prova', errori: 'err', pronto: 'pron' }[h] || '';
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
  const h = (location.hash || '#giorno').slice(1);
  if (/^m-/.test(h)) { STEPPER.i = 0; return show(viewMet(h.slice(2)), 'multiple'); }
  switch (h) {
    case 'diagnosi': return show(viewDiag(), 'giorno');
    case 'multiple': return show(viewMultiple(), 'multiple');
    case 'vf': return show(viewVF(), 'vf');
    case 'giro': return show(viewGiro(), 'vf', false);
    case 'frecce': return show(viewFrecce(), 'vf');
    case 'formulario': return show(viewFormulario(), 'giorno');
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

document.addEventListener('click', ev => {
  const el = ev.target.closest('[data-act]');
  if (!el || el.tagName === 'INPUT') return;
  const act = el.dataset.act;

  if (act === 'flag') {
    const id = el.dataset.id, v = Number(el.dataset.v), ord = orderCore(), i = ord.indexOf(id), nx = i >= 0 ? ord[i + 1] : null;
    if (flag(id) === v) { setFlag(id, 0); return route(); }
    setFlag(id, v);
    if (id === 'fr') { toast('Segnato.'); return go('#vf'); }
    toast(v === 1 ? 'Segnata: mi viene.' : 'Segnata: la riprendi dopo.');
    if (nx) return go('#m-' + nx);
    return go(MET[id] && MET[id].tier === 2 ? '#multiple' : '#giorno');
  }
  if (act === 'ss') { const id = el.dataset.id; tick('ss', id, on('ss', id) ? 0 : 1); if (on('ss', id)) toast('Segnato.'); return route(); }
  if (act === 'rv') { S.rv[el.dataset.id] = { v: 1, t: Date.now() }; save(); toast('Capito.'); return route(); }
  if (act === 'next') return revealStep(false);
  if (act === 'all') return revealStep(true);

  /* multiple a scelta: diagnosi (d), esercizi delle schede (t), prova (s) */
  if (act === 'mcpick') {
    const id = el.dataset.id, k = Number(el.dataset.k), card = el.closest('.mc'), ctx = card ? card.dataset.ctx : 't', e = MCX[id];
    if (ctx === 's') {
      SIM.ans[id] = SIM.ans[id] === k ? 0 : k; saveSim(); redrawMc(id);
      const c = $('#simcount'); if (c) c.textContent = SIM.ids.filter(i => SIM.ans[i]).length + ' risposte su ' + SIM.ids.length;
      return;
    }
    const ok = k === e.a ? 1 : 0, t = Date.now();
    S.mq[id] = { ok, a: k, t, w: ctx };
    if (ctx === 'd') {
      S.dq[id] = { ok, a: k, t }; DG.cur = id; save();
      show(viewDiag(), 'giorno', false);
      const fb = $('.fb'); if (fb) fb.scrollIntoView({ block: 'nearest', behavior: smooth() });
      return;
    }
    save(); redrawMc(id);
    const fb = document.querySelector('#mc-' + id + ' .fb'); if (fb) fb.scrollIntoView({ block: 'nearest', behavior: smooth() });
    return;
  }
  /* Vero/Falso in diagnosi */
  if (act === 'dans') {
    const id = el.dataset.id, a = el.dataset.a, ok = recVF(id, a) ? 1 : 0;
    S.dq[id] = { ok, a, t: Date.now() }; DG.cur = id; save();
    show(viewDiag(), 'giorno', false);
    const fb = $('.fb'); if (fb) fb.scrollIntoView({ block: 'nearest', behavior: smooth() });
    return;
  }
  if (act === 'dnext') { DG.cur = null; return show(viewDiag(), 'giorno'); }

  /* giro di Vero/Falso */
  if (act === 'newround') { ev.preventDefault(); ROUND.ids = []; return go('#giro'); }
  if (act === 'ans') {
    const id = ROUND.ids[ROUND.i], a = el.dataset.a;
    ROUND.res[ROUND.i] = { a }; ROUND.answered = true; recVF(id, a); save();
    show(viewGiro(), 'vf', false);
    const fb = $('.fb'); if (fb) fb.scrollIntoView({ block: 'nearest', behavior: smooth() });
    return;
  }
  if (act === 'nextq') {
    ROUND.i++; ROUND.answered = false;
    if (ROUND.i >= ROUND.ids.length) { S.rd[TODAY()] = (S.rd[TODAY()] || 0) + 1; save(); }
    return show(viewGiro(), 'vf');
  }

  /* prova completa */
  if (act === 'simstart') {
    const t = $('#simTimer');
    SIM = buildSheet(); SIM.limit = t && t.checked ? 45 * 60000 : 0; SIM.t0 = Date.now(); saveSim();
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
      el.dataset.sure = '1'; el.textContent = 'Hai lasciato ' + blank + (blank === 1 ? ' domanda' : ' domande') + ' in bianco: tocca ancora per consegnare';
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
