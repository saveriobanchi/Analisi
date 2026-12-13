'use strict';
/* Le schermate. Ogni funzione restituisce HTML con i segnaposto delle formule; show() li espande. */
const para = h => /^\s*<(p|ul|ol|div|table)/.test(h) ? h : '<p>' + h + '</p>';
const qBox = e => '<div class="qbox"><p class="qsrc">Quesito reale · ' + esc(cap1(e.s || '')) + '</p><div class="qt">' + e.q + '</div>'
  + (e.o ? '<ol class="qo">' + e.o.map(x => '<li><div>' + x + '</div></li>').join('') + '</ol>' : '') + '</div>';
const derHTML = k => '<details class="der"><summary>Da dove viene: ' + DER[k].t + '</summary><div>' + DER[k].h + '</div></details>';
const stepHTML = s => '<li><h4>' + s.t + '</h4><div class="fa">' + s.fa + '</div><div class="cv">' + s.conto + '</div>'
  + '<div class="why"><span class="lab">Perché</span>' + s.w + '</div>' + (s.o ? derHTML(s.o) : '') + '</li>';
const dateLong = d => cap1(d.toLocaleDateString('it-IT', { weekday: 'long', day: 'numeric', month: 'long' }));
const TICK = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4.5 10.5l3.6 3.6L15.5 6"/></svg>';


const STEPPER = { gid: '', i: 0 };
function stepperHTML(gid) {
  const g = GD[gid], e = EX[gid];
  return '<article class="stp" data-gd="' + gid + '">' + qBox(e) + '<div class="rec"><span class="lab">Come lo riconosci</span>' + para(g.r) + '</div>'
    + '<ol class="walk" id="walk"></ol><div class="stp-act" id="stpAct"><p class="what">Prima pensa a qual è il primo passo, poi tocca.</p>'
    + '<button class="btn" type="button" data-act="next">Mostra il primo passo</button><button class="link" type="button" data-act="all">Mostra tutto</button></div><div id="stpEnd"></div></article>';
}
function stepEnd(gid) {
  const g = GD[gid], e = EX[gid];
  return '<div class="opts"><h4>Le opzioni, una per una</h4><ol>' + g.o.map((o, i) => '<li' + (i + 1 === e.a ? ' class="ok"' : '') + '><div>'
    + (i + 1 === e.a ? '<span class="lab">Giusta.</span> ' : '') + o.replace(/^<p>/, '<span>').replace(/<\/p>$/, '</span>') + '</div></li>').join('') + '</ol></div>'
    + '<div class="mem"><span class="lab">Da ricordare</span>' + g.k + '</div>';
}

/* ---------------------------------------------------------------- il piano della giornata */
const PLAN = [
  { id: 'diag', t: 'Diagnosi', min: 35, href: '#diagnosi', d: 'Sette multiple e dieci Vero/Falso veri, senza aiuti. Serve a decidere dove lavorare, non a prendere un voto.' },
  { id: 'mult', t: 'Riparare le multiple', min: () => multMin(), href: '#multiple', d: 'Otto tipi di quesito. Quelli andati male prima e con più tempo, quelli giusti con un controllo rapido.' },
  { br: 1, t: 'Pausa', min: 15, d: 'Alzati, bevi, guarda fuori. Lontano dal telefono.' },
  { id: 'vf', t: 'Vero/Falso, cinque giri', min: 40, href: '#vf', d: 'Trenta affermazioni vere degli appelli. Ogni risposta dice anche perché.' },
  { br: 1, t: 'Pranzo', min: 60, d: 'Una pausa vera, senza guardare gli appunti.' },
  { id: 'form', t: 'Il formulario a mano', min: 60, href: '#formulario', d: 'Si ricopia un blocco alla volta: scriverlo è già ripasso.' },
  { br: 1, t: 'Pausa', min: 15, d: 'Prima della prova.' },
  { id: 'prova', t: 'Prova completa', min: 60, href: '#prova', d: 'Un foglio intero con il punteggio vero: 45 minuti per farla, 15 per vederla.' },
  { id: 'err', t: 'Errori da rivedere', min: 30, href: '#errori', d: 'Solo quello che hai sbagliato oggi, con la soluzione. Una volta capito, si chiude.' },
  { id: 'pron', t: 'Sei pronto?', min: 15, href: '#pronto', d: 'Una lista di cose che sai fare. Poi basta.' }
];
const DONE = {
  diag: () => diagDone(), mult: () => CORE.every(m => flag(m)), vf: () => roundsToday() >= 5, form: () => on('ss', 'form'),
  prova: () => simsToday().length > 0, err: () => on('ss', 'err'), pron: () => on('ss', 'pron')
};
const clock = min => { const [h, m] = (S.start || '09:00').split(':').map(Number), t = h * 60 + m + min; return String(Math.floor(t / 60) % 24).padStart(2, '0') + ':' + String(t % 60).padStart(2, '0'); };
function planRows() {
  let at = 0;
  return PLAN.map(p => { const min = typeof p.min === 'function' ? p.min() : p.min, r = Object.assign({}, p, { min, from: clock(at), to: clock(at + min) }); at += min; return r; });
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
    + '<p class="what">Studio vero: circa ' + hm(work) + ' minuti, con tre pause e il pranzo. Gli orari sono una guida: se un passo finisce prima, passa al successivo.</p>'
    + '<ol class="tl">' + rows.map(r => {
      if (r.br) return '<li class="brk"><span class="tt">' + r.from + '</span><span class="tb"><b>' + esc(r.t) + ' · ' + r.min + ' min</b><small>' + esc(r.d) + '</small></span></li>';
      const d = DONE[r.id]();
      return '<li><a class="tli' + (d ? ' done' : next && next.id === r.id ? ' now' : '') + '" href="' + r.href + '"><span class="tt">' + r.from + '<br>' + r.to + '</span><span class="tb"><b>' + esc(r.t) + '</b><small>' + esc(r.d) + '</small></span><span class="ck">' + (d ? TICK : '') + '</span></a></li>';
    }).join('') + '</ol></section>';
  h += '<section class="card"><label class="dt" for="examDate">Data dello scritto</label><div class="dtr"><input type="date" id="examDate" value="' + esc(S.exam) + '">'
    + '<span class="dl">' + (dl === null ? 'Facoltativa' : dl > 1 ? 'Mancano ' + plural(dl, 'giorno', 'giorni') : dl === 1 ? 'È domani' : dl === 0 ? 'È oggi' : 'È passata') + '</span></div></section>';
  h += '<details class="card fold"><summary>Come funziona la giornata</summary><div class="rich">' + D.metodo + '</div></details>';
  h += '<details class="card fold"><summary>Perché proprio queste cose</summary><div class="rich">'
    + '<p>Lo scritto sono sei Vero/Falso e sette multiple. Negli ultimi ' + ST.streak + ' fogli consecutivi le sette multiple sono uscite sempre dagli stessi sette argomenti (capitoli 2, 3, 5, 7, 8, 9 e 10), una per argomento, e in ogni argomento domina un tipo di quesito. Gli ' + ST.core + ' tipi del nucleo coprono in media ' + String(ST.core_avg).replace('.', ',') + ' multiple su 7 in quegli ultimi fogli e il ' + ST.core_all + '% delle ' + ST.nmc + ' multiple reali. Con cinque multiple giuste sei a 15 punti.</p>'
    + '<p>I Vero/Falso sono piatti: i 14 concetti più frequenti, su ' + ST.ncon + ', coprono solo il ' + ST.cov14 + '% dei ' + ST.nvf + ' quesiti reali, e il ' + ST.vf_true + '% è vero. Per questo si fa un lavoro ripetuto, non una scorciatoia.</p>'
    + '<p class="fine">È un modello costruito sui fogli passati: vale finché i fogli seguono lo stesso schema. Le soluzioni sono scritte da me e non dal docente.</p></div></details>';
  h += '<p class="foot" id="sync" role="status">' + esc(syncText) + '</p>';
  return h;
}

