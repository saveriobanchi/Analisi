'use strict';
/* Le schermate. Ogni funzione restituisce HTML con i segnaposto delle formule; show() li espande. */
const para = h => /^\s*<(p|ul|ol|div|table)/.test(h) ? h : '<p>' + h + '</p>';
const plural = (n, one, many) => n + ' ' + (n === 1 ? one : many);
const qBox = e => '<div class="qbox"><p class="qsrc">Quesito reale · ' + esc(cap1(e.s || '')) + '</p><div class="qt">' + e.q + '</div>'
  + (e.o ? '<ol class="qo">' + e.o.map(x => '<li><div>' + x + '</div></li>').join('') + '</ol>' : '') + '</div>';
const derHTML = k => '<details class="der"><summary>Da dove viene: ' + DER[k].t + '</summary><div>' + DER[k].h + '</div></details>';
const stepHTML = s => '<li><h4>' + s.t + '</h4><div class="fa">' + s.fa + '</div><div class="cv">' + s.conto + '</div>'
  + '<div class="why"><span class="lab">Perché</span>' + s.w + '</div>' + (s.o ? derHTML(s.o) : '') + '</li>';
const dateLong = d => cap1(d.toLocaleDateString('it-IT', { weekday: 'long', day: 'numeric', month: 'long' }));
const TICK = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4.5 10.5l3.6 3.6L15.5 6"/></svg>';

