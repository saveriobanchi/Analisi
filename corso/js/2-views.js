/* Viste di lettura: piano, giorno, compito del 16 dicembre. Elementi comuni ai quesiti: opzioni con i segni di giusto e sbagliato, svolgimento. */

const ICO_OK = '<svg class="ico ok" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9.5"/><path d="M7.8 12.4l2.9 2.9 5.6-6"/></svg>';
const ICO_NO = '<svg class="ico no" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9.5"/><path d="M8.7 8.7l6.6 6.6M15.3 8.7l-6.6 6.6"/></svg>';
const kindName = k => (k === 'vf' ? 'Vero/Falso' : 'Multipla');

/* le opzioni di un quesito: chosen = la scelta dell'utente, reveal = mostra giusto e sbagliato */
function optRows(b, chosen, reveal) {
  const items = b.k === 'vf' ? [['V', '', 'VERO'], ['F', '', 'FALSO']] : b.o.map((o, i) => [String(i + 1), (i + 1) + '.', o]);
  return '<ul class="opts' + (b.k === 'vf' ? ' vfo' : '') + '">' + items.map(([v, nm, label]) => {
    const isC = chosen != null && chosen !== '' && String(chosen) === v, isR = reveal && String(b.a) === v;
    const cls = (isC ? ' sel' : '') + (isR ? ' right' : '') + (reveal && isC && !isR ? ' wrong' : '');
    return '<li class="op' + cls + '"><span class="rad" aria-hidden="true"></span><span class="on">' + nm + '</span><span class="ot">' + label + '</span>'
      + (isR ? ICO_OK + '<span class="vh">risposta corretta</span>' : '') + (reveal && isC && !isR ? ICO_NO + '<span class="vh">la tua risposta, sbagliata</span>' : '') + '</li>';
  }).join('') + '</ul>';
}

/* lo svolgimento passo per passo di un quesito del banco */
function solHTML(b) {
  let h = '';
  if (b.rec) h += '<p class="sq"><b>Come lo riconosci.</b> ' + b.rec + '</p>';
  if (b.idea) h += '<p class="sq"><b>Come si imposta.</b> ' + b.idea + '</p>';
  h += '<ol class="sst">' + b.st.map((s, i) => '<li>' + s + (b.n[i] ? '<p class="why"><b>Perché.</b> ' + b.n[i] + '</p>' : '') + '</li>').join('') + '</ol>';
  h += '<p class="sres">' + b.res + '</p>';
  h += '<div class="bx ricorda"><p class="bxh">Da ricordare</p><p>' + b.r + '</p></div>';
  if (b.tr) h += '<div class="bx attenzione"><p class="bxh">Errore tipico</p><p>' + b.tr + '</p></div>';
  return h;
}