/* ---------------------------------------------------------------- quesiti reali con le opzioni */
const solHTML = (e, open) => '<details class="der"' + (open ? ' open' : '') + '><summary>La soluzione passo per passo</summary><div class="rich">' + (e.i ? '<p>' + e.i + '</p>' : '')
  + '<ol class="steps">' + e.st.map(s => '<li>' + s + '</li>').join('') + '</ol></div></details>';
function mcHTML(id, o) {
  const e = MCX[id], q = S.mq[id], sim = o.ctx === 's';
  const ans = sim ? (o.sel || 0) : (q && q.a != null ? q.a : 0), rev = sim ? !!o.reveal : !!(q && q.a != null);
  const ok = ans === e.a;
  return '<article class="mc" id="mc-' + id + '" data-ctx="' + o.ctx + '"><p class="qsrc">Quesito reale · ' + esc(cap1(e.s || '')) + '</p><div class="qt">' + e.q + '</div><div class="ops" role="group" aria-label="Opzioni">'
    + e.o.map((x, k) => '<button type="button" class="opt' + (rev ? (k + 1 === e.a ? ' ok' : k + 1 === ans ? ' no' : '') : (ans === k + 1 ? ' sel' : '')) + '" data-act="mcpick" data-id="' + id + '" data-k="' + (k + 1) + '"'
      + (rev ? ' disabled' : '') + ' aria-pressed="' + (ans === k + 1) + '"><b>' + (k + 1) + '</b><span>' + x + '</span></button>').join('') + '</div>'
    + (!rev && !sim ? '<button class="link" type="button" data-act="mcpick" data-id="' + id + '" data-k="-1">Non lo so</button>' : '')
    + (rev ? '<div class="fb ' + (ok ? 'ok' : 'no') + '"><b>' + (ok ? 'Giusta.' : ans > 0 ? 'Non proprio.' : 'Ecco la risposta.') + '</b> ' + (e.r || '') + '</div>' + solHTML(e, !ok) : '') + '</article>';
}
function redrawMc(id) {
  const el = document.getElementById('mc-' + id);
  if (!el) return;
  el.outerHTML = fx(mcHTML(id, { ctx: el.dataset.ctx, sel: SIM && SIM.ans[id] }));
  markOverflow(document.getElementById('mc-' + id));
}
function vfCard(id, ans, ctx) {          // ans: undefined = non risposto, '' = non lo so, 'V'/'F'
  const v = VF[id], w = VW[id];
  let h = '<p class="qsrc">Vero o falso? · ' + esc(cap1(v.s || '')) + '</p><div class="qt">' + v.q + '</div>';
  if (ans === undefined) return h + '<div class="tf"><button class="btn" type="button" data-act="' + ctx + 'ans" data-id="' + id + '" data-a="V">Vero</button><button class="btn" type="button" data-act="' + ctx + 'ans" data-id="' + id + '" data-a="F">Falso</button></div>'
    + '<button class="link" type="button" data-act="' + ctx + 'ans" data-id="' + id + '" data-a="">Non lo so</button>';
  const ok = ans === v.a;
  return h + '<div class="fb ' + (ok ? 'ok' : 'no') + '"><b>' + (ans === '' ? 'Ecco la risposta.' : ok ? 'Giusto.' : 'Non proprio.') + '</b> ' + v.r + '</div>' + (v.i ? '<div class="rich"><p>' + v.i + '</p></div>' : '')
    + '<details class="think"><summary>Perché, in generale · ' + CON[w.c].t + '</summary><div class="rich">' + w.w + '</div></details>';
}
function recVF(id, a) {
  const ok = a === VF[id].a, q = S.vq[id] || { n: 0 };
  S.vq[id] = { v: ok ? 1 : 2, n: ok ? (q.n || 0) + 1 : 0, t: Date.now() };
  return ok;
}

