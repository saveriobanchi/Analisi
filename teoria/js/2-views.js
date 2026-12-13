'use strict';
/* Le schermate. Ogni funzione restituisce HTML con i segnaposto delle formule; show() li espande. */
const dateLong = d => cap1(d.toLocaleDateString('it-IT', { weekday: 'long', day: 'numeric', month: 'long' }));
const TICK = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4.5 10.5l3.6 3.6L15.5 6"/></svg>';
const LABEL = { weak: 'Da riparare', new: 'Da controllare', ok: 'Già solido: ripasso rapido' };
const chTitle = n => 'Capitolo ' + n + ' · ' + CHM[n].t;

/* ---------------------------------------------------------------- il piano della giornata */
const PLAN = [
  { id: 'diag', t: 'Diagnosi', min: 30, href: '#diagnosi', d: 'Diciotto Vero/Falso reali, due per capitolo, senza aiuti. Serve a decidere da dove cominciare, non a prendere un voto.' },
  { id: 'ca', t: 'Capitoli, prima parte', min: () => partMin(0), href: () => '#c-' + (partChs(0).find(n => !flag('c' + n)) || partChs(0)[0]),
    d: 'I cinque capitoli dove hai più da riparare. Per ognuno: le domande di teoria con la risposta, i concetti dei Vero/Falso e quattro quesiti reali.' },
  { br: 1, t: 'Pausa', min: 15, d: 'Alzati, bevi, guarda fuori. Lontano dal telefono.' },
  { id: 'cb', t: 'Capitoli, seconda parte', min: () => partMin(1), href: () => '#c-' + (partChs(1).find(n => !flag('c' + n)) || partChs(1)[0]),
    d: 'Gli altri cinque capitoli, con lo stesso schema: quelli già solidi con un ripasso rapido.' },
  { br: 1, t: 'Pranzo', min: 60, d: 'Una pausa vera, senza guardare gli appunti.' },
  { id: 'vf', t: 'Vero/Falso misti, quattro giri', min: 30, href: '#vf', d: 'Ventiquattro affermazioni vere degli appelli, di capitoli mescolati: è così che escono.' },
  { id: 'dom', t: 'Domande da rivedere', min: 20, href: '#domande', d: 'Le domande di teoria che hai segnato «da rivedere»: prima rispondi a voce, poi guardi.' },
  { br: 1, t: 'Pausa', min: 15, d: 'Prima della prova.' },
  { id: 'prova', t: 'Prova di teoria', min: 45, href: '#prova', d: 'Diciotto Vero/Falso reali che oggi non hai ancora visto: 25 minuti per farla, 20 per vederla.' },
  { id: 'err', t: 'Errori da rivedere', min: 30, href: '#errori', d: 'Solo quello che hai sbagliato oggi, con la regola. Una volta capito, si chiude.' },
  { id: 'pron', t: 'Sei pronto?', min: 15, href: '#pronto', d: 'Una lista di cose che sai dire e riconoscere. Poi basta.' }
];
const DONE = {
  diag: () => diagDone(), ca: () => partDone(0), cb: () => partDone(1), vf: () => roundsToday() >= 4, dom: () => on('ss', 'dom'),
  prova: () => simsToday().length > 0, err: () => on('ss', 'err'), pron: () => on('ss', 'pron')
};
const clock = min => { const [h, m] = (S.start || '09:00').split(':').map(Number), t = h * 60 + m + min; return String(Math.floor(t / 60) % 24).padStart(2, '0') + ':' + String(t % 60).padStart(2, '0'); };
function planRows() {
  let at = 0;
  return PLAN.map(p => {
    const min = typeof p.min === 'function' ? p.min() : p.min, r = Object.assign({}, p, { min, from: clock(at), to: clock(at + min) });
    if (typeof p.href === 'function') r.href = p.href();
    at += min;
    return r;
  });
}
const hm = min => Math.floor(min / 60) + ' h ' + String(min % 60).padStart(2, '0');

function viewGiorno() {
  const rows = planRows(), sess = rows.filter(r => r.id), work = sess.reduce((t, r) => t + r.min, 0), end = rows[rows.length - 1].to;
  const next = sess.find(r => !DONE[r.id]()), nd = sess.filter(r => DONE[r.id]()).length, dl = daysLeft();
  let h = '<section class="hero"><p class="when">' + esc(dateLong(new Date())) + '</p>';
  if (dl === 0) {
    h += '<h1>Oggi è il giorno.</h1><p class="sub">Questa guida è per i giorni prima. Oggi non si studia: leggi «La mattina» nella pagina Esame e vai. Hai già fatto il lavoro.</p><a class="btn" href="#esame">Apri la pagina Esame</a></section>';
  } else {
    h += '<h1>' + (next ? esc(next.t) : 'Giornata finita.') + '</h1><p class="sub">' + (next ? esc(next.d) : 'Hai fatto tutto. Adesso basta: niente studio stasera. Quello che hai rifatto oggi si fissa dormendo.') + '</p>'
      + (next ? '<a class="btn big" href="' + next.href + '">' + (nd ? 'Continua' : 'Comincia') + ': ' + esc(next.t) + '</a>' : '<a class="btn big" href="#esame">Rileggi «La sera prima»</a>')
      + '<div class="bar" aria-hidden="true"><i style="width:' + Math.round(100 * nd / sess.length) + '%"></i></div><p class="what">' + nd + ' passi su ' + sess.length + ' fatti.</p></section>';
    if (dl === 1) h += '<section class="card"><p class="fine" style="margin:0">Domani c’è lo scritto: se oggi fai la giornata, non allungarla e finisci entro le ' + end + '. Dopo, niente.</p></section>';
  }
  h += '<section class="card"><div class="dtr"><label class="dt" for="startAt">Inizi alle</label><input type="time" id="startAt" value="' + esc(S.start || '09:00') + '"><span class="dl">Fine alle ' + end + '</span></div>'
    + '<p class="what">Studio vero: circa ' + hm(work) + ' minuti, con due pause e il pranzo. Gli orari sono una guida: se un passo finisce prima, passa al successivo.</p>'
    + '<ol class="tl">' + rows.map(r => {
      if (r.br) return '<li class="brk"><span class="tt">' + r.from + '</span><span class="tb"><b>' + esc(r.t) + ' · ' + r.min + ' min</b><small>' + esc(r.d) + '</small></span></li>';
      const d = DONE[r.id]();
      return '<li><a class="tli' + (d ? ' done' : next && next.id === r.id ? ' now' : '') + '" href="' + r.href + '"><span class="tt">' + r.from + '<br>' + r.to + '</span><span class="tb"><b>' + esc(r.t) + '</b><small>' + esc(r.d) + '</small></span><span class="ck">' + (d ? TICK : '') + '</span></a></li>';
    }).join('') + '</ol></section>';
  h += '<section class="card"><label class="dt" for="examDate">Data dello scritto</label><div class="dtr"><input type="date" id="examDate" value="' + esc(S.exam) + '">'
    + '<span class="dl">' + (dl === null ? 'Facoltativa' : dl > 1 ? 'Mancano ' + plural(dl, 'giorno', 'giorni') : dl === 1 ? 'È domani' : dl === 0 ? 'È oggi' : 'È passata') + '</span></div></section>';
  h += '<details class="card fold"><summary>Come funziona la giornata</summary><div class="rich">' + D.metodo + '</div></details>';
  h += '<details class="card fold"><summary>Perché si ripassa così</summary><div class="rich">'
    + '<p>I sei Vero/Falso di ogni foglio sono tutti teoria: un enunciato con le sue ipotesi, una freccia tra due proprietà, un controesempio. Nelle ' + ST.nd + ' prove i ' + ST.nvf + ' Vero/Falso reali sono sparsi su nove capitoli, e il ' + ST.vf_true + '% è vero: non c’è un trucco per tirare a indovinare, bisogna conoscere le ipotesi esatte.</p>'
    + '<p>Per questo ogni capitolo ha lo stesso schema: la domanda di teoria del corso con la risposta, i ' + ST.ncon + ' concetti in cui si raggruppano i Vero/Falso con le regole vere e false, e quattro quesiti reali da fare subito. Il capitolo 8 (superfici) non ha mai avuto un Vero/Falso, ma i suoi teoremi compaiono nelle multiple e tra le ' + ST.nq + ' domande del corso.</p>'
    + '<p class="fine">Dai fogli non risulta se le domande di teoria del corso vengano chieste a parte: qui servono perché gli enunciati sono la materia dei Vero/Falso. Le risposte e le spiegazioni sono scritte da me, e gli enunciati sono quelli del manuale: confrontali con quelli del docente.</p></div></details>';
  h += '<p class="foot" id="sync" role="status">' + esc(syncText) + '</p>';
  return h;
}

