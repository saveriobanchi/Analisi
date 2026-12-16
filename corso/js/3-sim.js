/* La simulazione: stessa forma del compito del 16 dicembre (quesito a una pagina, navigazione, riepilogo, consegna). Si può interrompere e riprendere. */

const LIMIT_MIN = 120;                      // due ore: il tempo reale dello scritto, come lo ha dato lo studente
let EXAMING = false, CLOCK = 0;
const EXAM_ON = () => EXAMING;
const maxTxt = k => num(maxOf(k).toFixed(2));
const ansOf = (n, id) => ((S.sims[n] || {}).ans || {})[id];
const hasAns = (n, id) => { const a = ansOf(n, id); return a != null && a !== ''; };
const deadline = n => { const s = S.sims[n]; return s && s.lim ? s.t0 + LIMIT_MIN * 60000 : 0; };
const mmss = ms => { const s = Math.max(0, Math.ceil(ms / 1000)), h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60); return (h ? h + ':' + String(m).padStart(2, '0') : String(m).padStart(2, '0')) + ':' + String(s % 60).padStart(2, '0'); };
const durTxt = ms => { const m = Math.max(1, Math.round(ms / 60000)); return m < 60 ? m + ' min' : Math.floor(m / 60) + ' h' + (m % 60 ? ' ' + (m % 60) + ' min' : ''); };

/* ---------------------------------------------------------------- prima di cominciare */
function viewSimIntro(n) {
  const d = DAYS[n].sim;
  return '<nav class="crumbs" aria-label="Percorso"><a href="#piano">Piano</a><span aria-hidden="true">/</span><a href="#giorno-' + n + '">Giorno ' + n + '</a><span aria-hidden="true">/</span><span>Simulazione</span></nav>'
    + '<header class="hero"><p class="kick">Giorno ' + n + '</p><h1>' + d.t + '</h1><p class="lead">' + d.forma + '</p></header>'
    + '<section class="card rules"><h2 class="sh">Come funziona</h2><ul class="rl">'
    + '<li><b>13 domande,</b> una per pagina: 6 Vero/Falso e 7 multiple a quattro opzioni.</li>'
    + '<li><b>Vero/Falso:</b> giusta +1, sbagliata −1, in bianco 0.</li>'
    + '<li><b>Multiple:</b> giusta +3, sbagliata −1, in bianco 0.</li>'
    + '<li><b>Massimo 27 punti.</b> La soglia stampata sui fogli è ' + THR + '.</li>'
    + '<li>Puoi saltare, tornare indietro e contrassegnare una domanda. Il riepilogo finale dice quali sono ancora senza risposta.</li></ul>'
    + '<p class="tip">Se resti in dubbio su una multipla, ricorda che una risposta sbagliata toglie 1 punto e una lasciata in bianco ne toglie 0.</p></section>'
    + '<section class="card opt"><label class="chk"><input type="checkbox" id="lim"><span class="bx2" aria-hidden="true"></span><span><b>Con il cronometro.</b> Due ore, il tempo che hai davvero allo scritto. Se ne usi meno, il risultato ti dice quanto. Puoi lasciarlo spento.</span></label></section>'
    + '<div class="row"><button type="button" class="btn primary big" data-act="sim-start" data-n="' + n + '">' + 'Comincia la simulazione' + '</button><a class="btn" href="#giorno-' + n + '">Non adesso</a></div>';
}

