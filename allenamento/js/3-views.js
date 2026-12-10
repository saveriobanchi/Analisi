/* ---------------------------------------------------------------- Oggi */
function distSVG(R) {
  const W = 460, H = 112, bw = W / 34, top = 16, base = H - 22;
  const vals = []; for (let s = 0; s <= 33; s++) vals.push(Object.keys(R.dist).reduce((t, k) => t + ((+k <= 0 && s === 0) || +k === s ? R.dist[k] : 0), 0));
  const mx = Math.max(...vals, 0.001);
  let h = '<svg class="dist' + (R.enough ? '' : ' empty') + '" viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="' + (R.enough ? 'Distribuzione dei punteggi possibili: ' + pct(R.pass) + ' per cento di probabilità di arrivare a ' + THR + ' punti' : 'Stima non ancora disponibile') + '">';
  vals.forEach((v, s) => {
    const bh = Math.max(1.5, (base - top) * v / mx);
    h += '<rect class="bar' + (s >= THR ? ' pass' : '') + '" x="' + (s * bw + 1) + '" y="' + (base - bh) + '" width="' + (bw - 2) + '" height="' + bh + '" rx="2"/>';
  });
  h += '<line class="thr" x1="' + THR * bw + '" x2="' + THR * bw + '" y1="' + (top - 8) + '" y2="' + base + '"/>';
  h += '<text class="t" x="' + (THR * bw + 5) + '" y="' + (top - 2) + '">soglia ' + THR + '</text>';
  [0, 8, 16, 24, 33].forEach(s => { h += '<text x="' + (s * bw + bw / 2) + '" y="' + (H - 6) + '" text-anchor="middle">' + s + '</text>'; });
  return h + '</svg>';
}
function viewHome() {
  const R = readiness(S.pf.mode), due = dueIds(), cn = nextConcept(), cs = cst(cn), mn = nextMethod(), ms = mst(mn);
  const nAns = Object.keys(S.a).length;
  let h = '<section class="hero"><p class="crumb">Oggi</p>';
  if (R.enough) {
    h += '<h1 class="h1">Dove sei adesso</h1><div class="big"><b>' + pct(R.pass) + '%</b><span>probabilità di arrivare a ' + THR + ' su ' + R.max + '<br>punteggio atteso: ' + (Math.round(R.exp * 10) / 10).toString().replace('.', ',') + '</span></div>';
  } else {
    h += '<h1 class="h1">Cominciamo a misurarti</h1><div class="big"><b>—</b><span>stima non ancora possibile</span></div>';
    h += '<p class="need">Per stimare il punteggio servono almeno ' + R.needV + ' Vero/Falso e ' + R.needM + ' multiple diverse. Ne hai fatti <b>' + R.nv + '</b> e <b>' + R.nm + '</b>. Prima non mostro percentuali: sarebbero inventate.</p>';
  }
  h += distSVG(R) + '<p class="small" style="max-width:40rem">' + (R.enough
    ? 'È una stima fatta con le tue risposte, pesate come escono nei 33 fogli veri, e rispondendo solo dove conviene. Gli argomenti che non hai ancora provato li conto al 40%, quindi la stima cambia man mano che li provi. Le barre scure sono i punteggi che superano la soglia. Non è una garanzia: l’esame vero può essere diverso.'
    : 'Il grafico mostrerà i punteggi che puoi ottenere a un foglio e quanta parte supera la soglia di ' + THR + '.') + '</p></section>';

  h += '<h2 class="h2" style="margin-top:0">Cosa fare adesso</h2><div class="todo">';
  h += '<div class="act warn"><span class="k">RIPASSO</span><h3>' + (due.length ? plural(due.length, 'domanda da ripassare', 'domande da ripassare') : 'Nessun ripasso in scadenza') + '</h3><p>' + (due.length ? 'Sono quelle che il ripasso a intervalli ti chiede oggi: sbagliate di recente o giuste da qualche giorno.' : nAns ? 'Le domande già fatte tornano qui quando è il momento di rivederle.' : 'Le domande che farai torneranno qui al momento giusto.') + '</p>'
    + (due.length ? '<button type="button" class="btn" data-act="due">Ripassa ora</button>' : '<a class="btn sec" href="#/rev">Apri “Rivedi”</a>') + '</div>';
  h += '<div class="act vf"><span class="k">VERO/FALSO · CONCETTO CONSIGLIATO</span><h3>' + fx(cn.t) + '</h3><p>Esce in ' + pct(cn.wt) + '% dei Vero/Falso veri. ' + (cs.m ? 'Finora: ' + pct(cs.p) + '% su ' + plural(cs.m, 'quesito', 'quesiti') + '.' : 'Non l’hai ancora provato.') + '</p><a class="btn vf" href="#/vf/' + cn.id + '">Studia e allenati</a></div>';
  h += '<div class="act"><span class="k">MULTIPLE · METODO CONSIGLIATO</span><h3>' + fx(mn.t) + '</h3><p>Uscito in ' + mn.app + ' appelli su ' + D.days + '. ' + (ms.m ? 'Finora: ' + pct(ms.p) + '% su ' + plural(ms.m, 'quesito', 'quesiti') + '.' : mn.g.length ? 'Si parte da un esempio svolto per intero.' : 'Si impara dai quesiti veri.') + '</p><a class="btn" href="#/mc/' + mn.id + '">Apri il metodo</a></div>';
  h += '<div class="act"><span class="k">SIMULAZIONE</span><h3>Un foglio intero</h3><p>Sei Vero/Falso e sette multiple, con i punteggi veri e la soglia di ' + THR + '. È la prova più vicina all’esame.</p><a class="btn sec" href="#/sim">Prepara la simulazione</a></div></div>';

  const vfa = CON.reduce((t, c) => t + c.real.filter(i => S.a[i]).length, 0), vfok = CON.reduce((t, c) => t + c.real.filter(i => S.a[i] && S.a[i].l).length, 0);
  const mca = MET.reduce((t, m) => t + m.q.filter(i => S.a[i]).length, 0), mcok = MET.reduce((t, m) => t + m.q.filter(i => S.a[i] && S.a[i].l).length, 0);
  const gdone = Object.keys(GD).filter(g => S.g[g] === 'ok').length, gtot = Object.keys(GD).length;
  const cstarted = CON.filter(c => c.all.some(i => S.a[i])).length;
  h += '<h2 class="h2">Le due piste</h2><div class="two">'
    + '<div class="track"><h3>Vero/Falso <a class="small" href="#/vf">Apri →</a></h3><dl><dt>Concetti iniziati</dt><dd>' + cstarted + ' / ' + CON.length + '</dd><dt>Quesiti veri fatti</dt><dd>' + vfa + ' / ' + NREALVF + '</dd><dt>Giusti all’ultima volta</dt><dd>' + (vfa ? pct(vfok / vfa) + '%' : '—') + '</dd></dl><div class="meter vf"><i style="width:' + pct(vfa / NREALVF) + '%"></i></div></div>'
    + '<div class="track"><h3>Risposta multipla <a class="small" href="#/mc">Apri →</a></h3><dl><dt>Esempi svolti capiti</dt><dd>' + gdone + ' / ' + gtot + '</dd><dt>Quesiti veri fatti</dt><dd>' + mca + ' / ' + NREALMC + '</dd><dt>Giusti all’ultima volta</dt><dd>' + (mca ? pct(mcok / mca) + '%' : '—') + '</dd></dl><div class="meter"><i style="width:' + pct(mca / NREALMC) + '%"></i></div></div></div>';

  h += '<h2 class="h2">Ultimi 14 giorni</h2><div class="days" role="img" aria-label="Giorni di allenamento">';
  const t0 = new Date(); for (let k = 13; k >= 0; k--) { const d = new Date(t0.getFullYear(), t0.getMonth(), t0.getDate() - k), n = S.log[isoOf(d)] || 0; h += '<i class="' + (n >= 20 ? 'l3' : n >= 8 ? 'l2' : n ? 'l1' : '') + '" title="' + d.getDate() + '/' + (d.getMonth() + 1) + ': ' + plural(n, 'risposta', 'risposte') + '"></i>'; }
  h += '</div>';
  if (S.sim.length) {
    h += '<h2 class="h2">Le tue simulazioni</h2><ul class="hist">' + S.sim.slice(0, 5).map(s => '<li><b>' + s.pts + (s.max ? '/' + s.max : '') + '</b><span>' + esc(s.label) + (s.thr ? (s.pass ? ' · <span class="tag ok">sopra soglia</span>' : ' · <span class="tag bad">sotto soglia</span>') : '') + '</span></li>').join('') + '</ul>';
  }
  return '<div class="col">' + h + '</div>';
}