/* ---------------------------------------------------------------- Vero/Falso reali con l'esito */
function vfCard(id, ans, ctx) {          // ans: undefined = non risposto, '' = non lo so, 'V'/'F'
  const v = VF[id], w = VW[id];
  let h = '<p class="qsrc">Vero o falso? · ' + esc(cap1(v.s || '')) + '</p><div class="qt">' + v.q + '</div>';
  if (ans === undefined) return h + '<div class="tf"><button class="btn" type="button" data-act="' + ctx + 'ans" data-id="' + id + '" data-a="V">Vero</button><button class="btn" type="button" data-act="' + ctx + 'ans" data-id="' + id + '" data-a="F">Falso</button></div>'
    + '<button class="link" type="button" data-act="' + ctx + 'ans" data-id="' + id + '" data-a="">Non lo so</button>';
  const ok = ans === v.a;
  return h + '<div class="fb ' + (ok ? 'ok' : 'no') + '"><b>' + (ok ? 'Giusto.' : ans === '' ? 'La risposta è' : 'Non proprio: la risposta è') + '</b> ' + v.r + '</div>' + (v.i ? '<div class="rich"><p>' + v.i + '</p></div>' : '')
    + '<details class="think"' + (ok ? '' : ' open') + '><summary>Perché, in generale · ' + CON[w.c].t + '</summary><div class="rich">' + w.w + '</div></details>';
}
const trainHTML = id => { const q = S.vq[id]; return '<article class="vfc" id="vf-' + id + '" data-ctx="t">' + vfCard(id, q && q.w === 't' && q.a !== undefined ? q.a : undefined, 't') + '</article>'; };
function redrawVf(id) {
  const el = document.getElementById('vf-' + id);
  if (!el) return;
  el.outerHTML = fx(trainHTML(id));
  markOverflow(document.getElementById('vf-' + id));
}
function recVF(id, a, w) {
  const ok = a === VF[id].a, q = S.vq[id] || { n: 0 };
  S.vq[id] = { v: ok ? 1 : 2, n: ok ? (q.n || 0) + 1 : 0, t: Date.now(), a, w: w || 'r' };
  return ok;
}

/* ---------------------------------------------------------------- diagnosi */
const DG = { cur: null };
function viewDiag() {
  let cur = DG.cur && DIAG.includes(DG.cur) ? DG.cur : DIAG.find(i => !S.dq[i]);
  if (!cur) return diagSummary();
  const n = DIAG.indexOf(cur), a = S.dq[cur];
  let h = '<a class="back" href="#giorno">‹ Giorno</a><section class="hero"><p class="when">Domanda ' + (n + 1) + ' di ' + DIAG.length + ' · capitolo ' + VW[cur].ch + '</p>'
    + '<div class="bar" aria-hidden="true"><i style="width:' + Math.round(100 * (n + (a ? 1 : 0)) / DIAG.length) + '%"></i></div></section><section class="card">';
  h += vfCard(cur, a ? a.a : undefined, 'd');
  if (!a) h += '<p class="what">Come all’esame: senza aiuti. Se non lo sai, «Non lo so» è una risposta onesta.</p>';
  else h += '<button class="btn big" type="button" data-act="dnext">' + (n + 1 < DIAG.length ? 'Avanti' : 'Vedi il risultato') + '</button>';
  return h + '</section>';
}
function diagSummary() {
  const ok = DIAG.filter(i => S.dq[i].ok).length;
  let h = '<a class="back" href="#giorno">‹ Giorno</a><section class="hero"><h1>Diagnosi fatta</h1><p class="sub">Vero/Falso giusti: <b>' + ok + ' su ' + DIAG.length + '</b>.</p>'
    + '<p class="what">Sono due quesiti per capitolo: indicano dove guardare per primo, non misurano tutto. I capitoli con un errore passano in cima e ottengono più minuti.</p></section>';
  h += '<section class="card"><h2>Capitolo per capitolo</h2><div class="list">' + orderCh().map(n => {
    const ev = DIAG.filter(i => VW[i].ch === n).map(i => S.dq[i]), good = ev.filter(e => e.ok).length;
    const note = ev.length ? good + ' su ' + ev.length + (good === ev.length ? ' giusti' : ' giusti · da riparare') : 'nessun Vero/Falso reale: solo teoria';
    return '<a class="blk' + (ev.length && good === ev.length ? ' done' : '') + '" href="#c-' + n + '"><span class="ck">' + (ev.length && good === ev.length ? TICK : '') + '</span><span class="bt"><b>' + chTitle(n) + '</b><small>' + note + '</small></span><span class="ar" aria-hidden="true">›</span></a>';
  }).join('') + '</div></section>';
  return h + '<a class="btn big" href="#capitoli">Vai ai capitoli</a>';
}