/* ---------------------------------------------------------------- Oggi */
function blockCard(b, done) {
  const m1 = firstTodo(b);
  const href = b.ms.length ? '#m-' + m1 : '#frecce';
  const sub = b.ms.length ? (b.ms.length > 1 ? 'Due schede, ognuna con un quesito vero svolto, circa 35 minuti' : 'Una scheda e un quesito vero svolto, circa 25 minuti') : 'Dodici controesempi e quattro domande da farsi, circa 10 minuti';
  return '<a class="blk' + (done ? ' done' : '') + '" href="' + href + '"><span class="ck">' + (done ? TICK : '') + '</span><span class="bt"><b>' + esc(b.t) + '</b><small>' + (done ? 'Fatto oggi' : esc(sub)) + '</small></span>'
    + (b.tier === 2 ? '<em class="tag">se hai energia</em>' : '') + '<span class="ar" aria-hidden="true">›</span></a>';
}
function viewOggi() {
  const dl = daysLeft(), light = lightToday(), cap = light ? 1 : 2;
  const done = BLOCKS.filter(doneToday), todo = BLOCKS.filter(b => !blockDone(b));
  const left = Math.max(0, cap - done.length), next = todo.slice(0, left);
  const rounds = roundsToday(), stuck = Object.keys(MET).filter(m => flag(m) === 2);
  let h = '<section class="hero"><p class="when">' + esc(dateLong(new Date())) + '</p>';
  let body = '', head = '';
  const inProg = ROUND.ids.length && ROUND.i < ROUND.ids.length;
  const roundCard = '<a class="blk' + (rounds ? ' done' : '') + '" href="#giro"' + (inProg ? '' : ' data-act="newround"') + '><span class="ck">' + (rounds ? TICK : '') + '</span><span class="bt"><b>Un giro di Vero/Falso</b><small>'
    + (rounds ? 'Fatto oggi' : 'Sei affermazioni vere degli appelli, circa 5 minuti') + '</small></span><span class="ar" aria-hidden="true">›</span></a>';
  if (dl === 0) {
    head = 'Oggi è il giorno.';
    body = '<p class="sub">Non c’è altro da studiare. Leggi «La mattina» e «Se ti blocchi» nella pagina Esame, poi vai. Hai già fatto il lavoro.</p><a class="btn" href="#esame">Apri la pagina Esame</a>';
  } else if (dl === 1) {
    head = 'Domani c’è lo scritto.';
    body = '<p class="sub">Oggi si fa poco e niente di nuovo. Quello che sai si fissa dormendo.</p><div class="list">' + roundCard
      + (stuck.length ? '<p class="what">Rivedi al massimo due schede segnate «Mi blocco»:</p><ul class="lk">' + stuck.slice(0, 2).map(m => '<li><a href="#m-' + m + '">' + esc(MET[m].t) + '</a></li>').join('') + '</ul>' : '')
      + '<a class="blk" href="#esame"><span class="ck"></span><span class="bt"><b>Leggi «La sera prima»</b><small>Due minuti, nella pagina Esame</small></span><span class="ar" aria-hidden="true">›</span></a></div><p class="sub">Poi basta.</p>';
  } else if (dl !== null && dl < 0) {
    head = 'Lo scritto è passato.';
    body = '<p class="sub">Spero sia andato bene. Se devi ripeterlo, cambia la data qui sotto e riparti da dove eri.</p>';
  } else {
    if (!next.length && done.length >= cap && rounds) { head = 'Per oggi basta.'; body = '<p class="sub">Quello che hai ripassato oggi si fissa dormendo. Non aggiungere altro.</p>'; }
    else if (!todo.length) { head = 'Hai fatto tutti i blocchi.'; body = '<p class="sub">Da qui in poi basta un giro di Vero/Falso al giorno e rivedere le schede segnate «Mi blocco».</p>'; }
    else {
      const parts = [];
      if (left) parts.push(left === 2 ? 'due blocchi' : 'un blocco');
      if (!rounds) parts.push('un giro di Vero/Falso');
      head = 'Oggi: ' + parts.join(' e ') + '.';
      body = '<p class="sub">' + (light ? 'Giornata leggera: va bene così.' : left === 2 ? 'Con una pausa vera tra uno e l’altro.' : 'Quasi fatto.') + '</p>';
    }
    body += '<div class="list">' + done.map(b => blockCard(b, true)).join('') + next.map(b => blockCard(b, false)).join('') + roundCard + '</div>';
    if (dl !== null && dl >= 2) {
      const coreLeft = BLOCKS.filter(b => b.tier === 1 && !blockDone(b)).length, capac = (dl - 1) * 2;
      body += '<p class="plan">' + (coreLeft === 0 ? 'Hai fatto tutto il nucleo.' : coreLeft <= capac ? 'Restano ' + plural(coreLeft, 'blocco', 'blocchi') + ' del nucleo e ' + plural(dl - 1, 'giorno', 'giorni') + ' di studio: ci stai, a due blocchi al giorno.'
        : 'Restano ' + plural(coreLeft, 'blocco', 'blocchi') + ' del nucleo e ' + plural(dl - 1, 'giorno', 'giorni') + ' di studio: non ci stanno tutti. Vai in ordine; se alla fine ne restano, leggi solo la scheda, senza l’esempio.') + '</p>';
    }
    body += '<button class="link" type="button" data-act="light">' + (light ? 'Torna a due blocchi' : 'Oggi è una giornata storta: solo un blocco') + '</button>';
  }
  h += '<h1>' + esc(head) + '</h1>' + body + '</section>';
  h += '<section class="card"><label class="dt" for="examDate">Data dello scritto</label><div class="dtr"><input type="date" id="examDate" value="' + esc(S.exam) + '">'
    + '<span class="dl">' + (dl === null ? 'Impostala e il piano si adatta' : dl > 1 ? 'Mancano ' + plural(dl, 'giorno', 'giorni') : dl === 1 ? 'È domani' : dl === 0 ? 'È oggi' : 'È passata') + '</span></div></section>';
  if (stuck.length && dl !== 1) h += '<section class="card"><h2>Da rivedere</h2><p class="what">Le schede segnate «Mi blocco». Riguardale quando hai un momento, una alla volta.</p><ul class="lk">'
    + stuck.map(m => '<li><a href="#m-' + m + '">' + esc(MET[m].t) + '</a></li>').join('') + '</ul></section>';
  h += '<details class="card fold"><summary>Il quadro: perché solo queste cose</summary><div class="rich">'
    + '<p>Lo scritto sono sei Vero/Falso e sette multiple. Negli ultimi ' + ST.streak + ' fogli consecutivi le sette multiple sono uscite sempre dagli stessi sette argomenti (capitoli 2, 3, 5, 7, 8, 9 e 10), una per argomento.</p>'
    + '<p>In ogni argomento domina un tipo di quesito. Gli ' + ST.core + ' tipi del nucleo coprono in media <b>' + String(ST.core_avg).replace('.', ',') + ' multiple su 7</b> in quegli ultimi fogli e il ' + ST.core_all + '% delle ' + ST.nmc + ' multiple reali. Con cinque multiple giuste sei a 15 punti.</p>'
    + '<p>I Vero/Falso sono piatti: i 14 concetti più frequenti, su ' + ST.ncon + ', coprono solo il ' + ST.cov14 + '% dei ' + ST.nvf + ' quesiti reali, e il ' + ST.vf_true + '% è vero, quindi non c’è scorciatoia. Per questo il portale non ti fa studiare le regole una per una, ma ti dà un giro piccolo ogni giorno.</p>'
    + '<p class="fine">È un modello costruito sui fogli passati: vale finché i fogli seguono lo stesso schema. Le soluzioni sono scritte da me e non dal docente.</p></div></details>';
  h += '<details class="card fold"><summary>Come lavoriamo</summary><div class="rich">' + D.metodo + '</div></details>';
  h += '<p class="foot" id="sync" role="status">' + esc(syncText) + '</p>';
  return h;
}