/* ---------------------------------------------------------------- Vero/Falso */
let VFSORT = 'prog';
function conceptRow(c) {
  const s = cst(c), a = c.all.filter(i => S.a[i]).length, okn = c.all.filter(i => S.a[i] && S.a[i].l).length;
  return '<li><a class="item" href="#/vf/' + c.id + '"><span class="nm"><small>' + c.sec + '</small>' + fx(c.t) + '</span><span class="sub"><span>' + plural(c.real.length, 'quesito vero', 'quesiti veri') + ' · ' + pct(c.wt) + '% dei V/F</span></span>'
    + '<span class="rt">' + (a ? okn + '/' + a + ' giuste' : 'da fare') + '<div class="meter vf"><i style="width:' + pct(a / c.all.length) + '%"></i></div></span></a></li>';
}
function viewVF() {
  let h = '<div class="col"><p class="crumb">Vero/Falso</p><h1 class="h1">I concetti dei Vero/Falso</h1>'
    + '<p class="lead">Un Vero/Falso è quasi sempre una regola vera con un dettaglio cambiato. Qui ogni concetto raccoglie le regole che i quesiti veri mettono alla prova, la trappola tipica e il perché. Poi rispondi a quesiti veri degli scritti.</p>'
    + '<div class="sorter" role="group" aria-label="Ordine">' + [['prog', 'Come nel corso'], ['freq', 'Più frequenti'], ['weak', 'Da lavorare']].map(([k, t]) => '<button type="button" class="chip" data-act="vfsort" data-v="' + k + '" aria-pressed="' + (VFSORT === k) + '">' + t + '</button>').join('') + '</div>';
  if (VFSORT === 'prog') {
    [...new Set(CON.map(c => c.ch))].forEach(ch => {
      h += '<p class="grp">Capitolo ' + ch + ' · ' + fx((D.chap.find(x => x.n === ch) || {}).t) + '</p><ul class="list">' + CON.filter(c => c.ch === ch).map(conceptRow).join('') + '</ul>';
    });
  } else {
    const l = CON.slice().sort(VFSORT === 'freq' ? (a, b) => b.wt - a.wt : (a, b) => b.wt * (0.85 - cst(b).p) - a.wt * (0.85 - cst(a).p));
    h += '<ul class="list">' + l.map(conceptRow).join('') + '</ul>';
  }
  return h + '</div>';
}
function viewConcept(id) {
  const c = CONBY[id]; if (!c) return viewVF();
  const i = CON.indexOf(c), pv = CON[i - 1], nx = CON[i + 1], s = cst(c);
  let h = '<div class="col"><p class="crumb"><a href="#/vf">Vero/Falso</a> · sezione ' + c.sec + ' ' + secT(c.sec) + '</p><h1 class="h1">' + fx(c.t) + '</h1>'
    + '<p class="small">Compare in ' + plural(c.real.length, 'quesito vero', 'quesiti veri') + ' su ' + NREALVF + ' (' + pct(c.wt) + '% dei Vero/Falso).</p>'
    + '<div class="key"><span class="lab">Cosa ti chiedono</span>' + fx(c.key) + '</div>'
    + '<div class="key"><span class="lab">Come si ragiona</span>' + fx(c.how) + '</div>';
  h += '<h2 class="h2">Le regole che ti chiedono</h2>';
  c.rules.forEach((r, ri) => {
    h += '<div class="rule"><div class="v"><span class="rl">È vero che</span>' + fx(r.v) + '</div>' + (r.f ? '<div class="f"><span class="rl">È falso quando</span>' + fx(r.f) + '</div>' : '')
      + '<div class="w"><span class="rl">Perché</span>' + fx(r.w) + '</div><div class="rq"><span>' + plural(r.q.length, 'quesito vero', 'quesiti veri') + ':</span><span class="sqs">' + r.q.map(sqHTML).join('') + '</span>'
      + '<button type="button" class="btn sm vf sec" data-act="playrule" data-c="' + c.id + '" data-r="' + ri + '">Provala</button></div></div>';
  });
  h += '<h2 class="h2">Mettiti alla prova</h2><p>Quesiti veri degli scritti su questo concetto. Dopo ogni risposta vedi la regola e lo svolgimento.</p>'
    + '<div class="row"><button type="button" class="btn vf" data-act="playc" data-c="' + c.id + '">Allenati: ' + plural(c.real.length, 'quesito vero', 'quesiti veri') + '</button>'
    + (c.extra.length ? '<button type="button" class="btn vf sec" data-act="playcx" data-c="' + c.id + '">Altri ' + c.extra.length + ' nuovi</button>' : '') + '</div>'
    + '<p class="small" style="margin-top:.8rem">' + (s.m ? 'Finora: ' + pct(s.p) + '% su ' + plural(s.m, 'quesito', 'quesiti') + '.' : 'Non hai ancora risposto a nessuno.') + ' ' + (c.extra.length ? 'I quesiti “nuovi” li ho scritti io nello stesso formato: servono per allenarti di più, non vengono dai fogli.' : '') + '</p>';
  h += '<div class="pn">' + (pv ? '<a href="#/vf/' + pv.id + '"><small>← Precedente</small>' + fx(pv.t) + '</a>' : '<span></span>') + (nx ? '<a href="#/vf/' + nx.id + '"><small>Successivo →</small>' + fx(nx.t) + '</a>' : '') + '</div></div>';
  return h;
}