/* ---------------------------------------------------------------- diagnosi */
const DG = { cur: null };
const diagItems = () => DIAG.map(id => ({ k: 'mc', id })).concat(DIAGVF.map(id => ({ k: 'vf', id })));
function viewDiag() {
  const items = diagItems();
  let cur = DG.cur && items.find(x => x.id === DG.cur);
  if (!cur) cur = items.find(x => !S.dq[x.id]);
  if (!cur) return diagSummary();
  const n = items.indexOf(cur), a = S.dq[cur.id];
  let h = '<a class="back" href="#giorno">‹ Giorno</a><section class="hero"><p class="when">Domanda ' + (n + 1) + ' di ' + items.length + ' · ' + (cur.k === 'mc' ? 'multipla, capitolo ' + MM[cur.id].ch : 'Vero/Falso') + '</p>'
    + '<div class="bar" aria-hidden="true"><i style="width:' + Math.round(100 * (n + (a ? 1 : 0)) / items.length) + '%"></i></div></section><section class="card">';
  if (cur.k === 'mc') h += mcHTML(cur.id, { ctx: 'd' }) + (a ? '' : '<p class="what">Come all’esame: senza aiuti, circa 4 minuti. Se non ci arrivi, «Non lo so» è una risposta onesta.</p>');
  else h += vfCard(cur.id, a ? a.a : undefined, 'd');
  if (a) h += '<button class="btn big" type="button" data-act="dnext">' + (n + 1 < items.length ? 'Avanti' : 'Vedi il risultato') + '</button>';
  return h + '</section>';
}
function diagSummary() {
  const okMc = DIAG.filter(i => S.dq[i].ok).length, okVf = DIAGVF.filter(i => S.dq[i].ok).length;
  const missC = [...new Set(DIAGVF.filter(i => !S.dq[i].ok).map(i => VW[i].c))];
  let h = '<a class="back" href="#giorno">‹ Giorno</a><section class="hero"><h1>Diagnosi fatta</h1><p class="sub">Multiple: <b>' + okMc + ' su ' + DIAG.length + '</b> · Vero/Falso: <b>' + okVf + ' su ' + DIAGVF.length + '</b>.</p>'
    + '<p class="what">' + (okMc >= 5 ? 'Con cinque multiple giuste si arriva a 15 punti: sei già in zona, ora si tolgono le crepe.' : 'Con cinque multiple giuste si arriva a 15 punti. Non sei lontano: ogni tipo riparato oggi ne vale una.')
    + ' Sono sette quesiti, uno per capitolo: non misurano tutto, indicano dove guardare per primo.</p></section>';
  h += '<section class="card"><h2>Le sette multiple</h2><div class="list">' + DIAG.map(i => {
    const q = S.dq[i], m = MM[i].m, nm = MET[m] ? MET[m].t : 'Altro';
    return '<a class="blk' + (q.ok ? ' done' : '') + '" href="#m-' + m + '"><span class="ck">' + (q.ok ? TICK : '') + '</span><span class="bt"><b>' + esc(nm) + '</b><small>Capitolo ' + MM[i].ch + ' · ' + (q.ok ? 'giusta' : q.a > 0 ? 'sbagliata' : 'lasciata') + '</small></span><span class="ar" aria-hidden="true">›</span></a>';
  }).join('') + '</div></section>';
  h += '<section class="card"><h2>I dieci Vero/Falso</h2>' + (missC.length ? '<p class="what">Concetti dove hai sbagliato o lasciato:</p><ul class="lk">' + missC.map(c => '<li>' + CON[c].t + '</li>').join('') + '</ul>' : '<p>Tutti giusti. Nei cinque giri troverai concetti diversi.</p>') + '</section>';
  return h + '<a class="btn big" href="#multiple">Vai a riparare le multiple</a>';
}

