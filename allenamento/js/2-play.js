/* ---------------------------------------------------------------- il quesito: scheda, risposta, spiegazione */
let ANS = {};                                  // risposte date in questa visita: id -> {v, ok}
const rightOf = id => String(EX[id].a);
const thBtns = e => e.th && e.th.length ? '<p class="small" style="margin:.8rem 0 0">Teoria usata: ' + e.th.map((k, i) =>
  '<button type="button" class="tc" data-t="' + esc(k) + '"><b>' + (i + 1) + '</b>' + esc(TH[k].n) + '</button>').join(' ') + '</p>' : '';
function solHTML(e) {
  let h = '<div class="sol">';
  if (e.idea) h += '<p class="idea"><span class="lab">Come si imposta</span>' + fx(e.idea) + '</p>';
  h += '<ol class="steps">' + e.st.map((x, i) => '<li>' + fx(x) + (e.n && e.n[i] ? '<p class="why"><b>Perché.</b> ' + fx(e.n[i]) + '</p>' : '') + '</li>').join('') + '</ol>';
  h += '<p class="res">' + fx(e.res) + '</p>';
  if (e.r) h += '<p class="rem"><span class="lab">Da ricordare</span>' + fx(e.r) + '</p>';
  if (e.trap) h += '<p class="trap"><span class="lab">Errore tipico</span>' + fx(e.trap) + '</p>';
  return h + thBtns(e) + '</div>';
}
function ruleHTML(c, ri) {
  const r = c.rules[ri];
  return '<div class="rule"><div class="v"><span class="rl">È vero che</span>' + fx(r.v) + '</div>'
    + (r.f ? '<div class="f"><span class="rl">È falso quando</span>' + fx(r.f) + '</div>' : '')
    + '<div class="w"><span class="rl">Perché</span>' + fx(r.w) + '</div></div>';
}
function explainHTML(id) {
  const e = EX[id];
  if (e.k === 'vf') {
    const ref = CID[id], c = CONBY[ref[0]];
    let h = '<p class="small" style="margin:1rem 0 .3rem">Concetto: <a href="#/vf/' + c.id + '">' + fx(c.t) + '</a> (sezione ' + c.sec + ')</p>';
    h += ref[1] >= 0 ? ruleHTML(c, ref[1]) : '<div class="key"><span class="lab">Il punto chiave</span>' + fx(c.key) + '</div>';
    return h + '<details class="more"><summary>Lo svolgimento di questo quesito</summary>' + solHTML(e) + '</details>';
  }
  const m = METBY[MOF[id]];
  let h = solHTML(e);
  h += '<p class="small" style="margin-top:1rem">Metodo: <a href="#/mc/' + m.id + '">' + fx(m.t) + '</a>' + (GD[id] ? ' · <a href="#/g/' + id + '">Apri la guida passo per passo</a>' : '') + '</p>';
  return h;
}
function qHead(id) {
  const e = EX[id], real = isReal(id);
  return '<div class="meta"><span class="tag ' + e.k + '">' + (e.k === 'vf' ? 'Vero/Falso' : 'Multipla') + '</span>'
    + (real ? '<span class="tag real">Quesito reale</span><span>' + esc(srcLabel(id)) + '</span>' : '<span class="tag">Nuovo, per allenarti</span>') + '</div>';
}
/* st: {v, ok} se già risposto; o.sim: nessun verdetto (simulazione), o.sel: risposta scelta */
function qcard(id, st, o) {
  o = o || {};
  const e = EX[id], vf = e.k === 'vf', right = rightOf(id), sel = o.sel;
  let h = '<article class="qc" id="qc-' + id + '" data-id="' + id + '">' + (o.nohead ? '' : qHead(id)) + '<div class="qt">' + fx(e.q) + '</div>';
  if (vf) {
    h += '<div class="vfrow" role="group" aria-label="Risposta">' + ['V', 'F'].map(v => {
      let c = 'vfb';
      if (st) { if (v === right) c += ' right'; else if (st.v === v) c += ' wrong'; } else if (sel === v) c += ' sel';
      return '<button type="button" class="' + c + '" data-act="' + (o.sim ? 'simans' : 'ans') + '" data-id="' + id + '" data-v="' + v + '"' + (st ? ' disabled' : '') + '>' + (v === 'V' ? 'Vero' : 'Falso') + '</button>';
    }).join('') + '</div>';
    if (!st) h += '<button type="button" class="skipq' + (o.sim && sel === '-' ? ' sel' : '') + '" data-act="' + (o.sim ? 'simans' : 'ans') + '" data-id="' + id + '" data-v="-">' + (o.sim ? 'Non rispondo' : 'Non lo so') + '</button>';
  } else {
    h += '<div class="opts" role="group" aria-label="Opzioni">' + e.o.map((x, i) => {
      const v = String(i + 1); let c = 'opt', tag = '';
      if (st) {
        if (v === right) { c += ' right'; tag = '<span class="tg">Risposta giusta</span>'; }
        else if (st.v === v) { c += ' wrong'; tag = '<span class="tg">La tua risposta</span>'; }
      } else if (sel === v) c += ' sel';
      return '<button type="button" class="' + c + '" data-act="' + (o.sim ? 'simans' : 'ans') + '" data-id="' + id + '" data-v="' + v + '"' + (st ? ' disabled' : '') + '><span class="n">' + v + '</span><span class="c">' + fx(x) + tag + '</span></button>';
    }).join('') + '</div>';
    if (!st) h += '<button type="button" class="skipq' + (o.sim && sel === '-' ? ' sel' : '') + '" data-act="' + (o.sim ? 'simans' : 'ans') + '" data-id="' + id + '" data-v="-">' + (o.sim ? 'Non rispondo' : 'Non lo so') + '</button>';
  }
  if (st) {
    const word = vf ? (right === 'V' ? 'Vero' : 'Falso') : 'opzione ' + right;
    h += st.v === '-' ? (o.simres ? '<div class="verdict skip">In bianco<span>La risposta era: ' + word + '. Non perdi punti, ma non ne guadagni.</span></div>'
      : '<div class="verdict skip">Saltata<span>La risposta era: ' + word + '. La conti come da rivedere.</span></div>')
      : st.ok ? '<div class="verdict ok">Giusto<span>' + (vf ? 'Era ' + word + '.' : 'Era l’opzione ' + right + '.') + '</span></div>'
        : '<div class="verdict bad">Sbagliato<span>La risposta giusta è: ' + word + '.</span></div>';
    if (!o.noexplain) h += o.fold ? '<details class="more"><summary>Spiegazione e svolgimento</summary>' + explainHTML(id) + '</details>' : explainHTML(id);
  }
  return h + '</article>';
}
function answer(id, v) {
  if (ANS[id]) return;
  const ok = v !== '-' && v === rightOf(id);
  ANS[id] = { v, ok };
  record(id, ok);
  const el = $('#qc-' + id);
  if (el) { el.outerHTML = qcard(id, ANS[id]); const n = $('#qc-' + id); if (n) { markOverflow(n); const vd = $('.verdict', n); if (vd) vd.scrollIntoView({ block: 'nearest', behavior: reduce() ? 'auto' : 'smooth' }); } }
  const nx = $('[data-act="next"]'); if (nx) nx.hidden = false;
  const rt = $('[data-act="reset1"]'); if (rt) rt.hidden = false;
  paintTabs();
}