/* ---------------------------------------------------------------- Multiple */
let MCSORT = 'freq';
function methodRow(m) {
  const s = mst(m), a = m.q.filter(i => S.a[i]).length, g = m.g.filter(x => S.g[x] === 'ok').length;
  return '<li><a class="item" href="#/mc/' + m.id + '"><span class="nm">' + fx(m.t) + '</span><span class="sub"><span>Uscito in ' + m.app + ' appelli su ' + D.days + '</span><span>' + plural(m.q.length, 'multipla vera', 'multiple vere') + '</span>'
    + (m.g.length ? '<span>' + g + '/' + m.g.length + ' ' + (m.g.length === 1 ? 'guida' : 'guide') + '</span>' : '') + '</span>'
    + '<span class="rt">' + (a ? pct(s.p) + '%' : 'da fare') + '<div class="meter"><i style="width:' + pct(a / m.q.length) + '%"></i></div></span></a></li>';
}
function viewMC() {
  const l = MET.slice().sort(MCSORT === 'freq' ? (a, b) => b.app - a.app || b.q.length - a.q.length : MCSORT === 'weak' ? (a, b) => b.wt * (0.85 - mst(b).p) - a.wt * (0.85 - mst(a).p) : (a, b) => a.secs[0].localeCompare(b.secs[0], 'en', { numeric: true }));
  return '<div class="col"><p class="crumb">Risposta multipla</p><h1 class="h1">I venti metodi delle multiple</h1>'
    + '<p class="lead">Nelle multiple non basta sapere la teoria: serve un metodo che porta al risultato. Per ognuno trovi quando si usa, perché funziona, i passi, le trappole e un esempio vero svolto fino in fondo, con l’origine di ogni passaggio. Poi fai tu le altre multiple vere.</p>'
    + '<div class="sorter" role="group" aria-label="Ordine">' + [['freq', 'Più frequenti'], ['prog', 'Come nel corso'], ['weak', 'Da lavorare']].map(([k, t]) => '<button type="button" class="chip" data-act="mcsort" data-v="' + k + '" aria-pressed="' + (MCSORT === k) + '">' + t + '</button>').join('') + '</div>'
    + '<ul class="list">' + l.map(methodRow).join('') + '</ul></div>';
}
function viewMethod(id) {
  const m = METBY[id]; if (!m) return viewMC();
  const i = MET.indexOf(m), s = mst(m);
  let h = '<div class="col"><p class="crumb"><a href="#/mc">Risposta multipla</a> · sezioni ' + m.secs.join(', ') + '</p><h1 class="h1">' + fx(m.t) + '</h1>'
    + '<p class="small">Uscito in ' + m.app + ' appelli su ' + D.days + ' · ' + plural(m.q.length, 'multipla vera', 'multiple vere') + ' nei 33 fogli.</p>'
    + '<div class="key mc"><span class="lab">Quando lo riconosci</span>' + fx(m.when) + '</div>'
    + '<div class="key mc"><span class="lab">L’idea</span>' + fx(m.idea) + '</div>'
    + '<h2 class="h2">I passi</h2>' + fx(m.steps)
    + '<div class="key mc" style="border-left-color:var(--bad)"><span class="lab" style="color:var(--bad)">Le trappole</span>' + fx(m.trap) + '</div>';
  if (m.g.length) {
    h += '<h2 class="h2">' + (m.g.length === 1 ? 'Un esempio svolto per intero' : 'Esempi svolti per intero') + '</h2><p>Un quesito vero, passo per passo: ogni passaggio dice che cosa si fa, perché e da dove viene la regola usata.</p>';
    m.g.forEach(g => { const st = S.g[g], gs = GD[g].s.length, k = S.gp[g] || 0; h += '<a class="gcard" href="#/g/' + g + '"><b>' + fx(GD[g].t) + '</b><span>' + (st === 'ok' ? '<span class="tag ok">Capita</span>' : st === 'rev' ? '<span class="tag warn">Da rivedere</span>' : k ? '<span class="tag">Iniziata: passo ' + Math.min(k, gs) + ' di ' + gs + '</span>' : '<span class="tag mc">Da leggere</span>') + '<span>' + gs + ' passi</span><span>' + esc(srcLabel(g)) + '</span></span></a>'; });
  }
  if (m.tocca.length) {
    h += '<h2 class="h2">Tocca a te</h2><p>Altre ' + plural(m.tocca.length, 'multipla vera', 'multiple vere') + ' dello stesso metodo. Rispondi, poi leggi la soluzione. ' + (s.m ? 'Finora: ' + pct(s.p) + '% su ' + plural(s.m, 'quesito', 'quesiti') + '.' : '') + '</p>'
      + '<div class="row"><button type="button" class="btn" data-act="playm" data-m="' + m.id + '">Allenati su queste ' + m.tocca.length + '</button></div><ul class="qlist">'
      + m.tocca.map(q => '<li><a href="#/q/' + q + '">' + sqHTML(q) + '<span>' + fx(EX[q].t) + '<small>' + esc(srcLabel(q)) + '</small></span></a></li>').join('') + '</ul>';
  }
  const pv = MET[i - 1], nx = MET[i + 1];
  h += '<div class="pn">' + (pv ? '<a href="#/mc/' + pv.id + '"><small>← Precedente</small>' + fx(pv.t) + '</a>' : '<span></span>') + (nx ? '<a href="#/mc/' + nx.id + '"><small>Successivo →</small>' + fx(nx.t) + '</a>' : '') + '</div></div>';
  return h;
}
function viewQ(id) {
  if (!EX[id] || EX[id].k !== 'mc') return viewMC();
  const m = METBY[MOF[id]], l = m.tocca, i = l.indexOf(id), nx = l[i + 1];
  return '<div class="col"><p class="crumb"><a href="#/mc">Risposta multipla</a> · <a href="#/mc/' + m.id + '">' + fx(m.t) + '</a></p>' + qcard(id, ANS[id])
    + '<div class="row"><button type="button" class="btn sec" data-act="reset1" data-id="' + id + '"' + (ANS[id] ? '' : ' hidden') + '>Riprova</button>' + (nx ? '<a class="btn" href="#/q/' + nx + '">Prossima del metodo</a>' : '<a class="btn" href="#/mc/' + m.id + '">Torna al metodo</a>') + '</div></div>';
}