/* ---------------------------------------------------------------- Multiple */
const LABEL = { weak: 'Da riparare', new: 'Da controllare', ok: 'Già solido: controllo rapido' };
function viewMultiple() {
  const ord = orderCore(), nf = CORE.filter(m => flag(m)).length, t2 = Object.keys(MET).filter(m => MET[m].tier === 2);
  let h = '<section class="hero"><h1>Riparare le multiple</h1><p class="sub">Otto tipi di quesito che escono quasi in ogni foglio. In cima i tipi dove hai perso punti. Per ognuno: come lo riconosci, i passi, la trappola, un quesito svolto e due da fare tu.</p>'
    + '<div class="meter"><b>' + nf + ' su ' + CORE.length + '</b><span>schede segnate</span><span class="dots" aria-hidden="true">' + CORE.map(m => '<i' + (flag(m) ? ' class="on"' : '') + '></i>').join('') + '</span></div></section><div class="list">';
  ord.forEach(m => {
    const st = mStatus(m), f = flag(m);
    h += '<a class="blk' + (f ? ' done' : '') + '" href="#m-' + m + '"><span class="ck">' + (f ? TICK : '') + '</span><span class="bt"><b>' + esc(MET[m].t) + '</b><small>' + (f === 1 ? 'Segnata: mi viene' : f === 2 ? 'Segnata: mi blocco' : LABEL[st] + ' · circa ' + MIN[st] + ' minuti') + '</small></span><span class="ar" aria-hidden="true">›</span></a>';
  });
  h += '</div><details class="card fold"><summary>Se ti avanza tempo: gli altri tipi</summary><div class="rich"><p>Completano i sette argomenti, ma non servono per arrivare a 16.</p></div><div class="list">'
    + t2.map(m => '<a class="blk" href="#m-' + m + '"><span class="ck">' + (flag(m) ? TICK : '') + '</span><span class="bt"><b>' + esc(MET[m].t) + '</b></span><span class="ar" aria-hidden="true">›</span></a>').join('') + '</div></details>'
    + '<p class="what">Capitoli 1, 4 e 6 non escono più nelle multiple degli ultimi fogli: li trovi nei Vero/Falso.</p>';
  return h;
}
function viewMet(id) {
  const m = MET[id];
  if (!m) return viewMultiple();
  const f = flag(id), st = mStatus(id), ord = orderCore(), i = ord.indexOf(id), nx = i >= 0 ? ord[i + 1] : null, s = m.st;
  let h = '<a class="back" href="#multiple">‹ Multiple</a><section class="hero"><p class="tier t' + m.tier + '">' + (m.tier === 1 ? 'Nucleo' : 'Se hai energia') + ' · ' + LABEL[st] + '</p><h1>' + esc(m.t) + '</h1>'
    + '<p class="what">' + (s.rec ? 'Uscito in ' + s.rec + ' degli ultimi ' + ST.streak + ' fogli · ' : 'Non uscito negli ultimi ' + ST.streak + ' fogli · ') + plural(s.mc, 'quesito reale', 'quesiti reali') + ' in ' + s.prove + ' prove su ' + ST.nd + '.</p>'
    + (st === 'ok' && m.tier === 1 ? '<p class="what">Qui ti andava bene: leggi come lo riconosci e la trappola, poi fai i due quesiti.</p>' : '') + '</section>';
  h += '<section class="card"><h2>Come lo riconosci</h2><div class="rich"><p>' + m.seg + '</p></div></section>';
  h += '<section class="card"><h2>I passi</h2><details class="think"><summary>Prima prova a dirli a voce, poi aprili</summary><ol class="steps">' + m.passi.map(p => '<li>' + p + '</li>').join('') + '</ol></details></section>';
  h += '<section class="card"><h2>La trappola</h2><div class="rich"><p>' + m.trap + '</p></div><h2>Se sei bloccato</h2><div class="rich"><p>' + m.sblocco + '</p></div></section>';
  const guide = stepperHTML(m.gd);
  h += st === 'ok' && m.tier === 1 ? '<details class="card fold"><summary>Un quesito vero, passo per passo</summary>' + guide + '</details>' : '<section class="card"><h2>Un quesito vero, passo per passo</h2>' + guide + '</section>';
  if (TRAIN[id]) h += '<section class="card"><h2>Ora tu: due quesiti veri</h2><p class="what">Prova da solo, poi scegli. Se sbagli, la soluzione si apre da sola.</p>' + TRAIN[id].map(q => mcHTML(q, { ctx: 't' })).join('') + '</section>';
  h += '<section class="card verdict"><h2>Com’è andata?</h2><div class="vbtns"><button class="btn' + (f === 1 ? ' on' : '') + '" type="button" data-act="flag" data-v="1" data-id="' + id + '">Mi viene</button>'
    + '<button class="btn alt' + (f === 2 ? ' on' : '') + '" type="button" data-act="flag" data-v="2" data-id="' + id + '">Mi blocco</button></div>'
    + '<p class="what">' + (f === 1 ? 'Segnata: mi viene.' : f === 2 ? 'Segnata: mi blocco. Dopo due tentativi si passa oltre: l’esame ha sette multiple e ne bastano cinque.' : 'Una risposta onesta basta: «Mi blocco» non è un fallimento.') + '</p>'
    + (nx ? '<a class="btn ghost" href="#m-' + nx + '">Prossima scheda: ' + esc(MET[nx].t) + '</a>' : '<a class="btn ghost" href="#giorno">Torna al piano</a>') + '</section>';
  return h;
}