/* ---------------------------------------------------------------- un quesito, come sul foglio */
const examOpts = (b, n) => {
  const chosen = ansOf(n, b.id);
  const items = b.k === 'vf' ? [['V', '', 'Vero'], ['F', '', 'Falso']] : b.o.map((o, i) => [String(i + 1), (i + 1) + '.', o]);
  return '<div class="opts' + (b.k === 'vf' ? ' vfo' : '') + '" role="radiogroup" aria-label="Risposte">' + items.map(([v, nm, label]) =>
    '<label class="op' + (String(chosen) === v ? ' sel' : '') + '"><input type="radio" name="ans" value="' + v + '"' + (String(chosen) === v ? ' checked' : '') + '><span class="rad" aria-hidden="true"></span>'
    + (nm ? '<span class="on">' + nm + '</span>' : '') + '<span class="ot">' + label + '</span></label>').join('') + '</div>';
};
function gridHTML(n) {
  const s = simOf(n), ids = DAYS[n].sim.ids;
  return ids.map((id, i) => '<button type="button" class="qb' + (hasAns(n, id) ? ' ans' : '') + (s.flag && s.flag[id] ? ' flag' : '') + (s.st === 'run' && i === s.cur ? ' cur' : '')
    + '" data-act="sim-go" data-i="' + i + '" aria-label="Domanda ' + (i + 1) + ', ' + (hasAns(n, id) ? 'risposta salvata' : 'senza risposta') + (s.flag && s.flag[id] ? ', contrassegnata' : '') + '"' + (s.st === 'run' && i === s.cur ? ' aria-current="step"' : '') + '><span>' + (i + 1) + '</span></button>').join('');
}
function statHTML(n, id) {
  const s = simOf(n);
  return '<span class="st ' + (hasAns(n, id) ? 'yes' : 'no') + '">' + (hasAns(n, id) ? 'Risposta salvata' : 'Risposta non ancora data') + '</span>';
}
function viewExam(n) {
  const s = simOf(n), ids = DAYS[n].sim.ids, i = s.cur, id = ids[i], b = BANK[id], last = i === ids.length - 1;
  const flagged = !!(s.flag && s.flag[id]);
  return '<div class="examv" id="exam"><header class="ex-top"><a class="ex-exit" href="#giorno-' + n + '">Esci e riprendi dopo</a><p class="ex-title">' + DAYS[n].sim.t + '</p>'
    + (s.lim ? '<p class="ex-clock" id="clock" aria-label="Tempo rimasto">--:--</p>' : '<p class="ex-clock off">senza cronometro</p>') + '</header>'
    + '<div class="ex-body"><aside class="qnav" aria-label="Navigazione nel quiz"><h2>Navigazione nel quiz</h2><div class="qgrid" id="qgrid">' + gridHTML(n) + '</div>'
    + '<button type="button" class="lnk" data-act="sim-sum">Termina il tentativo…</button></aside>'
    + '<section class="qmain" aria-labelledby="qh"><div class="qbox"><div class="qinfo"><h2 class="qn" id="qh">Domanda <b>' + (i + 1) + '</b></h2><p class="qst" id="qst">' + statHTML(n, id) + '</p>'
    + '<p class="qm">Punteggio max.: ' + maxTxt(b.k) + '</p><button type="button" class="flagb" id="flagb" data-act="sim-flag" aria-pressed="' + flagged + '">' + (flagged ? 'Togli il segno' : 'Contrassegna domanda') + '</button></div>'
    + '<div class="qcont"><div class="qtext">' + b.q + '</div><div class="ans"><p class="pr">Seleziona una risposta:</p>' + examOpts(b, n)
    + '<button type="button" class="lnk clr" id="clr" data-act="sim-clear"' + (hasAns(n, id) ? '' : ' hidden') + '>Cancella la mia scelta</button></div></div></div>'
    + '<div class="qpn"><button type="button" class="btn" data-act="sim-prev"' + (i === 0 ? ' disabled' : '') + '>Domanda precedente</button>'
    + (last ? '<button type="button" class="btn primary" data-act="sim-sum">Vai al riepilogo</button>' : '<button type="button" class="btn primary" data-act="sim-next">Domanda successiva</button>') + '</div></section></div></div>';
}