/* ---------------------------------------------------------------- guida passo per passo */
let GPICK = {};
function stepHTML(g, i, isNew) {
  const s = g.s[i];
  return '<section class="gstep' + (isNew ? ' new' : '') + '" id="gs-' + i + '"><span class="no">' + (i + 1) + '</span><h3>' + fx(s.t) + '</h3>'
    + '<span class="lb">Che cosa facciamo</span>' + fx(s.fa) + '<span class="lb">Il conto</span><div class="conto">' + fx(s.conto) + '</div>'
    + '<span class="lb w">Perché</span>' + fx(s.w)
    + (s.o ? '<details class="origin"><summary>' + (/^Da dove/i.test(plain(DER[s.o].t)) ? '' : 'Da dove viene: ') + fx(DER[s.o].t) + '</summary><div class="ob">' + fx(DER[s.o].h) + '</div></details>' : '') + '</section>';
}
function viewGuide(id, fresh) {
  const g = GD[id]; if (!g) return viewMC();
  const e = EX[id], m = METBY[g.m], n = g.s.length, k = Math.min(S.gp[id] || 0, n), pick = GPICK[id];
  let h = '<div class="col"><p class="crumb"><a href="#/mc">Risposta multipla</a> · <a href="#/mc/' + m.id + '">' + fx(m.t) + '</a></p><h1 class="h1">' + fx(g.t) + '</h1>'
    + '<p class="small"><span class="tag real">Quesito reale</span> ' + esc(srcLabel(id)) + '</p>'
    + '<div class="key mc"><span class="lab">Come lo riconosci</span>' + fx(g.r) + '</div>'
    + '<article class="qc" id="qc-' + id + '"><div class="qt">' + fx(e.q) + '</div><div class="opts">' + e.o.map((x, i) => {
      const v = String(i + 1); let c = 'opt';
      if (pick && k >= n) { if (v === rightOf(id)) c += ' right'; else if (pick === v) c += ' wrong'; } else if (pick === v) c += ' sel';
      return '<button type="button" class="' + c + '" data-act="gpick" data-id="' + id + '" data-v="' + v + '"><span class="n">' + v + '</span><span class="c">' + fx(x) + '</span></button>';
    }).join('') + '</div><p class="small" style="margin:0">' + (k >= n ? '' : 'Se vuoi, prova prima da solo: tocca un’opzione. Poi leggi il ragionamento.') + '</p></article>';
  if (k > 0) h += '<div class="gtop"><div class="pbar" style="margin:0"><span>Passo ' + Math.min(k, n) + ' di ' + n + '</span><div class="meter"><i style="width:' + pct(k / n) + '%"></i></div></div></div>';
  for (let i = 0; i < k; i++) h += stepHTML(g, i, fresh === i);
  if (k < n) {
    h += '<div class="nextbar"><button type="button" class="btn" data-act="gnext" data-id="' + id + '">' + (k ? 'Mostra il passo ' + (k + 1) + ' di ' + n : 'Comincia: mostra il primo passo') + '</button>'
      + '<button type="button" class="btn ghost sm" data-act="gall" data-id="' + id + '">Mostra tutto</button></div>';
  } else {
    h += '<h2 class="h2">Le opzioni, una per una</h2><p>Perché una è giusta e le altre no.</p><ul class="oa">' + g.o.map((x, i) => {
      const v = String(i + 1), right = v === rightOf(id);
      return '<li class="' + (right ? 'right' : '') + '"><b>' + v + '</b><div><span class="qo">' + fx(e.o[i]) + (right ? ' <span class="tag ok">giusta</span>' : '') + (pick === v ? ' <span class="tag ' + (right ? 'ok' : 'bad') + ' your">la tua scelta</span>' : '') + '</span>' + fx(x) + '</div></li>';
    }).join('') + '</ul>'
      + '<div class="key mc"><span class="lab">Da ricordare</span>' + fx(g.k) + '</div>'
      + '<div class="row" style="margin:1rem 0"><button type="button" class="btn' + (S.g[id] === 'ok' ? '' : ' sec') + '" data-act="gst" data-id="' + id + '" data-v="ok">' + (S.g[id] === 'ok' ? '✓ Capita' : 'L’ho capita') + '</button>'
      + '<button type="button" class="btn sec" style="' + (S.g[id] === 'rev' ? 'background:var(--warnbg);border-color:var(--warn);color:var(--warn)' : '') + '" data-act="gst" data-id="' + id + '" data-v="rev">' + (S.g[id] === 'rev' ? '✓ Da rivedere' : 'Da rivedere') + '</button></div>'
      + '<p>Ora prova da solo: <a href="#/mc/' + m.id + '">le altre multiple di questo metodo</a>' + (m.tocca.length ? '' : '') + '.</p>';
  }
  const gl = Object.keys(GD), gi = gl.indexOf(id), same = m.g, si = same.indexOf(id);
  const nxt = same[si + 1] || (gl[gi + 1] && gl[gi + 1] !== id ? gl[gi + 1] : null), prv = same[si - 1];
  h += '<div class="pn">' + (prv ? '<a href="#/g/' + prv + '"><small>← Guida precedente</small>' + fx(GD[prv].t) + '</a>' : '<span></span>') + (nxt ? '<a href="#/g/' + nxt + '"><small>Guida successiva →</small>' + fx(GD[nxt].t) + '</a>' : '') + '</div></div>';
  return h;
}