/* ---------------------------------------------------------------- Capitoli */
function viewCapitoli() {
  const nf = CH.filter(c => flag('c' + c.n)).length, ord = orderCh();
  let h = '<section class="hero"><h1>I capitoli</h1><p class="sub">Dieci capitoli, in due parti. In cima quelli dove hai perso punti nella diagnosi. Per ognuno: le domande di teoria con la risposta, i concetti dei Vero/Falso, quattro quesiti reali.</p>'
    + '<div class="meter"><b>' + nf + ' su ' + CH.length + '</b><span>capitoli segnati</span><span class="dots" aria-hidden="true">' + ord.map(n => '<i' + (flag('c' + n) ? ' class="on"' : '') + '></i>').join('') + '</span></div></section>';
  [0, 1].forEach(k => {
    h += '<h2 class="part">' + (k ? 'Seconda parte' : 'Prima parte') + ' · circa ' + partMin(k) + ' minuti</h2><div class="list">';
    partChs(k).forEach(n => {
      const c = CHM[n], f = flag('c' + n), st = cStatus(n);
      const meta = (c.nvf ? plural(c.nvf, 'Vero/Falso reale', 'Vero/Falso reali') : 'nessun Vero/Falso reale') + ' · ' + plural(c.tq.length, 'domanda', 'domande') + ' · circa ' + chMin(n) + ' min';
      h += '<a class="blk' + (f ? ' done' : '') + '" href="#c-' + n + '"><span class="ck">' + (f ? TICK : '') + '</span><span class="bt"><b>' + chTitle(n) + '</b><small>' + (f === 1 ? 'Segnato: mi viene' : f === 2 ? 'Segnato: da riparare' : LABEL[st]) + ' · ' + meta + '</small></span><span class="ar" aria-hidden="true">›</span></a>';
    });
    h += '</div>';
  });
  return h + '<p class="what">Il capitolo 8 (superfici) non ha mai avuto un Vero/Falso nei fogli: ha solo teoria e le multiple.</p>';
}
const tqCard = id => {
  const t = TQ[id], f = tqFlag(id);
  return '<details class="tqc' + (f === 1 ? ' got' : f === 2 ? ' redo' : '') + '" id="tq-' + id + '"><summary><span class="mk" aria-hidden="true">' + (f === 1 ? '✓' : f === 2 ? '↻' : '') + '</span><span class="tqq">' + t.q + '</span></summary>'
    + '<div class="tqa"><div class="rich">' + t.a + '</div><div class="vbtns"><button class="btn' + (f === 1 ? ' on' : '') + '" type="button" data-act="tq" data-id="' + id + '" data-v="1">La so</button>'
    + '<button class="btn alt' + (f === 2 ? ' on' : '') + '" type="button" data-act="tq" data-id="' + id + '" data-v="2">Da rivedere</button></div></div></details>';
};
const conCard = (id, open) => {
  const k = CON[id];
  return '<details class="cc"' + (open ? ' open' : '') + '><summary><b>' + k.t + '</b><small>' + (k.n ? plural(k.n, 'quesito reale', 'quesiti reali') : 'nessun quesito reale') + '</small></summary><div class="rich">'
    + '<p class="key">' + k.k + '</p><p class="how"><span class="lab">Come si legge</span> ' + k.c + '</p>'
    + k.r.map(r => '<div class="rule"><p><span class="vv">Vera</span> ' + r.v + '</p>' + (r.f ? '<p><span class="ff">Falsa</span> ' + r.f + '</p>' : '') + '<div class="why"><span class="lab">Perché</span>' + r.w + '</div></div>').join('') + '</div></details>';
};
function viewCap(n) {
  const c = CHM[n];
  if (!c) return viewCapitoli();
  const f = flag('c' + n), st = cStatus(n), ord = orderCh(), nx = ord[ord.indexOf(n) + 1], tr = TRAIN[n] || [];
  let h = '<a class="back" href="#capitoli">‹ Capitoli</a><section class="hero"><p class="tier' + (st === 'weak' ? ' t2' : '') + '">' + LABEL[st] + '</p><h1>' + chTitle(n) + '</h1>'
    + '<p class="what">' + (c.nvf ? plural(c.nvf, 'Vero/Falso reale', 'Vero/Falso reali') + ' in ' + ST.nd + ' prove, ' + c.rec + ' negli ultimi ' + ST.streak + ' fogli' : 'Nessun Vero/Falso reale in ' + ST.nd + ' prove: esce solo nelle multiple')
    + ' · ' + plural(c.tq.length, 'domanda di teoria', 'domande di teoria') + '.</p></section>';
  h += '<section class="card"><h2>Le domande di teoria</h2><p class="what" style="margin-top:0">Per ognuna prova a rispondere a voce, poi apri. Gli enunciati sono quelli del manuale, parola per parola: nei Vero/Falso conta ogni ipotesi.</p>' + c.tq.map(tqCard).join('') + '</section>';
  if (c.cons.length) h += '<section class="card"><h2>Come escono nei Vero/Falso</h2><p class="what" style="margin-top:0">Ogni concetto ha le frasi vere e le loro versioni false, con il perché.</p>' + c.cons.map((k, i) => conCard(k, i === 0)).join('') + '</section>';
  if (tr.length) h += '<section class="card"><h2>Ora tu: quattro quesiti reali</h2><p class="what" style="margin-top:0">Rispondi, poi leggi perché. Se sbagli, la regola si apre da sola.</p>' + tr.map(trainHTML).join('') + '</section>';
  h += '<section class="card verdict"><h2>Com’è andata?</h2><div class="vbtns"><button class="btn' + (f === 1 ? ' on' : '') + '" type="button" data-act="flag" data-v="1" data-id="c' + n + '">Mi viene</button>'
    + '<button class="btn alt' + (f === 2 ? ' on' : '') + '" type="button" data-act="flag" data-v="2" data-id="c' + n + '">Da riparare</button></div>'
    + '<p class="what">' + (f === 1 ? 'Segnato: mi viene.' : f === 2 ? 'Segnato: da riparare. Dopo il ripasso delle domande segnate si passa oltre: ogni capitolo vale un pezzo di un solo foglio.' : 'Una risposta onesta basta: «Da riparare» non è un fallimento.') + '</p>'
    + (nx ? '<a class="btn ghost" href="#c-' + nx + '">Prossimo: ' + chTitle(nx) + '</a>' : '<a class="btn ghost" href="#giorno">Torna al piano</a>') + '</section>';
  return h;
}

