'use strict';
/* Le pagine: copertina, capitolo, apertura e ultimo giorno, rivedi; più indice e impostazioni. */
/* tutte le carte: una per regola dei Vero/Falso (il quesito reale più recente) e una per ogni quesito svolto (da dove parti?) */
const CARDREF = {}, DECK = [];
Object.keys(CON).forEach(cid => CON[cid].rules.forEach((r, ri) => {
  if (r.q.length) { const id = r.q.slice().sort().pop(); CARDREF[id] = { sec: CON[cid].sec, c: [id, cid, ri], k: 'vf' }; DECK.push(id); }
}));
Object.keys(GD).forEach(g => { CARDREF[g] = { sec: GD[g].sec, k: 'mc' }; DECK.push(g); });
const FOND = ORDER.filter(n => SEC[n].pr === 'fondamentale'), FREQ = ORDER.filter(n => SEC[n].pr === 'frequente');
const minOf = (list, mode) => list.reduce((t, n) => t + (mode === 'ess' && LOW(SEC[n].pr) ? SEC[n].ms : SEC[n].m), 0);
const nLow = ORDER.filter(n => LOW(SEC[n].pr)).length;

function planHTML() {
  const left = minLeft();
  let h = '<p class="plan">Data dello scritto <input type="date" id="examDate" value="' + esc(S.exam || '') + '" aria-label="Data dello scritto">';
  if (S.exam) {
    const t = new Date(S.exam + 'T00:00:00'), n0 = new Date(); n0.setHours(0, 0, 0, 0);
    const days = Math.round((t - n0) / 864e5);
    if (days < 1) h += '<br>La data è oggi o è già passata: cambiala se serve.';
    else if (!left) h += '<br>Hai finito la lettura in questo percorso. Mancano ' + plural(days, 'giorno', 'giorni') + ': rileggi le pagine «Rivedi» e «L’ultimo giorno».';
    else {
      const per = Math.ceil(left / days);
      h += '<br>Mancano <b>' + plural(days, 'giorno', 'giorni') + '</b> e restano circa <b>' + fmtMin(left) + '</b> di lettura: <b>' + fmtMin(per) + '</b> al giorno.'
        + (per > 150 ? ' È molto: nel percorso essenziale, o leggendo prima le sezioni fondamentali, sei più tranquillo.' : '');
    }
  } else h += '<br>Se la scrivi, ti dico quanti minuti al giorno servono per finire.';
  return h + '</p>';
}

function viewCover() {
  const last = S.last && SEC[S.last.s] ? S.last : null;
  const nrev = Object.keys(S.cd).filter(k => cardState(k) === 2 && CARDREF[k]).length + ORDER.filter(isRe).length;
  const tf = minTotal('full'), te = minTotal('ess');
  let h = '<div class="bk cover"><h1>Analisi 2<span>il libro per lo scritto</span></h1>'
    + '<p class="lead">Una lettura sola, in ordine di corso: la teoria, come esce davvero nei ' + NSHEETS + ' fogli d’esame e i quesiti veri svolti passo per passo. Si legge dal letto, senza scrivere niente.</p>';
  if (last) h += '<div class="resume"><b>Riprendi da dove eri</b><small>Sezione ' + last.s + ' · ' + secTitle(last.s) + '</small><a class="btn" href="#/s/' + last.s + '" data-act="resume">Riprendi a leggere</a></div>';
  h += '<div class="mode"><h2>Come vuoi leggerlo</h2><div class="mode-opts">'
    + '<button type="button" data-act="mode" data-mode="full" aria-pressed="' + (S.mode === 'full') + '"><b>Completo</b><em>≈ ' + fmtMin(tf) + '</em><span>Tutto il libro, in ordine.</span></button>'
    + '<button type="button" data-act="mode" data-mode="ess" aria-pressed="' + (S.mode === 'ess') + '"><b>Essenziale</b><em>≈ ' + fmtMin(te) + '</em><span>Salta le ' + nLow + ' sezioni che escono poco o mai da sole: restano il riassunto e «Leggi comunque».</span></button></div>'
    + planHTML() + '<p class="plan">Letto finora: <b>' + nRead() + '</b> sezioni su ' + ORDER.length + '. Restano circa <b>' + fmtMin(minLeft()) + '</b>.</p></div>';
  h += '<nav class="start" aria-label="Da dove cominciare">'
    + '<a href="#/apertura"><b>Come leggere questo libro e l’esame in dieci minuti</b><span>≈ ' + fmtMin(D.am) + '</span><small>Il formato dello scritto, i punteggi, che cosa esce capitolo per capitolo e quando conviene rispondere.</small></a>'
    + '<a href="#/s/' + FOND[0] + '"><b>Se hai pochi giorni: prima le ' + FOND.length + ' sezioni fondamentali</b><span>≈ ' + fmtMin(minOf(FOND, 'full')) + '</span><small>' + FOND.join(', ') + '. Con le ' + FREQ.length + ' frequenti sono ≈ ' + fmtMin(minOf(FOND.concat(FREQ), 'full')) + '.</small></a>'
    + '<a href="#/carte"><b>Ripasso a carte</b><span>≈ 10 min</span><small>Quindici carte alla volta: un Vero/Falso vero dell’esame, oppure un quesito a risposta multipla per cui devi dire da dove parti. Pensi, tocchi, vedi la risposta.</small></a>'
    + '<a href="#/rivedi"><b>Rivedi</b><span>' + (nrev ? plural(nrev, 'voce', 'voci') : 'vuota') + '</span><small>Le affermazioni e le sezioni che hai segnato «Da rivedere» o «Da rileggere».</small></a>'
    + '<a href="#/fine"><b>L’ultimo giorno</b><span>≈ ' + fmtMin(D.fim) + '</span><small>Che cosa rileggere il giorno prima, i controesempi dei Vero/Falso e come affrontare il foglio.</small></a></nav>';
  h += '<ol class="chl">' + CH.map(c => {
    const r = chRead(c), m = c.secs.reduce((t, n) => t + secMin(n), 0) + c.m;
    return '<li><a href="#/c/' + c.n + '"><span class="cn">' + c.n + '</span><span><b>' + fx(c.short) + '</b><small>' + plural(c.secs.length, 'sezione', 'sezioni') + ' · ≈ ' + fmtMin(m) + '</small></span>'
      + '<span class="rg">' + r + '/' + c.secs.length + '<span class="meter"><i style="width:' + Math.round(100 * r / c.secs.length) + '%"></i></span></span></a></li>';
  }).join('') + '</ol>';
  h += '<p class="fine-print">I tempi sono una stima mia, a 150 parole al minuto per un testo con formule. Le soluzioni sono scritte da me, non dal docente: il testo dei quesiti viene dai fogli veri, le risposte coincidono con le chiavi dove le ho. I tuoi progressi restano salvati in questo browser e, se sei collegato, nel tuo account.</p></div>';
  return h;
}