/* ---------------------------------------------------------------- Multiple */
function chip(m) {
  const t = MET[m], f = flag(m);
  return '<a class="chip t' + t.tier + ' s' + f + '" href="#m-' + m + '"><i></i>' + esc(t.t) + (t.tier === 2 ? '<small>se hai energia</small>' : '') + '</a>';
}
function viewMultiple() {
  const n = sureCount();
  let h = '<section class="hero"><h1>Le multiple</h1><p class="sub">Sette multiple a foglio, una per argomento. Cinque giuste valgono 15 punti: il sedicesimo lo portano i Vero/Falso.</p>'
    + '<div class="meter"><b>' + n + ' su ' + NEED_SLOT + '</b><span>argomenti sicuri</span><span class="dots" aria-hidden="true">' + SLOTS.map((s, i) => '<i' + (slotSure(s) ? ' class="on"' : '') + '></i>').join('') + '</span></div>'
    + '<p class="what">Un argomento è «sicuro» quando segni «Mi viene» su tutte le sue schede del nucleo. Sono in ordine di convenienza: meno tipi da imparare e più presenti negli ultimi fogli.</p></section><ol class="slots">';
  SLOTS.forEach(s => {
    h += '<li class="slot' + (slotSure(s) ? ' sure' : '') + '"><h2>' + esc(s.t) + '<small>capitolo ' + s.ch + '</small></h2>'
      + '<p class="sl">Nel tipo del nucleo in ' + s.rec + ' degli ultimi ' + ST.streak + ' fogli</p><div class="chips">' + s.ms.map(chip).join('') + '</div></li>';
  });
  h += '</ol><p class="what">I tipi «se hai energia» completano i sette argomenti: servono per arrivare a sette su sette, ma non per arrivare a 16. Capitoli 1, 4 e 6 non escono più nelle multiple degli ultimi fogli: li trovi solo nei Vero/Falso.</p>';
  return h;
}