/* ---------------------------------------------------------------- Domande da rivedere */
function viewDomande() {
  const due = dueTq(), d = on('ss', 'dom'), got = TQIDS.filter(t => tqFlag(t) === 1).length;
  let h = '<a class="back" href="#giorno">‹ Giorno</a><section class="hero"><h1>' + (due.length ? 'Domande da rivedere: ' + due.length : 'Nessuna domanda da rivedere') + '</h1>'
    + '<p class="sub">' + (due.length ? 'Sono le domande che hai segnato «da rivedere». Rispondi a voce prima di aprire; poi segna «La so» se ti è uscita, o lasciala così.' : 'Non hai segnato nessuna domanda come «da rivedere»: puoi chiudere questo passo.') + '</p>'
    + '<p class="what">Domande segnate «La so»: ' + got + ' su ' + TQIDS.length + '.</p></section>';
  h += due.map(id => '<section class="card"><p class="qsrc">Capitolo ' + TQ[id].ch + '</p>' + tqCard(id) + '</section>').join('');
  h += '<section class="card verdict"><button class="btn' + (d ? ' on' : '') + '" type="button" data-act="ss" data-id="dom">' + (d ? 'Segnato come fatto' : 'Chiudi questa parte') + '</button></section>';
  return h;
}

/* ---------------------------------------------------------------- Vero/Falso */
function viewVF() {
  const r = roundsToday(), seen = VFIDS.filter(i => S.vq[i]).length, again = VFIDS.filter(i => S.vq[i] && S.vq[i].v === 2).length;
  return '<section class="hero"><h1>Vero/Falso</h1><p class="sub">Giri da sei affermazioni vere degli appelli, di capitoli e concetti diversi: è così che escono. Rispondi, scopri perché, vai avanti. Le sbagliate tornano nei giri dopo.</p>'
    + (ROUND.ids.length && ROUND.i < ROUND.ids.length ? '<a class="btn big" href="#giro">Riprendi il giro (' + (ROUND.i + 1) + ' di ' + ROUND.ids.length + ')</a>' : '<a class="btn big" href="#giro" data-act="newround">' + (r ? 'Un altro giro' : 'Fai il primo giro') + '</a>')
    + '<div class="bar" aria-hidden="true"><i style="width:' + Math.min(100, Math.round(25 * r)) + '%"></i></div><p class="what">' + (r >= 4 ? 'Quattro giri fatti oggi: questa parte è chiusa.' : r + ' giri su 4 fatti oggi.') + (seen ? ' Hai visto ' + seen + ' affermazioni su ' + VFIDS.length + (again ? ', ' + again + ' da rivedere' : '') + '.' : '') + '</p></section>'
    + '<section class="card"><h2>Prima di cominciare</h2><a class="blk" href="#frecce"><span class="ck">' + (flag('fr') ? TICK : '') + '</span><span class="bt"><b>Le frecce</b><small>I controesempi che tornano e come leggere un’affermazione, 5 minuti</small></span><span class="ar" aria-hidden="true">›</span></a></section>'
    + '<section class="card"><h2>Come si guadagna qui</h2><div class="rich"><p>Non c’è un trucco: nei fogli veri il ' + ST.vf_true + '% dei Vero/Falso è vero, quindi «nel dubbio dì falso» non funziona. Si guadagna riconoscendo la stessa decina di errori.</p>'
    + '<p>Con la vecchia modalità rispondi sempre: anche a caso valgono in media mezzo punto ciascuno. Con la nuova, rispondi solo se propendi per una delle due.</p></div></section>';
}