function viewChapter(n) {
  const c = chOf(n), st = c.st;
  const secs = c.secs.map(sectionHTML).join('');
  const prev = n > 1 ? chOf(n - 1) : null, next = n < CH.length ? chOf(n + 1) : null;
  const m = c.secs.reduce((t, k) => t + secMin(k), 0) + c.m;
  let h = '<div class="bk"><header class="chead"><span class="num">' + n + '</span><h1>' + fx(c.t) + '</h1>' + (c.lead ? '<p class="lead">' + c.lead + '</p>' : '')
    + '<p class="cmeta"><span><b>≈ ' + fmtMin(m) + '</b> di lettura</span><span>' + plural(c.secs.length, 'sezione', 'sezioni') + '</span>'
    + '<span>Multiple in ' + st.pmc + ' prove su ' + D.ndays + '</span><span>Vero/Falso in ' + st.pvf + ' su ' + D.ndays + '</span></p></header>'
    + (c.intro ? '<div class="intro">' + c.intro + '</div>' : '')
    + '<ol class="cidx">' + c.secs.map(k => '<li><a href="#/s/' + k + '" data-idx="' + k + '" class="' + (isRead(k) ? 'done' : '') + '"><b>' + k + '</b><span>' + secTitle(k) + '</span><small>' + dots(SEC[k].pr) + ' ' + fmtMin(secMin(k)) + '</small></a></li>').join('') + '</ol>'
    + secs + sheetHTML(c)
    + '<nav class="cnav" aria-label="Capitoli">' + (prev ? '<a href="#/c/' + prev.n + '"><small>← Capitolo ' + prev.n + '</small><b>' + fx(prev.short) + '</b></a>' : '<a href="#/apertura"><small>← Prima</small><b>Come leggere e l’esame</b></a>')
    + (next ? '<a href="#/c/' + next.n + '"><small>Capitolo ' + next.n + ' →</small><b>' + fx(next.short) + '</b></a>' : '<a href="#/fine"><small>Alla fine →</small><b>L’ultimo giorno</b></a>') + '</nav></div>';
  return h;
}