/* ---------------------------------------------------------------- piano */
const TEMA = n => (n <= 10 ? 1 : n <= 17 ? 2 : n <= 21 ? 3 : 4);          // capitoli 1-4, 5-8, 9-10, ripasso
const TEMI = ['', 'Funzioni di più variabili (cap. 1–4)', 'Integrali, curve, campi e superfici (cap. 5–8)', 'Equazioni differenziali e serie (cap. 9–10)', 'Ripasso finale'];
function dayState(n) {
  const d = DAYS[n];
  if (!d) return 'plan';
  const a = d.sim ? simDone(n) : true, b = d.th ? thDone(n) : true;
  return a && b ? 'done' : (simOf(n) || (S.th[n] && S.th[n].i != null) ? 'going' : 'ready');
}
function pips(n) {
  const d = DAYS[n];
  if (!d) return '';
  return '<span class="pp" aria-hidden="true">' + (d.sim ? '<i class="p' + (simDone(n) ? ' on' : '') + '"></i>' : '') + (d.th ? '<i class="p t' + (thDone(n) ? ' on' : '') + '"></i>' : '') + '</span>';
}
function ruler(tn) {
  return '<ol class="ruler" aria-hidden="true">' + PLAN.map(p => '<li class="' + dayState(p.n) + (p.n === tn ? ' now' : '') + ' tm' + TEMA(p.n) + '"></li>').join('') + '</ol>';
}
function calendar(tn) {
  const W0 = iso('2026-12-14'), noteD = iso('2026-12-16');
  let h = '<div class="cal" role="grid" aria-label="Calendario dal 14 dicembre al 17 gennaio"><div class="cal-h" aria-hidden="true">' + ['L', 'M', 'M', 'G', 'V', 'S', 'D'].map(x => '<span>' + x + '</span>').join('') + '</div>';
  for (let w = 0; w < 5; w++) {
    const a0 = new Date(W0 + w * 7 * DAY), a1 = new Date(W0 + (w * 7 + 6) * DAY);
    const wl = a0.getUTCMonth() === a1.getUTCMonth() ? a0.getUTCDate() + '–' + fmtDay(a1.getTime()) : fmtDay(a0.getTime()) + ' – ' + fmtDay(a1.getTime());
    h += '<div class="cal-w" role="row"><p class="wk">' + wl + '</p><div class="cal-r">';
    for (let k = 0; k < 7; k++) {
      const ms = W0 + (w * 7 + k) * DAY, d = new Date(ms), dn = d.getUTCDate(), n = Math.round((ms - START) / DAY) + 1;
      if (n >= 1 && n <= NDAYS) {
        const st = dayState(n), p = PLAN[n - 1];
        const lab = 'Giorno ' + n + ', ' + fmtDay(ms, true) + (st === 'plan' ? ': in arrivo' : st === 'done' ? ': fatto' : ': pronto');
        h += '<a class="cell tm' + TEMA(n) + ' ' + st + (n === tn ? ' today' : '') + (p.tp === 'r' ? ' rip' : '') + '" role="gridcell" href="#giorno-' + n + '" aria-label="' + lab + '"><span class="dn">' + dn + '</span><span class="gn">G' + n + '</span>' + pips(n) + '</a>';
      } else if (ms === EXAM) h += '<span class="cell exam" role="gridcell"><span class="dn">' + dn + '</span><span class="gn">compito</span></span>';
      else if (ms === noteD) h += '<span class="cell past" role="gridcell"><span class="dn">' + dn + '</span><span class="gn">compito</span></span>';
      else h += '<span class="cell blank" role="gridcell"><span class="dn">' + dn + '</span></span>';
    }
    h += '</div></div>';
  }
  return h + '</div>';
}
function todayCard(tn) {
  if (tn > NDAYS) return '<section class="today card"><p class="tk">Il piano è finito</p><h2>Adesso conta solo il compito.</h2><p>Se vuoi, rifai una simulazione o rileggi gli errori. Niente di nuovo.</p></section>';
  const n = Math.max(1, tn), p = PLAN[n - 1], d = DAYS[n];
  const kick = tn < 1 ? (tn === 0 ? 'Da domani · ' : 'Si parte il ') + fmtDay(dayMs(1), true) : 'Oggi · ' + fmtDay(dayMs(n), true);
  let h = '<section class="today card"><p class="tk">' + kick + ' · giorno ' + n + '</p><h2>' + p.t + '</h2><p class="tn">' + p.note + '</p>';
  if (!d) return h + '<p class="soon">Questo giorno non è ancora pronto. Quando vuoi farlo, scrivimi «giorno ' + n + '».</p></section>';
  h += '<div class="todo">';
  if (d.sim) {
    const s = simOf(n), r = s && s.res;
    h += '<a class="tdo' + (simDone(n) ? ' ok' : '') + '" href="#sim-' + n + '"><span class="tt">Simulazione</span><span class="ts">' + (simDone(n) ? 'Consegnata: ' + r.tot + ' su ' + r.max : s ? 'Iniziata, si riprende' : '13 domande reali, in stile compito') + '</span></a>';
  }
  if (d.th) {
    const t = S.th[n];
    h += '<a class="tdo' + (thDone(n) ? ' ok' : '') + '" href="#teoria-' + n + '"><span class="tt">Teoria</span><span class="ts">' + (thDone(n) ? 'Fatta' : t && t.i ? 'Passo ' + (t.i + 1) + ' di ' + d.th.steps.length : '~' + d.th.min + ' minuti, un passo alla volta') + '</span></a>';
  }
  return h + '</div></section>';
}
function viewPiano() {
  const tn = todayN(), left = Math.round((EXAM - todayUTC()) / DAY);
  const ready = PLAN.filter(p => built(p.n)).length, fatti = PLAN.filter(p => dayState(p.n) === 'done').length;
  const head = left > 0 ? '<h1>' + plural(left, 'giorno', 'giorni') + ' al compito</h1>' : left === 0 ? '<h1>Oggi è il compito</h1>' : '<h1>Il compito è passato</h1>';
  return '<header class="hero"><p class="kick">Appello di ' + fmtDay(EXAM, true) + '</p>' + head
    + '<p class="lead">Ventisette giorni, uno dopo l’altro: ventuno con una lezione nuova, sei di ripasso. Ogni giorno una simulazione d’esame e un solo argomento.</p>' + ruler(tn) + '</header>'
    + todayCard(tn)
    + '<section class="calw"><h2 class="sh">Il calendario</h2>' + calendar(tn)
    + '<ul class="leg"><li><i class="lg tm1"></i>' + TEMI[1] + '</li><li><i class="lg tm2"></i>' + TEMI[2] + '</li><li><i class="lg tm3"></i>' + TEMI[3] + '</li><li><i class="lg tm4"></i>' + TEMI[4] + '</li></ul>'
    + '<p class="legn">In ogni giorno il cerchio è la simulazione e il quadratino è la lezione: pieno vuol dire fatto, vuoto da fare. Un riquadro tratteggiato è un giorno non ancora pronto: si costruisce quando me lo chiedi. '
    + plural(ready, 'giorno pronto', 'giorni pronti') + ' su ' + NDAYS + ', ' + fatti + ' fatti.</p></section>'
    + '<section class="card ana-l"><h2 class="sh">Il compito di oggi, letto con calma</h2><p>Le tredici domande del 16 dicembre con la risposta giusta, dove si sono persi i punti e quale giorno del piano li recupera.</p><a class="btn" href="#analisi">Apri la lettura</a></section>'
    + '<section class="note"><h2 class="sh">Come si usa ogni giorno</h2><ol class="how"><li><b>Simulazione a freddo.</b> Senza aprire niente. Il cronometro è facoltativo.</li><li><b>Correzione.</b> Prima gli errori e le domande in bianco, con lo svolgimento passo per passo.</li><li><b>Lezione.</b> Un solo argomento, in venti minuti circa, e finisce lì.</li></ol>'
    + '<p>Se un giorno sei stanco, fai la metà che ti serve di più e basta: il piano si adatta, non si recupera. Il calcolo del punteggio e la soglia di 16 sono quelli stampati sui fogli; il cronometro facoltativo è di due ore, il tempo reale dello scritto.</p></section>';
}