/* ---------------------------------------------------------------- giri di Vero/Falso */
const ROUND = { ids: [], i: 0, res: [], answered: false };
function pickRound() {
  const now = Date.now(), W = i => {
    const q = S.vq[i];
    let w = !q ? 3 : q.v === 2 ? 4 : (q.n >= 2 ? (now - q.t > 3 * 86400000 ? 0.6 : 0.12) : 1.2);
    return w * (0.6 + 0.8 * CW[VW[i].c] / CWMAX) * (VW[i].rec ? 1.25 : 1) * (0.7 + Math.random() * 0.6);
  };
  const ids = [], usedC = new Set(), last = new Set(ROUND.ids);
  while (ids.length < 6) {
    let pool = VFIDS.filter(i => !ids.includes(i) && !last.has(i) && !usedC.has(VW[i].c));
    if (!pool.length) pool = VFIDS.filter(i => !ids.includes(i) && !usedC.has(VW[i].c));
    if (!pool.length) pool = VFIDS.filter(i => !ids.includes(i));
    const ws = pool.map(W), tot = ws.reduce((a, b) => a + b, 0);
    let r = Math.random() * tot, k = 0;
    while (k < pool.length - 1 && (r -= ws[k]) > 0) k++;
    ids.push(pool[k]); usedC.add(VW[pool[k]].c);
  }
  ROUND.ids = ids; ROUND.i = 0; ROUND.res = []; ROUND.answered = false;
}
function viewGiro() {
  if (!ROUND.ids.length) pickRound();
  if (ROUND.i >= ROUND.ids.length) return giroEnd();
  const id = ROUND.ids[ROUND.i], v = VF[id], w = VW[id];
  const ans = ROUND.answered ? ROUND.res[ROUND.i] : null;
  let h = '<a class="back" href="#vf">‹ Vero/Falso</a><section class="hero"><p class="when">Affermazione ' + (ROUND.i + 1) + ' di ' + ROUND.ids.length + '</p>'
    + '<div class="bar" aria-hidden="true"><i style="width:' + Math.round(100 * (ROUND.i + (ans ? 1 : 0)) / ROUND.ids.length) + '%"></i></div></section>';
  h += '<section class="card"><p class="qsrc">Vero o falso? · ' + esc(cap1(v.s || '')) + '</p><div class="qt">' + v.q + '</div>';
  if (!ans) h += '<div class="tf"><button class="btn" type="button" data-act="ans" data-a="V">Vero</button><button class="btn" type="button" data-act="ans" data-a="F">Falso</button></div>'
    + '<button class="link" type="button" data-act="ans" data-a="">Non lo so</button>';
  else {
    const ok = ans.a === v.a;
    h += '<div class="fb ' + (ans.a === '' ? 'nd' : ok ? 'ok' : 'no') + '"><b>' + (ok ? 'Giusto.' : ans.a === '' ? 'La risposta è' : 'Non proprio: la risposta è') + '</b> ' + v.r + '</div>'
      + (v.i ? '<div class="rich"><p>' + v.i + '</p></div>' : '')
      + '<details class="think"><summary>Perché, in generale · ' + CON[w.c].t + '</summary><div class="rich">' + w.w + '</div></details>'
      + '<button class="btn big" type="button" data-act="nextq">' + (ROUND.i + 1 < ROUND.ids.length ? 'Avanti' : 'Vedi come è andata') + '</button>';
  }
  return h + '</section>';
}
function giroEnd() {
  const ok = ROUND.res.filter((r, k) => r.a === VF[ROUND.ids[k]].a).length, blank = ROUND.res.filter(r => r.a === '').length, ko = ROUND.res.length - ok - blank;
  return '<section class="hero"><h1>Giro finito</h1><p class="sub">' + plural(ok, 'giusta', 'giuste') + (ko ? ', ' + plural(ko, 'sbagliata', 'sbagliate') : '') + (blank ? ', ' + plural(blank, 'lasciata', 'lasciate') : '') + '. Le sbagliate e le lasciate tornano nei prossimi giri.</p>'
    + '<div class="vbtns"><a class="btn" href="#giro" data-act="newround">Un altro giro</a><a class="btn ghost" href="#giorno">Basta per ora</a></div>'
    + '<p class="what">Oggi ne servono quattro, di seguito o a pezzi. Quando li hai fatti, questa parte è chiusa.</p></section>';
}



/* ---------------------------------------------------------------- le frecce */
function viewFrecce() {
  const f = flag('fr');
  return '<a class="back" href="#vf">‹ Vero/Falso</a><section class="hero"><h1>Le frecce</h1><p class="sub">Quasi ogni Vero/Falso è una freccia: «se A, allora B». Il falso è quasi sempre la freccia al contrario, o una freccia senza le ipotesi giuste.</p></section>'
    + '<section class="card"><h2>Quattro domande prima di rispondere</h2><ol class="steps"><li>Leggi due volte e cerchia i quantificatori: «per ogni», «esiste», «sempre», «se e solo se».</li>'
    + '<li>Se c’è una freccia, controlla la direzione e le ipotesi: dominio, classe <span class="m">C<sup>1</sup></span>, insieme aperto.</li>'
    + '<li>Cerca il controesempio qui sotto: spesso è uno di questi.</li>'
    + '<li>Se non lo trovi in poco tempo: nella vecchia modalità rispondi lo stesso; nella nuova, lascia in bianco se sei a metà.</li></ol></section>'
    + '<section class="card"><h2>I controesempi che tornano</h2><div class="tw"><table class="two"><thead><tr><th>Se dicono</th><th>Il controesempio</th></tr></thead><tbody>'
    + D.kit.map(r => '<tr><td>' + r[0] + '</td><td>' + r[1] + '</td></tr>').join('') + '</tbody></table></div></section>'
    + '<section class="card verdict"><div class="vbtns"><button class="btn' + (f ? ' on' : '') + '" type="button" data-act="flag" data-v="1" data-id="fr">' + (f ? 'Segnato come fatto' : 'Fatto') + '</button></div></section>';
}