/* ---------------------------------------------------------------- riepilogo prima di consegnare */
function viewSum(n) {
  const s = simOf(n), ids = DAYS[n].sim.ids, un = ids.filter(id => !hasAns(n, id)).length;
  return '<div class="examv" id="exam"><header class="ex-top"><a class="ex-exit" href="#giorno-' + n + '">Esci e riprendi dopo</a><p class="ex-title">' + DAYS[n].sim.t + '</p>'
    + (s.lim ? '<p class="ex-clock" id="clock" aria-label="Tempo rimasto">--:--</p>' : '<p class="ex-clock off">senza cronometro</p>') + '</header>'
    + '<div class="sumw"><h1>Riepilogo del tentativo</h1><table class="sumt"><thead><tr><th scope="col">Domanda</th><th scope="col">Stato</th></tr></thead><tbody>'
    + ids.map((id, i) => '<tr><th scope="row"><button type="button" class="lk" data-act="sim-go" data-i="' + i + '">' + (i + 1) + '</button></th><td>' + (hasAns(n, id) ? 'Risposta salvata' : '<b>Non ancora data</b>') + (s.flag && s.flag[id] ? ' <span class="fl">contrassegnata</span>' : '') + '</td></tr>').join('')
    + '</tbody></table>'
    + (un ? '<p class="tip">' + plural(un, 'domanda è', 'domande sono') + ' senza risposta. Valgono 0 punti, mentre una risposta sbagliata toglie 1.</p>' : '<p class="tip">Hai risposto a tutte le domande.</p>')
    + '<div id="subbox"><div class="row"><button type="button" class="btn" data-act="sim-back">Torna al tentativo</button><button type="button" class="btn primary" data-act="sim-ask">Invia tutto e termina</button></div></div></div></div>';
}
const askHTML = n => '<div class="ask" role="alertdialog" aria-labelledby="ask-h"><p id="ask-h"><b>Dopo la consegna non puoi più cambiare le risposte.</b> Vedrai il punteggio e la correzione di ogni domanda.</p>'
  + '<div class="row"><button type="button" class="btn" data-act="sim-cancel">Torna indietro</button><button type="button" class="btn primary" data-act="sim-submit">Sì, consegna</button></div></div>';

/* ---------------------------------------------------------------- correzione */
function reviewItem(n, r) {
  const b = BANK[r.id], a = ansOf(n, r.id);
  const mine = r.st === 'nd' ? 'Non hai risposto.' : 'Hai risposto: <b>' + (b.k === 'vf' ? (a === 'V' ? 'Vero' : 'Falso') : 'opzione ' + a) + '</b>.';
  const right = 'Risposta giusta: <b>' + (b.k === 'vf' ? (b.a === 'V' ? 'Vero' : 'Falso') : 'opzione ' + b.a) + '</b>.';
  return '<details class="aq ' + r.st + '" id="aq-' + (r.i + 1) + '"' + (r.st !== 'ok' ? ' open' : '') + '><summary><span class="an">' + (r.i + 1) + '</span><span class="at"><b>' + b.t + '</b><small>' + kindName(b.k) + ' · capitolo ' + b.ch + ' · ' + b.src + '</small></span>'
    + '<span class="chip ' + r.st + '">' + (r.st === 'ok' ? 'Giusta ' + pts(r.p) : r.st === 'ko' ? 'Sbagliata ' + pts(r.p) : 'In bianco 0') + '</span></summary>'
    + '<div class="ab"><div class="qpanel"><div class="qtext">' + b.q + '</div>' + optRows(b, a, true) + '</div><p class="mr">' + mine + ' ' + right + '</p><div class="expl">' + solHTML(b) + '</div></div></details>';
}
function viewResult(n) {
  const s = simOf(n), r = scoreSim(n), res = s.res || { tot: r.tot, max: r.max }, first = s.first;
  const over = r.tot >= THR, miss = THR - r.tot, ok = r.rows.filter(x => x.st === 'ok'), bad = r.rows.filter(x => x.st !== 'ok');
  const pct = Math.max(0, Math.min(100, r.tot / r.max * 100)), tick = THR / r.max * 100;
  let h = '<nav class="crumbs" aria-label="Percorso"><a href="#piano">Piano</a><span aria-hidden="true">/</span><a href="#giorno-' + n + '">Giorno ' + n + '</a><span aria-hidden="true">/</span><span>Correzione</span></nav>'
    + '<header class="hero"><p class="kick">' + DAYS[n].sim.t + ' · consegnata</p><h1>' + r.tot + ' punti su ' + r.max + '</h1>'
    + '<p class="lead">' + (over ? 'Sei sopra la soglia di ' + THR + '.' : 'Mancano ' + miss + ' punti alla soglia di ' + THR + '.') + ' Il compito vero del 16 dicembre è finito a ' + ANA.tot + '.</p>'
    + '<div class="meter" role="img" aria-label="' + r.tot + ' punti su ' + r.max + '; la soglia è ' + THR + '"><i class="mf' + (over ? ' over' : '') + '" style="width:' + pct.toFixed(1) + '%"></i><i class="mt" style="left:' + tick.toFixed(1) + '%"></i><span class="ml" style="left:' + tick.toFixed(1) + '%">soglia ' + THR + '</span></div>'
    + '<ol class="rs" aria-label="Esito domanda per domanda">' + r.rows.map(x => '<li class="' + x.st + '"><a href="#sim-' + n + '" data-act="sim-jump" data-i="' + x.i + '" aria-label="Domanda ' + (x.i + 1) + ', ' + (x.st === 'ok' ? 'giusta' : x.st === 'ko' ? 'sbagliata' : 'in bianco') + '">' + (x.i + 1) + '</a></li>').join('') + '</ol></header>'
    + '<section class="card brk"><h2 class="sh">Dove sono finiti i punti</h2><ul class="bl">'
    + '<li><span>Vero/Falso</span><b>' + r.vf + ' su 6</b></li><li><span>Multiple</span><b>' + r.mc + ' su 21</b></li>'
    + '<li><span>Sbagliate (' + r.wrong + ')</span><b>' + (r.wrong ? '−' + r.wrongPts : '0') + '</b></li><li><span>In bianco (' + r.blank + ')</span><b>' + (r.blank ? 'valevano ' + r.blankPts : '0') + '</b></li>'
    + (res.used ? '<li><span>Tempo usato</span><b>' + durTxt(res.used) + ' su 2 h</b></li>' : '') + '</ul>'
    + (first && first.tot !== r.tot ? '<p class="fine">La prima volta, a freddo, avevi fatto ' + first.tot + '. È quel numero che conta.</p>' : '')
    + '<p class="fine">Una sola simulazione è un’indicazione. Conta di più se superi ' + THR + ' in più prove, in giorni diversi.</p></section>';
  if (bad.length) h += '<h2 class="sh sec">Da rivedere (' + bad.length + ')</h2><div class="aql">' + bad.map(x => reviewItem(n, x)).join('') + '</div>';
  else h += '<section class="card"><h2 class="sh">Nessun errore</h2><p>Hai risposto bene a tutte le domande. Controlla comunque le soluzioni qui sotto per sapere se i tuoi passaggi erano gli stessi.</p></section>';
  if (ok.length) h += '<h2 class="sh sec">Giuste (' + ok.length + ')</h2><div class="aql">' + ok.map(x => reviewItem(n, x)).join('') + '</div>';
  h += '<section class="card"><h2 class="sh">Poi</h2><p>' + (thDone(n) ? 'La lezione di oggi è già fatta.' : 'Adesso la lezione di oggi, con calma.') + '</p><div class="row">' + (DAYS[n].th ? '<a class="btn primary" href="#teoria-' + n + '">' + (thDone(n) ? 'Rileggi la lezione' : 'Vai alla lezione') + '</a>' : '') + '<a class="btn" href="#giorno-' + n + '">Torna al giorno</a>'
    + '<button type="button" class="btn quiet" data-act="sim-redo-ask" data-n="' + n + '">Rifai da capo</button></div><div id="redobox"></div></section>';
  return h;
}