/* ---------------------------------------------------------------- scheda di un tipo */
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
function viewMet(id) {
  const m = MET[id];
  if (!m) return viewMultiple();
  const nx = nextOf(id), b = BLOCKS.find(x => x.ms.includes(id)), f = flag(id);
  const st = m.st;
  let h = '<a class="back" href="#multiple">‹ Multiple</a><section class="hero"><p class="tier t' + m.tier + '">' + (m.tier === 1 ? 'Nucleo' : 'Se hai energia') + '</p><h1>' + esc(m.t) + '</h1>'
    + '<p class="what">' + (st.rec ? 'Uscito in ' + st.rec + ' degli ultimi ' + ST.streak + ' fogli · ' : 'Non uscito negli ultimi ' + ST.streak + ' fogli · ') + plural(st.mc, 'quesito reale', 'quesiti reali') + ' in ' + st.prove + ' prove su ' + ST.nd + '.</p></section>';
  h += '<section class="card"><h2>Come lo riconosci</h2><div class="rich"><p>' + m.seg + '</p></div></section>';
  h += '<section class="card"><h2>I passi</h2><details class="think"><summary>Prima prova a dirli a voce, poi aprili</summary><ol class="steps">' + m.passi.map(p => '<li>' + p + '</li>').join('') + '</ol></details></section>';
  h += '<section class="card"><h2>La trappola</h2><div class="rich"><p>' + m.trap + '</p></div><h2>Se sei bloccato</h2><div class="rich"><p>' + m.sblocco + '</p></div></section>';
  h += '<section class="card"><h2>Un quesito vero, passo per passo</h2>' + stepperHTML(m.gd) + '</section>';
  h += '<section class="card verdict"><h2>Com’è andata?</h2><div class="vbtns"><button class="btn' + (f === 1 ? ' on' : '') + '" type="button" data-act="flag" data-v="1" data-id="' + id + '">Mi viene</button>'
    + '<button class="btn alt' + (f === 2 ? ' on' : '') + '" type="button" data-act="flag" data-v="2" data-id="' + id + '">Mi blocco</button></div>'
    + '<p class="what">' + (f === 1 ? 'Segnata: mi viene.' : f === 2 ? 'Segnata: mi blocco. La trovi in «Da rivedere».' : 'Basta una risposta onesta: «Mi blocco» non è un fallimento.') + '</p>'
    + (nx ? '<a class="btn ghost" href="#m-' + nx + '">Prossima scheda: ' + esc(MET[nx].t) + '</a>' : '') + '</section>';
  return h;
}

/* ---------------------------------------------------------------- Vero/Falso */
function viewVF() {
  const seen = VFIDS.filter(i => S.vq[i]).length, again = VFIDS.filter(i => S.vq[i] && S.vq[i].v === 2).length;
  return '<section class="hero"><h1>Vero/Falso</h1><p class="sub">Sei affermazioni reali per giro, ognuna di un concetto diverso. Rispondi, scopri perché, vai avanti. Le sbagliate tornano nei giri dopo.</p>'
    + (ROUND.ids.length && ROUND.i < ROUND.ids.length ? '<a class="btn big" href="#giro">Riprendi il giro (' + (ROUND.i + 1) + ' di ' + ROUND.ids.length + ')</a>' : '<a class="btn big" href="#giro" data-act="newround">Fai un giro</a>') + '<p class="what">' + (seen ? 'Hai visto ' + seen + ' affermazioni su ' + VFIDS.length + (again ? ' · ' + again + ' da rivedere' : '') + '.' : 'Non hai ancora fatto nessun giro.') + '</p></section>'
    + '<section class="card"><h2>Prima di rispondere</h2><a class="blk" href="#frecce"><span class="ck">' + (flag('fr') ? TICK : '') + '</span><span class="bt"><b>Le frecce</b><small>I controesempi che tornano e come leggere un’affermazione</small></span><span class="ar" aria-hidden="true">›</span></a></section>'
    + '<section class="card"><h2>Come si guadagna qui</h2><div class="rich"><p>Non c’è un trucco: nei fogli veri il ' + ST.vf_true + '% dei Vero/Falso è vero, quindi «nel dubbio dì falso» non funziona. Si guadagna riconoscendo la stessa decina di errori, e un giro al giorno basta.</p>'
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
  return '<section class="hero"><h1>Giro finito</h1><p class="sub">' + ok + ' giuste' + (ko ? ', ' + ko + ' sbagliate' : '') + (blank ? ', ' + blank + ' lasciate' : '') + '. Le sbagliate e le lasciate tornano nei prossimi giri.</p>'
    + '<div class="vbtns"><a class="btn" href="#giro" data-act="newround">Un altro giro</a><a class="btn ghost" href="#oggi">Basta per ora</a></div>'
    + '<p class="what">Un giro al giorno basta. Se oggi ne hai fatto uno e ti senti a posto, puoi fermarti qui.</p></section>';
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