/* ---------------------------------------------------------------- la prova di teoria */
let SIM = null, SIMT = 0;
const SIMMIN = 25;
function pickW(pool, w) {
  const ws = pool.map(w), tot = ws.reduce((a, b) => a + b, 0);
  let r = Math.random() * tot, k = 0;
  while (k < pool.length - 1 && (r -= ws[k]) > 0) k++;
  return pool[k];
}
const shuffle = a => { const b = a.slice(); for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; } return b; };
/* Diciotto Vero/Falso reali, due per capitolo, in tre mini-fogli da sei: come i sei Vero/Falso di un appello. */
function buildSheet() {
  const dset = new Set(DIAG), tset = new Set(Object.values(TRAIN).flat()), seenSim = new Set(S.sims.flatMap(x => x.ids));
  const firsts = [], seconds = [];
  shuffle(CHV).forEach(n => {
    const all = VFIDS.filter(i => VW[i].ch === n), got = [];
    for (let k = 0; k < 2; k++) {
      let pool = all.filter(i => !got.includes(i) && !dset.has(i) && !tset.has(i) && !seenSim.has(i) && !got.some(g => VW[g].c === VW[i].c));
      if (!pool.length) pool = all.filter(i => !got.includes(i) && !dset.has(i) && !tset.has(i) && !seenSim.has(i));
      if (!pool.length) pool = all.filter(i => !got.includes(i) && !dset.has(i) && !tset.has(i));
      if (!pool.length) pool = all.filter(i => !got.includes(i) && !dset.has(i));
      if (!pool.length) pool = all.filter(i => !got.includes(i));
      got.push(pickW(pool, j => (S.vq[j] ? 0.5 : 2) * (VW[j].rec ? 1.4 : 1)));
    }
    firsts.push(got[0]); seconds.push(got[1]);
  });
  const L = firsts.concat(seconds), ids = [];
  for (let k = 0; k < 3; k++) ids.push(...shuffle(L.slice(6 * k, 6 * k + 6)));
  return { ids, ans: {}, t0: Date.now(), limit: 0, res: null };
}
const partOf = k => SIM.ids.slice(6 * k, 6 * k + 6);
const vfStats = ids => {
  const r = [0, 0, 0];
  ids.forEach(i => { const a = SIM.ans[i]; if (!a) r[2]++; else if (a === VF[i].a) r[0]++; else r[1]++; });
  return r;
};
const needMc = pts => Math.max(0, Math.ceil((16 - pts) / 3));
function simSetupHTML() {
  const last = S.sims[S.sims.length - 1];
  return '<section class="hero"><h1>Prova di teoria</h1><p class="sub">Diciotto Vero/Falso reali, due per ogni capitolo che li ha, in tre mini-fogli da sei: sei è il numero di Vero/Falso di un appello. Sono quesiti che oggi non hai ancora visto. Senza aiuti, come all’esame.</p></section>'
    + '<section class="card"><h2>Come funziona</h2><ul class="lk"><li>Vecchia modalità: +2 se giusto, −1 se sbagliato. Nuova modalità: +1 e −1. In bianco vale 0. Alla fine vedi i punti con tutte e due.</li>'
    + '<li>Un foglio vero ha anche sette multiple da +3: qui non ci sono, quindi i punti qui sotto non si confrontano direttamente con la soglia di 16. Ti dico quante multiple giuste servirebbero ancora per arrivarci.</li>'
    + '<li>Il cronometro è facoltativo: la durata dell’esame non è stampata sui fogli e i ' + SIMMIN + ' minuti sono una mia stima.</li></ul>'
    + '<label class="chk"><input type="checkbox" id="simTimer" checked><span>Con il cronometro (' + SIMMIN + ' minuti)</span></label><button class="btn big" type="button" data-act="simstart">Comincia la prova</button></section>'
    + (last ? '<section class="card"><h2>Ultima prova</h2><p>' + dateLong(new Date(last.t)) + ', ore ' + new Date(last.t).toTimeString().slice(0, 5) + ': <b>' + last.old + '</b> su 36 (vecchia), <b>' + last.nw + '</b> su 18 (nuova), sui diciotto Vero/Falso.</p></section>' : '');
}
function simVF(id) {
  const v = VF[id], a = SIM.ans[id];
  return '<p class="qsrc">Vero o falso? · ' + esc(cap1(v.s || '')) + '</p><div class="qt">' + v.q + '</div><div class="tf"><button type="button" class="btn ghost' + (a === 'V' ? ' pick' : '') + '" data-act="sv" data-id="' + id + '" data-a="V" aria-pressed="' + (a === 'V') + '">Vero</button>'
    + '<button type="button" class="btn ghost' + (a === 'F' ? ' pick' : '') + '" data-act="sv" data-id="' + id + '" data-a="F" aria-pressed="' + (a === 'F') + '">Falso</button></div>';
}
const simQ = (id, i) => '<section class="card sq" id="sq-' + id + '"><p class="what" style="margin-top:0"><b>Domanda ' + (i % 6 + 1) + '</b> · ' + esc(cap1(VF[id].s || '')) + '</p>' + simVF(id) + '</section>';
function viewProvaRun() {
  if (!SIM || SIM.res) { location.hash = '#prova'; return ''; }
  const done = SIM.ids.filter(i => SIM.ans[i]).length;
  return '<div class="simbar"><span id="simcount">' + done + ' risposte su ' + SIM.ids.length + '</span>' + (SIM.limit ? '<span class="timer" id="timer">' + SIMMIN + ':00</span>' : '') + '</div>'
    + '<p class="what">Tocca per scegliere, tocca di nuovo per togliere. Quello che lasci in bianco vale 0.</p>'
    + [0, 1, 2].map(k => '<h2 class="part">Mini-foglio ' + (k + 1) + ' di 3</h2>' + partOf(k).map((id, j) => simQ(id, 6 * k + j)).join('')).join('')
    + '<button class="btn big" type="button" data-act="simfin">Consegna</button>';
}
function simTick() {
  const el = $('#timer');
  if (!el || !SIM || !SIM.limit || SIM.res) { clearInterval(SIMT); SIMT = 0; return; }
  const left = SIM.t0 + SIM.limit - Date.now(), s = Math.abs(Math.round(left / 1000));
  el.textContent = (left < 0 ? '−' : '') + String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0');
  el.classList.toggle('low', left < 3 * 60 * 1000);
}
function simFinish() {
  const t = Date.now(), parts = [0, 1, 2].map(k => { const st = vfStats(partOf(k)); return { vf: st, old: st[0] * 2 - st[1], nw: st[0] - st[1] }; });
  SIM.ids.forEach(i => recVF(i, SIM.ans[i] || '', 's'));
  const vf = vfStats(SIM.ids);
  SIM.res = { parts, vf, old: vf[0] * 2 - vf[1], nw: vf[0] - vf[1], ms: t - SIM.t0 };
  S.sims.push({ t, ids: SIM.ids.slice(), vf, old: SIM.res.old, nw: SIM.res.nw, ms: SIM.res.ms });
  S.sims = S.sims.slice(-20); save();
}
function simResultHTML() {
  const r = SIM.res, mins = Math.max(1, Math.round(r.ms / 60000));
  let h = '<section class="hero"><h1>Prova consegnata</h1><p class="sub">Tempo: ' + plural(mins, 'minuto', 'minuti') + '. Vero/Falso: ' + plural(r.vf[0], 'giusto', 'giusti') + ', ' + plural(r.vf[1], 'sbagliato', 'sbagliati') + ', ' + r.vf[2] + ' in bianco.</p>'
    + '<div class="res"><div><span>Vecchia modalità</span><b>' + r.old + '</b><small>su 36 (tre mini-fogli)</small></div><div><span>Nuova modalità</span><b>' + r.nw + '</b><small>su 18 (tre mini-fogli)</small></div></div>'
    + '<p class="what">I punti sono sui diciotto Vero/Falso. Un foglio vero ne ha sei, quindi i punti medi di un foglio sono circa un terzo di questi.</p></section>';
  h += '<section class="card"><h2>Mini-foglio per mini-foglio</h2><p class="what" style="margin-top:0">Quante multiple giuste ti servirebbero ancora per arrivare a 16, se tutte le altre multiple valessero 0 (è il caso peggiore, senza errori).</p><div class="tw"><table class="two"><thead><tr><th>Mini-foglio</th><th>Vecchia</th><th>Nuova</th></tr></thead><tbody>'
    + r.parts.map((p, k) => '<tr><td>' + (k + 1) + ' · ' + p.vf[0] + ' giusti, ' + p.vf[1] + ' sbagliati, ' + p.vf[2] + ' in bianco</td><td>' + p.old + ' su 12 · servono ' + needMc(p.old) + ' multiple giuste</td><td>' + p.nw + ' su 6 · servono ' + needMc(p.nw) + ' multiple giuste</td></tr>').join('') + '</tbody></table></div></section>';
  const by = {};
  SIM.ids.forEach(i => { const n = VW[i].ch, o = by[n] || (by[n] = [0, 0]); o[1]++; if (SIM.ans[i] === VF[i].a) o[0]++; });
  h += '<section class="card"><h2>Per capitolo</h2><div class="list">' + Object.keys(by).map(Number).sort((a, b) => a - b).map(n => {
    const [g, t] = by[n], full = g === t;
    return '<a class="blk' + (full ? ' done' : '') + '" href="#c-' + n + '"><span class="ck">' + (full ? TICK : '') + '</span><span class="bt"><b>' + chTitle(n) + '</b><small>' + g + ' giusti su ' + t + (full ? '' : ' · da riguardare') + '</small></span><span class="ar" aria-hidden="true">›</span></a>';
  }).join('') + '</div></section>';
  h += '<section class="card"><h2>Domanda per domanda</h2>' + SIM.ids.map((i, k) => {
    const a = SIM.ans[i], ok = a === VF[i].a, blank = !a;
    return '<details class="rq ' + (blank ? 'bl' : ok ? 'ok' : 'no') + '"' + (ok ? '' : ' open') + '><summary><span class="dot"></span><b>' + (k + 1) + '</b> ' + esc(cap1(VF[i].s || '')) + ' · ' + (blank ? 'in bianco' : ok ? 'giusta' : 'sbagliata') + '</summary>'
      + '<div class="qt">' + VF[i].q + '</div><div class="fb ' + (ok ? 'ok' : 'no') + '"><b>' + (ok ? 'Giusto.' : blank ? 'In bianco: la risposta è' : 'Non proprio: la risposta è') + '</b> ' + VF[i].r + '</div>' + (VF[i].i ? '<div class="rich"><p>' + VF[i].i + '</p></div>' : '')
      + '<details class="think"><summary>Perché, in generale · ' + CON[VW[i].c].t + '</summary><div class="rich">' + VW[i].w + '</div></details></details>';
  }).join('') + '</section>';
  return h + '<p class="what">Una prova sola è un’indicazione: i quesiti sono reali ma il foglio l’ho composto io. Conta di più se resti sopra la media in più prove.</p><div class="vbtns"><a class="btn" href="#errori">Rivedi gli errori</a><button class="btn ghost" type="button" data-act="simagain">Un’altra prova</button></div>';
}
const viewProva = () => (SIM && SIM.res ? simResultHTML() : simSetupHTML());