/* ---------------------------------------------------------------- azioni */
function startSim(n) {
  const lim = !!($('#lim') && $('#lim').checked);
  setSim(n, { st: 'run', ans: {}, flag: {}, cur: 0, t0: Date.now(), lim, res: null });
}
function finishSim(n, auto) {
  const r = scoreSim(n), s = simOf(n);
  const used = s.lim ? Math.min(Date.now() - s.t0, LIMIT_MIN * 60000) : 0;      // solo con il cronometro: senza, la prova può essere ripresa un altro giorno
  setSim(n, { st: 'done', res: { tot: r.tot, max: r.max, vf: r.vf, mc: r.mc, wrong: r.wrong, blank: r.blank, t: Date.now(), used }, first: s.first || { tot: r.tot } });
  stopClock();
  if (auto) toast('Tempo finito: ho consegnato le risposte che avevi dato.', 4200);
}
function stopClock() { clearInterval(CLOCK); CLOCK = 0; }
function tickClock(n) {
  const el = $('#clock'), dl = deadline(n);
  if (!el || !dl) return;
  const left = dl - Date.now();
  if (left <= 0) { finishSim(n, true); route(); return; }
  el.textContent = mmss(left);
  el.classList.toggle('late', left <= 10 * 60000);
}
function startClock(n) {
  stopClock();
  if (!deadline(n)) return;
  tickClock(n);
  CLOCK = setInterval(() => tickClock(n), 1000);
}
/* aggiorna a posto la parte che cambia, senza ridisegnare le opzioni (il focus resta dov'è) */
function refreshExam(n) {
  const s = simOf(n), id = DAYS[n].sim.ids[s.cur];
  $('#qgrid').innerHTML = gridHTML(n);
  $('#qst').innerHTML = statHTML(n, id);
  $('#clr').hidden = !hasAns(n, id);
  const f = $('#flagb'), on = !!(s.flag && s.flag[id]);
  f.setAttribute('aria-pressed', on); f.textContent = on ? 'Togli il segno' : 'Contrassegna domanda';
}
function goQ(n, i) {
  const ids = DAYS[n].sim.ids;
  setSim(n, { st: 'run', cur: Math.max(0, Math.min(ids.length - 1, i)) });
  route();
  window.scrollTo(0, 0);
  const h = $('#qh'); if (h) { h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); }
}
function answer(n, v) {
  const s = simOf(n), id = DAYS[n].sim.ids[s.cur];
  setSim(n, { ans: Object.assign({}, s.ans, { [id]: v }) });
  $$('.op', $('#exam')).forEach(l => l.classList.toggle('sel', $('input', l).value === v));
  refreshExam(n);
}
function simClick(act, el) {
  const n = +(el.dataset.n || (location.hash.match(/(\d+)$/) || [])[1]), s = simOf(n);
  if (act === 'sim-start') { startSim(n); route(); return true; }
  if (act === 'sim-go') { goQ(n, +el.dataset.i); return true; }
  if (act === 'sim-prev') { goQ(n, s.cur - 1); return true; }
  if (act === 'sim-next') { goQ(n, s.cur + 1); return true; }
  if (act === 'sim-sum') { setSim(n, { st: 'sum' }); route(); return true; }
  if (act === 'sim-back') { setSim(n, { st: 'run' }); route(); return true; }
  if (act === 'sim-flag') { const id = DAYS[n].sim.ids[s.cur], fl = Object.assign({}, s.flag); if (fl[id]) delete fl[id]; else fl[id] = 1; setSim(n, { flag: fl }); refreshExam(n); return true; }
  if (act === 'sim-clear') { const id = DAYS[n].sim.ids[s.cur], a = Object.assign({}, s.ans); delete a[id]; setSim(n, { ans: a }); $$('.op input', $('#exam')).forEach(i => { i.checked = false; }); $$('.op', $('#exam')).forEach(l => l.classList.remove('sel')); refreshExam(n); return true; }
  if (act === 'sim-ask') { $('#subbox').innerHTML = askHTML(n); const b = $('[data-act="sim-submit"]'); if (b) b.focus(); return true; }
  if (act === 'sim-cancel') { $('#subbox').innerHTML = '<div class="row"><button type="button" class="btn" data-act="sim-back">Torna al tentativo</button><button type="button" class="btn primary" data-act="sim-ask">Invia tutto e termina</button></div>'; return true; }
  if (act === 'sim-submit') { finishSim(n); route(); return true; }
  if (act === 'sim-redo-ask') { $('#redobox').innerHTML = '<div class="ask"><p><b>Rifarla azzera le risposte di questa volta.</b> Resta segnato solo il risultato della prima consegna.</p><div class="row"><button type="button" class="btn" data-act="sim-redo-no">Lascia stare</button><button type="button" class="btn primary" data-act="sim-redo" data-n="' + n + '">Rifai da capo</button></div></div>'; return true; }
  if (act === 'sim-redo-no') { $('#redobox').innerHTML = ''; return true; }
  if (act === 'sim-redo') { setSim(n, { st: 'new', ans: {}, flag: {}, cur: 0, res: null }); route(); return true; }
  if (act === 'sim-jump') { const node = $('#aq-' + (+el.dataset.i + 1)); if (node) { node.open = true; node.scrollIntoView({ block: 'start', behavior: reduce() ? 'auto' : 'smooth' }); } return true; }
  return false;
}

/* il router chiama questa funzione per #sim-N */
function showSim(n) {
  const s = simOf(n);
  EXAMING = false;
  stopClock();
  if (s && (s.st === 'run' || s.st === 'sum')) {
    if (deadline(n) && deadline(n) <= Date.now()) { finishSim(n, true); return viewResult(n); }
    EXAMING = true;
    return s.st === 'sum' ? viewSum(n) : viewExam(n);
  }
  if (s && s.st === 'done' && s.res) return viewResult(n);
  return viewSimIntro(n);
}