/* ---------------------------------------------------------------- Vero/Falso */
function viewVF() {
  const r = roundsToday(), seen = VFIDS.filter(i => S.vq[i]).length, again = VFIDS.filter(i => S.vq[i] && S.vq[i].v === 2).length;
  return '<section class="hero"><h1>Vero/Falso</h1><p class="sub">Cinque giri da sei affermazioni vere degli appelli, ognuna di un concetto diverso. Rispondi, scopri perché, vai avanti. Le sbagliate tornano nei giri dopo.</p>'
    + (ROUND.ids.length && ROUND.i < ROUND.ids.length ? '<a class="btn big" href="#giro">Riprendi il giro (' + (ROUND.i + 1) + ' di ' + ROUND.ids.length + ')</a>' : '<a class="btn big" href="#giro" data-act="newround">' + (r ? 'Un altro giro' : 'Fai il primo giro') + '</a>')
    + '<div class="bar" aria-hidden="true"><i style="width:' + Math.min(100, Math.round(20 * r)) + '%"></i></div><p class="what">' + (r >= 5 ? 'Cinque giri fatti oggi: questa parte è chiusa.' : r + ' giri su 5 fatti oggi.') + (seen ? ' Hai visto ' + seen + ' affermazioni su ' + VFIDS.length + (again ? ', ' + again + ' da rivedere' : '') + '.' : '') + '</p></section>'
    + '<section class="card"><h2>Prima di cominciare</h2><a class="blk" href="#frecce"><span class="ck">' + (flag('fr') ? TICK : '') + '</span><span class="bt"><b>Le frecce</b><small>I controesempi che tornano e come leggere un’affermazione, 5 minuti</small></span><span class="ar" aria-hidden="true">›</span></a></section>'
    + '<section class="card"><h2>Come si guadagna qui</h2><div class="rich"><p>Non c’è un trucco: nei fogli veri il ' + ST.vf_true + '% dei Vero/Falso è vero, quindi «nel dubbio dì falso» non funziona. Si guadagna riconoscendo la stessa decina di errori.</p>'
    + '<p>Con la vecchia modalità rispondi sempre: anche a caso valgono in media mezzo punto ciascuno. Con la nuova, rispondi solo se propendi per una delle due.</p></div></section>';
}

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
    h += '<div class="fb ' + (ans.a === '' ? 'nd' : ok ? 'ok' : 'no') + '"><b>' + (ans.a === '' ? 'Ecco la risposta.' : ok ? 'Giusto.' : 'Non proprio.') + '</b> ' + v.r + '</div>'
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
    + '<p class="what">Oggi ne servono cinque, di seguito o a pezzi. Quando li hai fatti, questa parte è chiusa.</p></section>';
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