/* ---------------------------------------------------------------- errori */
function viewErrori() {
  const list = errors(), d = on('ss', 'err'), shown = list.slice(0, 12);
  let h = '<a class="back" href="#giorno">‹ Giorno</a><section class="hero"><h1>' + (list.length ? 'Errori da rivedere: ' + list.length : 'Nessun errore da rivedere') + '</h1>'
    + '<p class="sub">' + (list.length ? 'Sono i Vero/Falso che hai sbagliato o lasciato. Leggi la regola, e quando hai capito il punto premi «Ho capito». Non serve rifarli.' : 'Hai chiuso tutto. Se non hai ancora fatto la diagnosi o la prova, torna qui dopo.') + '</p></section>';
  h += shown.map(x => {
    const v = VF[x.id], w = VW[x.id];
    return '<section class="card"><p class="qsrc">Vero/Falso · ' + esc(cap1(v.s || '')) + '</p><div class="qt">' + v.q + '</div><div class="fb no"><b>La risposta è</b> ' + v.r + '</div>' + (v.i ? '<div class="rich"><p>' + v.i + '</p></div>' : '')
      + '<details class="think" open><summary>Perché, in generale · ' + CON[w.c].t + '</summary><div class="rich">' + w.w + '</div></details>'
      + '<p class="what"><a href="#c-' + w.ch + '">Torna al capitolo ' + w.ch + '</a></p><button class="btn" type="button" data-act="rv" data-id="' + x.id + '">Ho capito</button></section>';
  }).join('');
  if (list.length > shown.length) h += '<p class="what">Altri ' + (list.length - shown.length) + ' dopo questi. Per oggi bastano i primi dodici.</p>';
  h += '<section class="card verdict"><button class="btn' + (d ? ' on' : '') + '" type="button" data-act="ss" data-id="err">' + (d ? 'Segnato come fatto' : 'Chiudi questa parte') + '</button></section>';
  return h;
}

