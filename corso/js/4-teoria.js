/* La lezione del giorno: un passo alla volta, con i quesiti reali dentro il testo. */

/* un quesito reale dentro la lezione: prima l'enunciato, poi lo svolgimento a richiesta */
function rqCard(id) {
  const b = BANK[id];
  return '<div class="rqc"><p class="rqh">' + kindName(b.k) + ' · ' + b.src + '</p><div class="qtext">' + b.q + '</div>' + optRows(b, null, false)
    + '<details class="rv"><summary>Mostra lo svolgimento</summary><div class="pa">' + optRows(b, null, true) + '<div class="expl">' + solHTML(b) + '</div></div></details></div>';
}
const stepBody = st => st.h.replace(/<div class="rq" data-q="([^"]+)"><\/div>/g, (_, id) => rqCard(id));

function viewTeoria(n) {
  const th = DAYS[n].th, steps = th.steps, tot = steps.length, t = S.th[n] || {};
  const i = Math.max(0, Math.min(tot - 1, t.i || 0)), last = i === tot - 1, done = thDone(n);
  const seg = steps.map((s, k) => '<li><button type="button" class="sg' + (k < i || (done && k <= i) ? ' pas' : '') + (k === i ? ' cur' : '') + '" data-act="th-go" data-i="' + k + '" aria-label="Passo ' + (k + 1) + ': ' + plain(s.t) + '"' + (k === i ? ' aria-current="step"' : '') + '></button></li>').join('');
  return '<nav class="crumbs" aria-label="Percorso"><a href="#piano">Piano</a><span aria-hidden="true">/</span><a href="#giorno-' + n + '">Giorno ' + n + '</a><span aria-hidden="true">/</span><span>Lezione</span></nav>'
    + '<header class="lh tm' + TEMA(n) + '"><p class="kick">Giorno ' + n + ' · circa ' + th.min + ' minuti</p><h1>' + th.t + '</h1>'
    + '<p class="from"><b>Da dove parti.</b> ' + th.parte + '</p>'
    + '<ol class="steps-bar" aria-label="Passi della lezione">' + seg + '</ol><p class="stp">Passo <b>' + (i + 1) + '</b> di ' + tot + '</p></header>'
    + '<article class="lesson" id="lesson"><h2 class="lt" id="lt" tabindex="-1">' + steps[i].t + '</h2>' + stepBody(steps[i]) + '</article>'
    + (last ? '<section class="card endc"><h2 class="sh">Alla fine della lezione</h2><p>' + th.dopo + '</p>'
      + (done ? '<p class="okk">Lezione segnata come fatta.</p>' : '<button type="button" class="btn primary big" data-act="th-done" data-n="' + n + '">Segna la lezione come fatta</button>')
      + '<div class="row"><a class="btn" href="#giorno-' + n + '">Torna al giorno</a>' + (DAYS[n].sim && !simDone(n) ? '<a class="btn" href="#sim-' + n + '">Vai alla simulazione</a>' : '') + '</div></section>' : '')
    + '<div class="lnav"><button type="button" class="btn" data-act="th-prev"' + (i === 0 ? ' disabled' : '') + '>Passo precedente</button>'
    + (last ? '' : '<button type="button" class="btn primary" data-act="th-next">Passo successivo</button>') + '</div>';
}
function goStep(n, i) {
  const tot = DAYS[n].th.steps.length;
  setTh(n, { i: Math.max(0, Math.min(tot - 1, i)) });
  route();
  const h = $('#lt'); if (h) { h.focus({ preventScroll: true }); const hd = $('.lh'); if (hd) hd.scrollIntoView({ block: 'start', behavior: reduce() ? 'auto' : 'smooth' }); }
}
function thClick(act, el) {
  const n = +(el.dataset.n || (location.hash.match(/(\d+)$/) || [])[1]), t = S.th[n] || {};
  if (act === 'th-go') { goStep(n, +el.dataset.i); return true; }
  if (act === 'th-prev') { goStep(n, (t.i || 0) - 1); return true; }
  if (act === 'th-next') { goStep(n, (t.i || 0) + 1); return true; }
  if (act === 'th-done') { setTh(n, { done: true }); toast('Lezione fatta. Può bastare per oggi.'); route(); return true; }
  return false;
}