/* ---------------------------------------------------------------- la prova completa */
let SIM = null, SIMT = 0;
function pickW(pool, w) {
  const ws = pool.map(w), tot = ws.reduce((a, b) => a + b, 0);
  let r = Math.random() * tot, k = 0;
  while (k < pool.length - 1 && (r -= ws[k]) > 0) k++;
  return pool[k];
}
function buildSheet() {
  const taken = new Set([...Object.keys(GD), ...DIAG, ...Object.values(TRAIN).flat()]);
  const tws = new Set([...taken].map(i => MM[i] && MM[i].tw)), seenSim = new Set(S.sims.flatMap(x => x.ids));
  const mc = CHAPS.map(ch => {
    const all = MCIDS.filter(i => MM[i].ch === ch);
    let pool = all.filter(i => !taken.has(i) && !tws.has(MM[i].tw) && !seenSim.has(i));
    if (!pool.length) pool = all.filter(i => !taken.has(i) && !seenSim.has(i));
    if (!pool.length) pool = all.filter(i => !taken.has(i));
    return pickW(pool.length ? pool : all, i => (MM[i].rec ? 2.2 : 1) * (CORE.includes(MM[i].m) ? 1.4 : 1));
  });
  const vf = [], used = new Set();
  const dset = new Set(DIAGVF);
  while (vf.length < 6) {
    let pool = VFIDS.filter(i => !dset.has(i) && !vf.includes(i) && !used.has(VW[i].ch));
    if (!pool.length) pool = VFIDS.filter(i => !vf.includes(i));
    const i = pickW(pool, j => (S.vq[j] ? 0.5 : 2) * (VW[j].rec ? 1.4 : 1));
    vf.push(i); used.add(VW[i].ch);
  }
  return { ids: vf.concat(mc), ans: {}, t0: Date.now(), limit: 0, res: null };
}
const simStats = ids => {
  const r = { vf: [0, 0, 0], mc: [0, 0, 0] };
  ids.forEach(i => {
    const vf = !!VF[i], a = SIM.ans[i], right = vf ? VF[i].a : MCX[i].a, k = vf ? r.vf : r.mc;
    if (!a) k[2]++; else if (a === right) k[0]++; else k[1]++;
  });
  return r;
};
const scoreOf = (st, vfp) => st.vf[0] * vfp - st.vf[1] + st.mc[0] * 3 - st.mc[1];
function simSetupHTML() {
  const last = S.sims[S.sims.length - 1];
  return '<section class="hero"><h1>Prova completa</h1><p class="sub">Un foglio intero: sei Vero/Femo e sette multiple, una per capitolo, tutti quesiti reali che oggi non hai ancora visto. Senza aiuti, come all’esame.</p></section>'.replace('Vero/Femo', 'Vero/Falso')
    + '<section class="card"><h2>Come funziona</h2><ul class="lk"><li>Le multiple valgono +3 se giuste, −1 se sbagliate, 0 se lasci in bianco. I Vero/Falso valgono +2 / −1 nella vecchia modalità e +1 / −1 nella nuova: alla fine vedi il punteggio con tutte e due.</li>'
    + '<li>La soglia è 16. Quello che lasci in bianco vale 0: lascia in bianco solo se non puoi escludere nemmeno un’opzione.</li><li>Il cronometro è facoltativo: la durata dell’esame non è stampata sui fogli e i 45 minuti sono una mia stima.</li></ul>'
    + '<label class="chk"><input type="checkbox" id="simTimer" checked><span>Con il cronometro (45 minuti)</span></label><button class="btn big" type="button" data-act="simstart">Comincia la prova</button></section>'
    + (last ? '<section class="card"><h2>Ultima prova</h2><p>' + dateLong(new Date(last.t)) + ', ore ' + new Date(last.t).toTimeString().slice(0, 5) + ': <b>' + last.old + '</b> su 33 (vecchia), <b>' + last.nw + '</b> su 27 (nuova). Soglia 16.</p></section>' : '');
}
function simQ(id, i) {
  const vf = !!VF[id];
  return '<section class="card sq" id="sq-' + id + '"><p class="what" style="margin-top:0"><b>Domanda ' + (i + 1) + '</b> · ' + (vf ? 'Vero/Falso' : 'Multipla, capitolo ' + MM[id].ch) + '</p>' + (vf ? simVF(id) : mcHTML(id, { ctx: 's', sel: SIM.ans[id] })) + '</section>';
}
function simVF(id) {
  const v = VF[id], a = SIM.ans[id];
  return '<p class="qsrc">Vero o falso? · ' + esc(cap1(v.s || '')) + '</p><div class="qt">' + v.q + '</div><div class="tf"><button type="button" class="btn ghost' + (a === 'V' ? ' pick' : '') + '" data-act="sv" data-id="' + id + '" data-a="V" aria-pressed="' + (a === 'V') + '">Vero</button>'
    + '<button type="button" class="btn ghost' + (a === 'F' ? ' pick' : '') + '" data-act="sv" data-id="' + id + '" data-a="F" aria-pressed="' + (a === 'F') + '">Falso</button></div>';
}
function viewProvaRun() {
  if (!SIM || SIM.res) { location.hash = '#prova'; return ''; }
  const done = SIM.ids.filter(i => SIM.ans[i]).length;
  return '<div class="simbar"><span id="simcount">' + done + ' risposte su ' + SIM.ids.length + '</span>' + (SIM.limit ? '<span class="timer" id="timer">45:00</span>' : '') + '</div>'
    + '<p class="what">Tocca per scegliere, tocca di nuovo per togliere. Quello che lasci in bianco vale 0.</p>' + SIM.ids.map(simQ).join('')
    + '<button class="btn big" type="button" data-act="simfin">Consegna</button>';
}
function simTick() {
  const el = $('#timer');
  if (!el || !SIM || !SIM.limit || SIM.res) { clearInterval(SIMT); SIMT = 0; return; }
  const left = SIM.t0 + SIM.limit - Date.now(), s = Math.abs(Math.round(left / 1000));
  el.textContent = (left < 0 ? '−' : '') + String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0');
  el.classList.toggle('low', left < 5 * 60 * 1000);
}
function simFinish() {
  const st = simStats(SIM.ids), t = Date.now();
  SIM.ids.forEach(i => {
    const a = SIM.ans[i];
    if (VF[i]) recVF(i, a || '');
    else S.mq[i] = { ok: a === MCX[i].a ? 1 : 0, a: a || -1, t, w: 's' };
  });
  SIM.res = { st, old: scoreOf(st, 2), nw: scoreOf(st, 1), ms: t - SIM.t0 };
  S.sims.push({ t, ids: SIM.ids.slice(), vf: st.vf, mc: st.mc, old: SIM.res.old, nw: SIM.res.nw, ms: SIM.res.ms });
  S.sims = S.sims.slice(-20); save();
}
function simResultHTML() {
  const r = SIM.res, v = x => x >= 16 ? 'Sopra la soglia' : 'Ti ' + (16 - x === 1 ? 'manca 1 punto' : 'mancano ' + (16 - x) + ' punti');
  const mins = Math.max(1, Math.round(r.ms / 60000));
  let h = '<section class="hero"><h1>Prova consegnata</h1><p class="sub">Tempo: ' + plural(mins, 'minuto', 'minuti') + '. Multiple: ' + plural(r.st.mc[0], 'giusta', 'giuste') + ', ' + plural(r.st.mc[1], 'sbagliata', 'sbagliate') + ', ' + r.st.mc[2] + ' in bianco. Vero/Falso: ' + plural(r.st.vf[0], 'giusto', 'giusti') + ', ' + plural(r.st.vf[1], 'sbagliato', 'sbagliati') + ', ' + r.st.vf[2] + ' in bianco.</p>'
    + '<div class="res"><div><span>Vecchia modalità</span><b>' + r.old + '</b><small>su 33 · ' + v(r.old) + '</small></div><div><span>Nuova modalità</span><b>' + r.nw + '</b><small>su 27 · ' + v(r.nw) + '</small></div></div>'
    + '<p class="what">Una prova sola è un’indicazione, non una previsione: i quesiti sono reali ma il foglio è stato composto da me. Conta di più se resti sopra 16 in più prove.</p></section>';
  h += '<section class="card"><h2>Domanda per domanda</h2>' + SIM.ids.map((i, k) => {
    const vf = !!VF[i], a = SIM.ans[i], right = vf ? VF[i].a : MCX[i].a, ok = a === right, blank = !a;
    return '<details class="rq ' + (blank ? 'bl' : ok ? 'ok' : 'no') + '"' + (ok ? '' : ' open') + '><summary><span class="dot"></span><b>' + (k + 1) + '</b> ' + (vf ? 'Vero/Falso' : 'Multipla, capitolo ' + MM[i].ch) + ' · ' + (blank ? 'in bianco' : ok ? 'giusta' : 'sbagliata') + '</summary>'
      + (vf ? '<div class="qt">' + VF[i].q + '</div><div class="fb ' + (ok ? 'ok' : 'no') + '"><b>' + (ok ? 'Giusto.' : blank ? 'In bianco.' : 'Non proprio.') + '</b> ' + VF[i].r + '</div>' + (VF[i].i ? '<div class="rich"><p>' + VF[i].i + '</p></div>' : '')
        : '<div class="qt">' + MCX[i].q + '</div>' + '<ol class="qo">' + MCX[i].o.map((x, j) => '<li' + (j + 1 === right ? ' class="rok"' : '') + '><div>' + x + '</div></li>').join('') + '</ol><div class="fb ' + (ok ? 'ok' : 'no') + '"><b>' + (ok ? 'Giusta.' : blank ? 'In bianco.' : 'Non proprio.') + '</b> ' + (MCX[i].r || '') + '</div>' + solHTML(MCX[i], false))
      + '</details>';
  }).join('') + '</section>';
  return h + '<div class="vbtns"><a class="btn" href="#errori">Rivedi gli errori</a><button class="btn ghost" type="button" data-act="simagain">Un’altra prova</button></div>';
}
function viewProva() {
  if (SIM && SIM.res) return simResultHTML();
  return simSetupHTML();
}