/* ---------------------------------------------------------------- Rivedi */
function viewRev() {
  const due = dueIds(), wr = wrongIds(), grev = Object.keys(GD).filter(g => S.g[g] === 'rev');
  let h = '<div class="col"><p class="crumb">Rivedi</p><h1 class="h1">Ripasso e errori</h1>'
    + '<p class="lead">Una domanda giusta torna dopo 1, 3, 7, 14, 30 giorni; una sbagliata torna il giorno dopo e riparte da capo. Così ripassi quello che stai per dimenticare.</p>'
    + '<h2 class="h2">Da ripassare oggi</h2>' + (due.length ? '<p>' + plural(due.length, 'domanda', 'domande') + ' in scadenza.</p><div class="row"><button class="btn" data-act="due">Ripassa ora</button></div>' : '<p>Niente in scadenza. Torna domani, o allenati su un concetto nuovo.</p>');
  h += '<h2 class="h2">Sbagliate all’ultima volta</h2>';
  if (!wr.length) h += '<p>Nessuna. Quando sbagli una domanda la trovi qui, finché non la rifai giusta.</p>';
  else {
    h += '<div class="row"><button class="btn" data-act="wrong">Rifai le ' + wr.length + ' sbagliate</button></div><ul class="qlist">' + wr.slice(0, 40).map(q => {
      const vf = EX[q].k === 'vf', link = vf ? '#/vf/' + CID[q][0] : '#/q/' + q;
      return '<li><a href="' + link + '">' + sqHTML(q) + '<span>' + fx(EX[q].t) + '<small>' + (vf ? 'Vero/Falso · ' + plain(CONBY[CID[q][0]].t) : 'Multipla · ' + plain(METBY[MOF[q]].t)) + (isReal(q) ? '' : ' · nuovo') + '</small></span></a></li>';
    }).join('') + '</ul>' + (wr.length > 40 ? '<p class="small">Mostrate le 40 più recenti.</p>' : '');
    const byC = {}; wr.forEach(q => { const k = EX[q].k === 'vf' ? 'vf/' + CID[q][0] : 'mc/' + MOF[q]; byC[k] = (byC[k] || 0) + 1; });
    const top = Object.keys(byC).sort((a, b) => byC[b] - byC[a]).slice(0, 5);
    h += '<h2 class="h2">Dove sbagli di più</h2><ul class="qlist">' + top.map(k => { const vf = k.startsWith('vf/'), id = k.slice(3); return '<li><a href="#/' + k + '"><span class="tag ' + (vf ? 'vf' : 'mc') + '">' + (vf ? 'V/F' : 'Multipla') + '</span><span>' + fx(vf ? CONBY[id].t : METBY[id].t) + '<small>' + plural(byC[k], 'sbagliata', 'sbagliate') + '</small></span></a></li>'; }).join('') + '</ul>';
  }
  if (grev.length) h += '<h2 class="h2">Guide da rivedere</h2>' + grev.map(g => '<a class="gcard" href="#/g/' + g + '"><b>' + fx(GD[g].t) + '</b><span><span class="tag warn">Da rivedere</span></span></a>').join('');
  return h + '</div>';
}