function viewPage(kind) {
  const ap = kind === 'apertura';
  let h = '<div class="bk page" data-page="' + kind + '">' + (ap ? D.apertura : D.finale);
  if (!ap) {
    h += '<h2>I controesempi da conoscere</h2><p>Sono le affermazioni false che sembrano vere. Un controesempio basta per dire «falso».</p><div class="tw"><table class="two"><thead><tr><th>Affermazione falsa</th><th>Controesempio</th></tr></thead><tbody>'
      + D.kit.map(r => '<tr><td>' + r[0] + '</td><td>' + r[1] + '</td></tr>').join('') + '</tbody></table></div>';
  }
  const done = isRead(kind === 'apertura' ? 'apertura' : 'fine');
  h += '<footer class="sf"><button class="btn sm sec2" type="button" data-act="readp" data-sec="' + (ap ? 'apertura' : 'fine') + '" aria-pressed="' + done + '">' + (done ? '✓ Letto' : 'Segna come letto') + '</button>'
    + (ap ? '<a class="nx" href="#/c/1">Avanti: capitolo 1 →</a>' : '<a class="nx" href="#/rivedi">Avanti: Rivedi →</a>') + '</footer></div>';
  return h;
}

function viewRivedi() {
  const cards = Object.keys(S.cd).filter(k => cardState(k) === 2 && CARDREF[k]).sort((a, b) => S.cd[b].t - S.cd[a].t);
  const secs = ORDER.filter(isRe);
  let h = '<div class="bk page"><h2>Rivedi</h2><p>Qui trovi quello che hai segnato: le affermazioni «Da rivedere» e le sezioni «Da rileggere». Quando una cosa ti è chiara, tocca «Ora lo so» e sparisce.</p>';
  if (!cards.length && !secs.length) h += '<p class="empty">Non hai segnato niente. Mentre leggi, tocca «Da rivedere» sulle affermazioni che ti hanno fatto esitare e «Da rileggere» in fondo alle sezioni che vuoi riprendere.</p>';
  if (secs.length) h += '<h3>Sezioni da rileggere</h3><ul class="sl">' + secs.map(n => '<li><a href="#/s/' + n + '"><b>' + n + '</b></a> ' + secTitle(n) + ' <small>(≈ ' + fmtMin(secMin(n)) + ')</small></li>').join('') + '</ul>';
  if (cards.length) {
    h += '<h3>Carte da rivedere</h3>' + cards.map(id => {
      const r = CARDREF[id];
      return '<div class="rev-item" data-id="' + id + '"><p class="src"><a href="#/s/' + r.sec + '">' + r.sec + ' · ' + secTitle(r.sec) + '</a> · ' + esc(cap(r.k === 'vf' ? VF[id].s : EXQ[id].s)) + '</p>'
        + '<div class="cd-q">' + cardFront(id) + '</div><div class="cd-a">' + cardBack(id) + '<div class="cd-act"><button class="btn sm" type="button" data-act="know">Ora lo so</button></div></div></div>';
    }).join('');
  }
  return h + '</div>';
}

/* ---------------------------------------------------------------- carte: fronte e retro */
function cardFront(id) {
  const r = CARDREF[id];
  return r.k === 'vf' ? VF[id].q : '<p><b>Da dove parti?</b> Leggi il quesito; non ci sono le opzioni. Pensa che metodo usi e qual è il primo passo.</p>' + EXQ[id].q;
}
function cardBack(id) {
  const r = CARDREF[id];
  if (r.k === 'vf') return VF[id].r + CON[r.c[1]].rules[r.c[2]].w;
  const g = GD[id], m = MET[g.m], s0 = g.s[0];
  return '<p><span class="lab">Metodo</span><b>' + m.t + '</b></p>' + lead1(para(g.r), 'Come lo riconosci.') + '<p><span class="lab">Primo passo</span><b>' + s0.t + '.</b></p>' + s0.fa
    + '<p><a href="#/s/' + r.sec + '">Rivedi la soluzione svolta, sezione ' + r.sec + ' →</a></p>';
}
/* il mazzo: mai viste prima (le sezioni più frequenti per prime), poi da rivedere, poi già sapute da più tempo */
const DK = { list: [], i: 0, ok: 0, ko: 0, show: false };
function newDeck(n) {
  const rank = id => cardState(id) === 0 ? 0 : cardState(id) === 2 ? 1 : 2;
  const sh = DECK.map(id => ({ id, r: rank(id), p: -PRN[SEC[CARDREF[id].sec].pr], z: Math.random() }));
  sh.sort((a, b) => a.r - b.r || a.p - b.p || a.z - b.z);
  DK.list = sh.slice(0, n || 15).map(x => x.id); DK.i = 0; DK.ok = 0; DK.ko = 0; DK.show = false;
}
function viewDeck() {
  if (!DK.list.length) newDeck();
  const done = DK.i >= DK.list.length;
  let h = '<div class="bk page"><h2>Ripasso a carte</h2>';
  if (done) {
    h += '<div class="dn"><p><b>' + DK.ok + ' su ' + DK.list.length + '</b> le sapevi.' + (DK.ko ? ' Le ' + DK.ko + ' da rivedere sono nella pagina «Rivedi».' : ' Nessuna da rivedere.') + '</p>'
      + '<p><button class="btn" type="button" data-act="deck">Altre quindici carte</button> <a class="btn sec2" href="#/rivedi">Vai a «Rivedi»</a></p></div>';
  } else {
    const id = DK.list[DK.i], r = CARDREF[id];
    h += '<p class="fine-print" style="margin:.2rem 0 1rem">Carta ' + (DK.i + 1) + ' di ' + DK.list.length + ' · sezione ' + r.sec + ' · ' + (r.k === 'vf' ? 'Vero o falso?' : 'Quesito a risposta multipla') + '</p>'
      + '<div class="cd deck" data-id="' + id + '"><div class="cd-q">' + cardFront(id) + '</div>'
      + (DK.show ? '<div class="cd-a">' + cardBack(id) + '<div class="cd-act"><button class="btn sm" type="button" data-act="dknow">Lo sapevo</button><button class="btn sm sec2" type="button" data-act="dkagain">Da rivedere</button></div></div>'
        : '<button class="btn" type="button" data-act="dkshow">Mostra la risposta</button>') + '</div>';
  }
  return h + '</div>';
}