/* ---------------------------------------------------------------- formulario */
function viewFormulario() {
  const d = on('ss', 'form');
  return '<a class="back" href="#giorno">‹ Giorno</a><section class="hero"><h1>Il formulario a mano</h1><p class="sub">Un foglio A4 fronte e retro, scritto da te. Qui sotto c’è il modello da ricopiare: fronte per le sette multiple, retro per i Vero/Falso e la strategia.</p></section>'
    + '<section class="card"><h2>Come ricopiarlo</h2><ol class="steps"><li>Un blocco alla volta, nell’ordine in cui li trovi. Prima copri il blocco e prova a scriverlo a memoria; poi guarda e correggi. Quello che non ti è uscito è esattamente quello che ti serve.</li>'
    + '<li>Se lo spazio finisce, salta le righe con il cerchietto grigio: sono le meno utili. I numeretti grigi non si ricopiano.</li>'
    + '<li>Scrivi i titoli in un altro colore, o sottolineali: durante l’esame trovi il blocco con un’occhiata.</li></ol></section>'
    + '<section class="card"><h2>Fronte · le sette multiple</h2><div class="shot"><img src="' + D.img[0] + '" alt="Fronte del formulario: capitoli 2, 3, 5, 7, 8, 9 e 10 con le formule e le procedure"></div><p class="what">Si ingrandisce con due dita. Se vuoi il PDF, te l’ho mandato in chat.</p></section>'
    + '<section class="card"><h2>Retro · Vero/Falso e strategia</h2><div class="shot"><img src="' + D.img[1] + '" alt="Retro del formulario: punteggio, regole dei Vero/Falso, controesempi e formule di contorno"></div></section>'
    + '<section class="card verdict"><button class="btn' + (d ? ' on' : '') + '" type="button" data-act="ss" data-id="form">' + (d ? 'Segnato come fatto' : 'Ho finito di ricopiarlo') + '</button><p class="what">Se non hai ancora tutto, segna comunque: dopo la prova puoi tornare.</p></section>';
}

/* ---------------------------------------------------------------- errori */
function viewErrori() {
  const list = errors(), d = on('ss', 'err'), shown = list.slice(0, 12);
  let h = '<a class="back" href="#giorno">‹ Giorno</a><section class="hero"><h1>' + (list.length ? 'Errori da rivedere: ' + list.length : 'Nessun errore da rivedere') + '</h1>'
    + '<p class="sub">' + (list.length ? 'Sono i quesiti che hai sbagliato o lasciato oggi. Leggi la soluzione, e quando hai capito il punto premi «Ho capito». Non serve rifarli.' : 'Hai chiuso tutto. Se non hai ancora fatto la diagnosi o la prova, torna qui dopo.') + '</p></section>';
  h += shown.map(x => {
    if (x.k === 'mc') {
      const e = MCX[x.id];
      return '<section class="card"><p class="qsrc">Multipla · ' + esc(cap1(e.s || '')) + '</p><div class="qt">' + e.q + '</div><ol class="qo">' + e.o.map((o, j) => '<li' + (j + 1 === e.a ? ' class="rok"' : '') + '><div>' + o + '</div></li>').join('') + '</ol>'
        + '<div class="fb no"><b>La risposta giusta.</b> ' + (e.r || '') + '</div>' + solHTML(e, true) + '<button class="btn" type="button" data-act="rv" data-id="' + x.id + '">Ho capito</button></section>';
    }
    const v = VF[x.id], w = VW[x.id];
    return '<section class="card"><p class="qsrc">Vero/Falso · ' + esc(cap1(v.s || '')) + '</p><div class="qt">' + v.q + '</div><div class="fb no"><b>La risposta.</b> ' + v.r + '</div>' + (v.i ? '<div class="rich"><p>' + v.i + '</p></div>' : '')
      + '<details class="think" open><summary>Perché, in generale · ' + CON[w.c].t + '</summary><div class="rich">' + w.w + '</div></details><button class="btn" type="button" data-act="rv" data-id="' + x.id + '">Ho capito</button></section>';
  }).join('');
  if (list.length > shown.length) h += '<p class="what">Altri ' + (list.length - shown.length) + ' dopo questi. Per oggi bastano i primi dodici.</p>';
  h += '<section class="card verdict"><button class="btn' + (d ? ' on' : '') + '" type="button" data-act="ss" data-id="err">' + (d ? 'Segnato come fatto' : 'Chiudi questa parte') + '</button></section>';
  return h;
}