/* ---------------------------------------------------------------- sessione di allenamento */
let SES = null;
function startSession(title, ids, back) {
  if (!ids.length) { toast('Non ci sono quesiti da fare qui.'); return; }
  SES = { title, ids, i: 0, back: back || '#/', wrong: [] };
  ANS = {};
  location.hash = '#/play';
}
function viewPlay() {
  if (!SES) { location.hash = '#/'; return ''; }
  const n = SES.ids.length;
  if (SES.i >= n) {
    const ok = SES.ids.filter(i => ANS[i] && ANS[i].ok).length, bad = SES.ids.filter(i => !(ANS[i] && ANS[i].ok));
    return '<div class="col"><div class="card endcard"><span class="tag ' + (ok === n ? 'ok' : 'warn') + '">' + esc(SES.title) + '</span><b>' + ok + '/' + n + '</b><p class="lead" style="margin:0 auto">' +
      (ok === n ? 'Tutte giuste. Le trovi di nuovo tra qualche giorno, quando il ripasso le richiede.' : bad.length === 1 ? 'Ne resta una da rifare.' : 'Ne restano ' + bad.length + ' da rifare: ripassarle subito è il modo più rapido per fissarle.') + '</p></div>'
      + '<div class="row" style="margin:1rem 0">' + (bad.length ? '<button class="btn" data-act="redo">Rifai le sbagliate (' + bad.length + ')</button>' : '')
      + '<a class="btn sec" href="' + SES.back + '">Torna indietro</a><a class="btn ghost" href="#/">Oggi</a></div></div>';
  }
  const id = SES.ids[SES.i], st = ANS[id];
  return '<div class="col"><p class="crumb"><a href="' + SES.back + '">← ' + esc(SES.title) + '</a></p>'
    + '<div class="pbar"><span>' + (SES.i + 1) + ' di ' + n + '</span><div class="meter"><i style="width:' + pct(SES.i / n) + '%"></i></div></div>'
    + qcard(id, st)
    + '<div class="row"><button type="button" class="btn" data-act="next"' + (st ? '' : ' hidden') + '>' + (SES.i + 1 === n ? 'Vedi il risultato' : 'Avanti') + '</button></div></div>';
}

/* ---------------------------------------------------------------- finestra della teoria */
function openTh(k) {
  const t = TH[k]; if (!t) return;
  $('#dlgT').textContent = t.n; $('#dlgS').textContent = 'Sezione ' + t.s; $('#dlgB').innerHTML = fx(t.h);
  const d = $('#dlg'); if (typeof d.showModal === 'function') d.showModal(); else d.setAttribute('open', '');
  markOverflow($('#dlgB'));
}
$('#dlgX').addEventListener('click', () => { const d = $('#dlg'); if (d.close) d.close(); else d.removeAttribute('open'); });
$('#dlg').addEventListener('click', e => { if (e.target === e.currentTarget && e.currentTarget.close) e.currentTarget.close(); });