/* ---------------------------------------------------------------- indice e impostazioni */
function tocHTML(cur) {
  const link = (href, num, label, small, done, on) => '<li><a href="' + href + '" class="' + (done ? 'done ' : '') + (on ? 'cur' : '') + '"><b>' + num + '</b><span>' + label + '</span><small>' + (small || '') + '</small></a>';
  let h = '<h2>Indice</h2><ul class="dl">' + link('#/', '', 'Copertina', '', false, cur === 'cover') + '</li>'
    + link('#/apertura', '', 'Come leggere · l’esame', fmtMin(D.am), isRead('apertura'), cur === 'apertura') + '</li>';
  CH.forEach(c => {
    const open = cur === c.n;
    h += link('#/c/' + c.n, c.n, fx(c.short), chRead(c) + '/' + c.secs.length, chRead(c) === c.secs.length, open);
    if (open) h += '<ol>' + c.secs.map(k => link('#/s/' + k, k, secTitle(k), fmtMin(secMin(k)), isRead(k), false) + '</li>').join('') + '</ol>';
    h += '</li>';
  });
  return h + '<li class="sep">Dopo la lettura</li>' + link('#/carte', '', 'Ripasso a carte', '≈ 10 min', false, cur === 'carte') + '</li>' + link('#/rivedi', '', 'Rivedi', '', false, cur === 'rivedi') + '</li>' + link('#/fine', '', 'L’ultimo giorno', fmtMin(D.fim), isRead('fine'), cur === 'fine') + '</li></ul>';
}
const FSIZES = [0.9375, 1.0, 1.0625, 1.1875, 1.3125, 1.4375];
function panelHTML() {
  const fi = FSIZES.reduce((b, v, i) => Math.abs(v - PF.fs) < Math.abs(FSIZES[b] - PF.fs) ? i : b, 0);
  const seg = (act, list) => list.map(([k, l, on]) => '<button type="button" data-act="' + act + '" data-v="' + k + '" aria-pressed="' + on + '">' + l + '</button>').join('');
  return '<h2>Aspetto del testo</h2>'
    + '<div class="pr-row"><span>Dimensione</span><span class="seg"><button type="button" data-act="fs" data-v="-1" aria-label="Più piccolo"' + (fi === 0 ? ' disabled' : '') + '>A−</button><button type="button" data-act="fs" data-v="1" aria-label="Più grande"' + (fi === FSIZES.length - 1 ? ' disabled' : '') + '>A+</button></span></div>'
    + '<div class="pr-row"><span>Colonna</span><span class="seg">' + seg('wd', [[31, 'Stretta', PF.w === 31], [36, 'Media', PF.w === 36], [42, 'Larga', PF.w === 42]]) + '</span></div>'
    + '<div class="pr-row"><span>Tema</span><span class="seg th">' + seg('th', [['auto', 'Auto', PF.th === 'auto'], ['light', 'Giorno', PF.th === 'light'], ['sepia', 'Seppia', PF.th === 'sepia'], ['dark', 'Notte', PF.th === 'dark']]) + '</span></div>'
    + '<div class="pr-row"><span>Pensa prima</span><button type="button" class="sw" data-act="think" aria-pressed="' + PF.think + '" aria-label="Pensa prima: tieni chiuse le soluzioni"></button></div>'
    + '<p class="pr-note">«Pensa prima» tiene chiuse le soluzioni e i «Perché» finché non li tocchi: prima provi a immaginare la risposta, poi controlli.</p>'
    + '<div class="pr-row"><span>Percorso</span><span class="seg">' + seg('mode', [['full', 'Completo', S.mode === 'full'], ['ess', 'Essenziale', S.mode === 'ess']]) + '</span></div>';
}