/* ---------------------------------------------------------------- sei pronto? */
const CHECK = [
  ['c-superfici', 'Multiple', 'Superfici', 'Scrivo dσ per grafico, superficie radiale, sfera e cilindro senza guardare, e imposto l’integrale.'],
  ['c-potenze', 'Multiple', 'Serie di potenze', 'Trovo il raggio e studio gli estremi, anche con variabile composta.'],
  ['c-potenziale', 'Multiple', 'Campi', 'Decido se un campo è conservativo, calcolo il potenziale e il lavoro, e so quando il dominio conta.'],
  ['c-somiglianza', 'Multiple', 'Equazioni del 2° ordine', 'Scrivo la forma della soluzione particolare e riconosco la risonanza.'],
  ['c-tratti', 'Multiple', 'Funzione a tratti', 'Verifico continuità, parziali per definizione e differenziabilità nell’origine.'],
  ['c-normali', 'Multiple', 'Domini normali', 'Disegno il dominio, scrivo l’integrale doppio e cambio l’ordine se serve.'],
  ['c-polari', 'Multiple', 'Coordinate polari', 'Passo a polari per cerchi, settori ed ellissi e calcolo l’integrale.'],
  ['c-hessiana', 'Multiple', 'Punti critici', 'Trovo i punti critici e li classifico con l’Hessiana, anche con det H = 0.'],
  ['c-frecce', 'Vero/Falso', 'Le frecce', 'Davanti a un Vero/Falso cerco la freccia, l’ipotesi che manca e un controesempio.'],
  ['c-contro', 'Vero/Falso', 'I controesempi', 'Ricordo almeno otto controesempi della lista delle frecce.'],
  ['c-quando', 'Esame', 'Quando rispondere', 'So quando rispondere e quando lasciare in bianco, con le due modalità.'],
  ['c-passate', 'Esame', 'Le tre passate', 'Passo il foglio tre volte: prima i sicuri, poi i conti lunghi, infine le decisioni sui rimasti.'],
  ['c-scritto', 'Esame', 'Lo svolgimento scritto', 'So dire a voce lo schema di uno svolgimento: tipo di quesito, passaggi, risultato.'],
  ['c-form', 'Esame', 'Il formulario', 'È ricopiato e so dove trovare ogni blocco.']
];
function viewPronto() {
  const n = CHECK.filter(c => on('ck', c[0])).length, last = S.sims[S.sims.length - 1], er = errors().length, d = on('ss', 'pron');
  const okMc = DIAG.filter(i => S.dq[i] && S.dq[i].ok).length, okVf = DIAGVF.filter(i => S.dq[i] && S.dq[i].ok).length;
  let h = '<a class="back" href="#giorno">‹ Giorno</a><section class="hero"><h1>Sei pronto?</h1><p class="sub">Non c’è un voto. C’è una lista di cose che, se le sai fare, ti fanno passare l’esame quando succede quello che succede di solito. Spunta solo quelle che sai fare adesso, senza guardare.</p></section>';
  h += '<section class="card"><h2>Cosa dice la giornata</h2><ul class="lk"><li>Diagnosi: ' + (diagDone() ? okMc + ' multiple su ' + DIAG.length + ', ' + okVf + ' Vero/Falso su ' + DIAGVF.length : 'non ancora fatta') + '.</li>'
    + '<li>Schede segnate «Mi viene»: ' + CORE.filter(m => flag(m) === 1).length + ' su ' + CORE.length + '.</li>'
    + '<li>' + (last ? 'Ultima prova: ' + last.old + ' su 33 (vecchia), ' + last.nw + ' su 27 (nuova), soglia 16.' : 'Prova completa: non ancora fatta.') + '</li>'
    + '<li>Errori ancora da rivedere: ' + er + '.</li></ul></section>';
  ['Multiple', 'Vero/Falso', 'Esame'].forEach(g => {
    const items = CHECK.filter(c => c[1] === g);
    h += '<section class="card"><h2>' + g + '</h2>' + items.map(c => '<label class="chk"><input type="checkbox" data-act="ck" data-id="' + c[0] + '"' + (on('ck', c[0]) ? ' checked' : '') + '><span><b>' + esc(c[2]) + '</b> ' + esc(c[3]) + '</span></label>').join('') + '</section>';
  });
  h += '<section class="card"><h2>Come leggerla</h2><div class="rich"><p>Hai spuntato <b>' + n + ' su ' + CHECK.length + '</b>. ' + (n >= 11 ? 'Sei in una buona posizione: quello che manca si recupera con una scheda riletta, non con altre ore.' : n >= 7 ? 'Ci sei quasi. Scegli la cosa che manca di più e dedicale un solo blocco di 25 minuti, non di più.' : 'Restano parecchie cose. Scegli le due che valgono di più (superfici e serie di potenze) e lavora su quelle: con cinque multiple giuste si arriva a 15.') + '</p>'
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