/* ---------------------------------------------------------------- Come funziona */
function viewInfo() {
  return '<div class="col info"><p class="crumb">Come funziona</p><h1 class="h1">Come usare l’allenamento</h1>'
    + '<p class="lead">Lo scritto ha due tipi di domanda e si superano in due modi diversi. Per questo qui ci sono due piste.</p>'
    + '<h2 class="h2">Vero/Falso: capire la regola</h2><ul><li>Ogni concetto è una parte del programma su cui escono Vero/Falso veri. Ne trovi 36, e coprono tutti i 186 Vero/Falso dei 33 fogli.</li><li>Ogni regola dice quando la frase è vera, come la cambiano per renderla falsa e perché. Dopo averla letta rispondi ai quesiti veri.</li><li>Un Vero/Falso sbagliato costa punti: se non hai idea, “Non lo so” è meglio di tirare a caso.</li></ul>'
    + '<h2 class="h2">Multiple: imparare il metodo</h2><ul><li>Venti metodi, uno per ogni tipo di quesito. Ogni metodo ha un esempio vero svolto con ogni passo spiegato: che cosa si fa, perché, e da dove viene la regola usata (tocca “Da dove viene”).</li><li>Nell’esempio svolto trovi anche l’analisi di tutte le opzioni: perché quella giusta lo è e come nasce ogni errore tipico.</li><li>Poi fai tu le altre multiple vere dello stesso metodo, con la soluzione dopo ogni risposta.</li></ul>'
    + '<h2 class="h2">Ripasso e simulazione</h2><ul><li>Ogni risposta entra nel ripasso a intervalli: tornano le domande che stai per dimenticare.</li><li>La simulazione usa i punteggi veri dei fogli e la soglia di ' + THR + ', e puoi rifare i 33 fogli reali.</li></ul>'
    + '<h2 class="h2">Il punteggio stimato</h2><p>È un modello, non una previsione certa. Prende le tue risposte per ogni concetto e metodo, le pesa per quanto spesso quell’argomento esce nei 33 fogli e calcola la probabilità di arrivare a ' + THR + '. Compare solo dopo almeno 8 Vero/Falso e 6 multiple diverse, perché prima sarebbe inventato. Le risposte nuove contano più delle vecchie quando le rifai.</p>'
    + '<h2 class="h2">Cosa so e cosa no</h2><ul><li>I quesiti “reali” sono trascritti dai fogli dei compiti. Le soluzioni, le regole e le spiegazioni le ho scritte io: confrontale con quelle del docente.</li><li>I quesiti “nuovi” li ho scritti io nello stesso formato. Sono segnati come tali.</li><li>Dai fogli non risulta la durata della prova, se si può usare la calcolatrice o se c’è un orale: non lo invento.</li></ul>'
    + '<h2 class="h2">I tuoi dati</h2><p>I progressi si salvano in questo browser e, se sei collegato, nel tuo account: restano quando richiudi e riapri, anche da un altro dispositivo. Non li condivido con nessuno.</p>'
    + '<div class="row"><button type="button" class="btn danger" data-act="reset">Azzera tutti i progressi</button></div></div>';
}