/* ---------------------------------------------------------------- sei pronto? */
const CHECK = [
  ['c-1', 'Capitoli', 'Limiti e continuità', 'Dico cosa sono aperto, chiuso, limitato e compatto, e come si mostra che un limite non esiste con due percorsi.'],
  ['c-2', 'Capitoli', 'Derivate e differenziabilità', 'Dico quali frecce valgono tra continuità, derivabilità e differenziabilità, e quali non si invertono.'],
  ['c-3', 'Capitoli', 'Massimi e minimi', 'Dico cosa dà Fermat, cosa dà l’Hessiana anche con determinante nullo, e come cerco gli estremi assoluti su un chiuso e limitato.'],
  ['c-4', 'Capitoli', 'Coordinate e operatori', 'Scrivo polari, cilindriche e sferiche con il loro Jacobiano, e dico dominio e codominio di gradiente, divergenza e rotore.'],
  ['c-5', 'Capitoli', 'Integrali multipli', 'Enuncio la riduzione sul dominio normale e il cambio di variabili, e scrivo l’elemento d’area in polari.'],
  ['c-6', 'Capitoli', 'Curve', 'Distinguo curva regolare, chiusa e semplice, e scrivo la lunghezza e l’integrale di prima specie.'],
  ['c-7', 'Capitoli', 'Campi e Green', 'Dico quando un campo è conservativo, che il dominio conta, cos’è il potenziale, e scrivo Green.'],
  ['c-8', 'Capitoli', 'Superfici, Gauss e Stokes', 'Enuncio divergenza e Stokes con le loro ipotesi e il legame con Green.'],
  ['c-9', 'Capitoli', 'Equazioni differenziali', 'Enuncio esistenza e unicità locale e so descrivere le separabili e le lineari del primo e del secondo ordine.'],
  ['c-10', 'Capitoli', 'Serie', 'Enuncio la condizione necessaria, i criteri, Leibniz, il raggio di convergenza e gli sviluppi di Taylor.'],
  ['c-frecce', 'Vero/Falso', 'Le frecce', 'Davanti a un Vero/Falso cerco la freccia, l’ipotesi che manca e un controesempio.'],
  ['c-contro', 'Vero/Falso', 'I controesempi', 'Ricordo almeno otto controesempi della lista delle frecce.'],
  ['c-quando', 'Esame', 'Quando rispondere', 'So quando rispondere e quando lasciare in bianco, con le due modalità.'],
  ['c-form', 'Esame', 'Il formulario', 'È ricopiato e so dove trovare ogni enunciato.']
];
function viewPronto() {
  const n = CHECK.filter(c => on('ck', c[0])).length, last = S.sims[S.sims.length - 1], er = errors().length, d = on('ss', 'pron');
  const okVf = DIAG.filter(i => S.dq[i] && S.dq[i].ok).length, nc = CH.filter(c => flag('c' + c.n) === 1).length, nq = TQIDS.filter(t => tqFlag(t) === 1).length;
  let h = '<a class="back" href="#giorno">‹ Giorno</a><section class="hero"><h1>Sei pronto?</h1><p class="sub">Non c’è un voto. C’è una lista di cose che, se le sai dire e riconoscere, ti fanno prendere i punti dei Vero/Falso quando succede quello che succede di solito. Spunta solo quelle che sai fare adesso, senza guardare.</p></section>';
  h += '<section class="card"><h2>Cosa dice la giornata</h2><ul class="lk"><li>Diagnosi: ' + (diagDone() ? okVf + ' Vero/Falso giusti su ' + DIAG.length : 'non ancora fatta') + '.</li>'
    + '<li>Capitoli segnati «Mi viene»: ' + nc + ' su ' + CH.length + '. Domande di teoria segnate «La so»: ' + nq + ' su ' + TQIDS.length + '.</li>'
    + '<li>' + (last ? 'Ultima prova: ' + last.old + ' su 36 (vecchia), ' + last.nw + ' su 18 (nuova), sui diciotto Vero/Falso.' : 'Prova di teoria: non ancora fatta.') + '</li>'
    + '<li>Errori ancora da rivedere: ' + er + '.</li></ul></section>';
  ['Capitoli', 'Vero/Falso', 'Esame'].forEach(g => {
    const items = CHECK.filter(c => c[1] === g);
    h += '<section class="card"><h2>' + g + '</h2>' + items.map(c => '<label class="chk"><input type="checkbox" data-act="ck" data-id="' + c[0] + '"' + (on('ck', c[0]) ? ' checked' : '') + '><span><b>' + esc(c[2]) + '</b> ' + esc(c[3]) + '</span></label>').join('') + '</section>';
  });
  h += '<section class="card"><h2>Come leggerla</h2><div class="rich"><p>Hai spuntato <b>' + n + ' su ' + CHECK.length + '</b>. ' + (n >= 11 ? 'Sei in una buona posizione: quello che manca si recupera rileggendo un capitolo, non con altre ore.' : n >= 7 ? 'Ci sei quasi. Scegli la cosa che manca di più e dedicale un solo blocco di 25 minuti, non di più.' : 'Restano parecchie cose. Riapri i capitoli segnati «Da riparare», in cima alla pagina Capitoli, e rileggi solo quelli: non serve ripartire da capo.') + '</p>'
    + '<p class="fine">È un’autovalutazione e una guida, non una previsione del voto.</p></div></section>';
  h += '<section class="card"><h2>Poi basta</h2><div class="rich"><p>Il piano finisce qui. Stasera niente studio nuovo: al massimo rileggi il formulario per dieci minuti. Prepara documento e penne, vai a dormire a un’ora normale. Quello che hai rifatto oggi si fissa dormendo.</p></div><a class="btn ghost" href="#esame">Leggi «La sera prima» e «La mattina»</a></section>';
  h += '<section class="card verdict"><button class="btn' + (d ? ' on' : '') + '" type="button" data-act="ss" data-id="pron">' + (d ? 'Giornata chiusa' : 'Ho finito la giornata') + '</button></section>';
  return h;
}

/* ---------------------------------------------------------------- Esame */
const CALC = { mg: 5, ms: 0, vg: 3, vs: 3 };
function calcHTML() {
  const rows = [['mg', 'Multiple giuste', 7 - CALC.ms], ['ms', 'Multiple sbagliate', 7 - CALC.mg], ['vg', 'Vero/Falso giusti', 6 - CALC.vs], ['vs', 'Vero/Falso sbagliati', 6 - CALC.vg]];
  const old = CALC.mg * 3 - CALC.ms + CALC.vg * 2 - CALC.vs, nw = CALC.mg * 3 - CALC.ms + CALC.vg - CALC.vs;
  const verdict = x => x >= 16 ? 'Sopra la soglia' : 'Ti ' + (16 - x === 1 ? 'manca 1 punto' : 'mancano ' + (16 - x) + ' punti');
  return '<h3>Il tuo punteggio</h3><p class="what">I quesiti che non inserisci contano come lasciati in bianco: 0 punti.</p>'
    + rows.map(r => '<div class="stp-row"><span>' + r[1] + '</span><span class="stp"><button type="button" data-act="calc" data-k="' + r[0] + '" data-d="-1" aria-label="Meno ' + r[1] + '"' + (CALC[r[0]] <= 0 ? ' disabled' : '') + '>−</button><b>' + CALC[r[0]] + '</b>'
      + '<button type="button" data-act="calc" data-k="' + r[0] + '" data-d="1" aria-label="Più ' + r[1] + '"' + (CALC[r[0]] >= r[2] ? ' disabled' : '') + '>+</button></span></div>').join('')
    + '<div class="res"><div><span>Vecchia modalità</span><b>' + old + '</b><small>su 33 · ' + verdict(old) + '</small></div><div><span>Nuova modalità</span><b>' + nw + '</b><small>su 27 · ' + verdict(nw) + '</small></div></div>';
}
function viewEsame() {
  return '<section class="hero"><h1>L’esame</h1><p class="sub">Tutto quello che i fogli dicono sull’esame, e cosa fare prima e durante.</p></section><div class="card rich esame">' + D.esame + '</div>'
    + '<p class="foot" id="sync" role="status">' + esc(syncText) + '</p>';
}