/* ---------------------------------------------------------------- giorno */
function viewGiorno(n) {
  const p = PLAN[n - 1], d = DAYS[n];
  let h = '<nav class="crumbs" aria-label="Percorso"><a href="#piano">Piano</a><span aria-hidden="true">/</span><span>Giorno ' + n + '</span></nav>'
    + '<header class="dh tm' + TEMA(n) + '"><p class="kick">' + fmtDay(dayMs(n), true) + ' · giorno ' + n + ' di ' + NDAYS + '</p><h1>' + p.t + '</h1><p class="lead">' + p.note + '</p></header>';
  if (!d) return h + '<section class="card soonc"><h2>Questo giorno è in arrivo</h2><p>Il piano lo prevede, ma la simulazione e la lezione non sono ancora state costruite, e non voglio fingere che ci siano. Quando vuoi farlo, scrivimi «giorno ' + n + '»: le aggiungo e questa pagina si aggiorna.</p>'
    + '<p class="secs">Sezioni del programma: ' + p.secs.join(', ') + '.</p><a class="btn" href="#piano">Torna al piano</a></section>';
  h += '<div class="dcs">';
  if (d.sim) {
    const s = simOf(n), r = s && s.res;
    const stt = !s ? 'Non iniziata' : s.st === 'done' ? 'Consegnata: ' + r.tot + ' su ' + r.max : s.st === 'sum' ? 'Da consegnare' : 'In corso';
    const lab = !s ? 'Apri la simulazione' : s.st === 'done' ? 'Rivedi la correzione' : 'Riprendi';
    h += '<article class="dc card' + (simDone(n) ? ' ok' : '') + '"><p class="dk">1 · Simulazione</p><h2>' + d.sim.t + '</h2><p>' + d.sim.forma + '</p><ul class="meta"><li>13 domande reali</li><li>6 Vero/Falso e 7 multiple</li><li>massimo 27 punti</li><li>soglia 16</li></ul><p class="stt">' + stt + '</p><a class="btn primary" href="#sim-' + n + '">' + lab + '</a></article>';
  }
  if (d.th) {
    const t = S.th[n], tot = d.th.steps.length;
    const stt = thDone(n) ? 'Fatta' : t && t.i ? 'Sei al passo ' + (t.i + 1) + ' di ' + tot : 'Non iniziata';
    h += '<article class="dc card' + (thDone(n) ? ' ok' : '') + '"><p class="dk">2 · Teoria</p><h2>' + d.th.t + '</h2><p>' + d.th.dopo + '</p><ul class="meta"><li>~' + d.th.min + ' minuti</li><li>' + tot + ' passi</li><li>Parte da: ' + d.th.parte.replace(/<[^>]*>/g, '') + '</li></ul><p class="stt">' + stt + '</p><a class="btn primary" href="#teoria-' + n + '">' + (thDone(n) ? 'Rileggi la lezione' : t && t.i ? 'Riprendi' : 'Comincia la lezione') + '</a></article>';
  }
  h += '</div><section class="note"><h2 class="sh">In che ordine</h2><p>Prima la simulazione, a freddo, perché mostra cosa sai davvero. Poi la correzione degli errori. Poi la lezione, quando ormai sai cosa cercare. Se sei stanco, anche solo la correzione di una simulazione già fatta è una buona giornata.</p></section>';
  return h;
}

/* ---------------------------------------------------------------- il compito del 16 dicembre */
let ANA_ALL = false;
const chip = q => q.st === 'ok' ? '<span class="chip ok">Giusta ' + pts(q.p) + '</span>' : q.st === 'ko' ? '<span class="chip ko">Sbagliata ' + pts(q.p) + '</span>' : '<span class="chip nd">In bianco 0</span>';
function anaItem(q) {
  const fake = { k: q.k, o: q.o, a: q.giusta };
  const mine = q.st === 'nd' ? 'Non hai risposto.' : 'Hai risposto: <b>' + (q.k === 'vf' ? (q.tua === 'V' ? 'Vero' : 'Falso') : 'opzione ' + q.tua) + '</b>.';
  const right = 'Risposta giusta: <b>' + (q.k === 'vf' ? (q.giusta === 'V' ? 'Vero' : 'Falso') : 'opzione ' + q.giusta) + '</b>.';
  const dp = PLAN[q.day - 1];
  return '<details class="aq ' + q.st + '" id="aq-' + q.n + '"' + (q.st !== 'ok' ? ' open' : '') + '><summary><span class="an">' + q.n + '</span><span class="at"><b>' + q.tema + '</b><small>' + kindName(q.k) + ' · capitolo ' + q.ch + '</small></span>' + chip(q) + '</summary>'
    + '<div class="ab"><div class="qpanel"><div class="qtext">' + q.q + '</div>' + optRows(fake, q.tua, true) + '</div>'
    + '<p class="mr">' + mine + ' ' + right + '</p><div class="expl">' + q.h + '</div>'
    + '<p class="rep">Lo rinforza il <a href="#giorno-' + q.day + '">giorno ' + q.day + ': ' + dp.t + '</a>' + (built(q.day) ? '' : ' <span class="soonb">in arrivo</span>') + '.</p></div></details>';
}
function viewAnalisi() {
  const a = ANA, c = a.cnt, bad = a.q.filter(q => q.st !== 'ok'), list = (ANA_ALL ? a.q : bad);
  const sg = a.q.filter(q => q.st === 'ko').map(q => q.n), bi = a.q.filter(q => q.st === 'nd');
  const gain = bi.reduce((s, q) => s + maxOf(q.k), 0);
  return '<header class="hero"><p class="kick">Compito del 16 dicembre</p><h1>' + a.tot + ' punti su ' + a.max + '</h1><p class="lead">Letto dalle tue schermate: ' + c.ok + ' giuste, ' + c.ko + ' sbagliate, ' + c.nd + ' in bianco. La soglia stampata sui fogli è ' + a.thr + ': mancavano ' + (a.thr - a.tot) + ' punti.</p></header>'
    + '<section class="card read"><h2 class="sh">Cosa si vede, in cinque righe</h2><ol class="five">'
    + '<li><b>Le tre sbagliate sono scivoloni su regole che conosci.</b> La ' + sg.join(', la ') + ': la risonanza, la velocità della curva nell’integrale di prima specie, il fattore ρ in polari. Costano ' + (-a.q.filter(q => q.st === 'ko').reduce((s, q) => s + q.p, 0)) + ' punti.</li>'
    + '<li><b>Le due in bianco valevano ' + gain + ' punti.</b> La ' + bi.map(q => q.n).join(' e la ') + ' sono la circuitazione attorno a un buco e l’integrale triplo in cilindriche. Lasciare in bianco non toglie niente, ma qui il metodo giusto le avrebbe chiuse.</li>'
    + '<li><b>Con due correzioni eri sopra.</b> La 11 giusta e la 3 lasciata in bianco danno ' + a.whatif + ' punti, cioè sopra ' + a.thr + '.</li>'
    + '<li><b>Il foglio non ha seguito lo schema degli ultimi ' + D.st.streak + ' appelli.</b> Le multiple erano dei capitoli 3, 5, 5, 6, 7, 9 e 10, senza il 2 né l’8. Per questo il piano copre tutto il programma, non sette argomenti.</li>'
    + '<li><b>Un tipo nuovo come multipla.</b> L’integrale triplo (sezioni 5.4 e 5.5) non compariva in nessuna delle 231 multiple dei fogli precedenti. Il giorno ' + a.q.find(q => q.n === 13).day + ' lo copre.</li></ol>'
    + '<p class="fine">Dalla schermata non si vede l’intestazione della domanda 1: l’ho contata giusta perché la risposta «Falso» ha la spunta verde.</p></section>'
    + '<div class="seg" role="group" aria-label="Quali domande mostrare"><button type="button" data-act="ana" data-v="bad" aria-pressed="' + !ANA_ALL + '">Da rivedere (' + bad.length + ')</button><button type="button" data-act="ana" data-v="all" aria-pressed="' + ANA_ALL + '">Tutte (' + a.q.length + ')</button></div>'
    + '<div class="aql">' + list.map(anaItem).join('') + '</div>';
}
