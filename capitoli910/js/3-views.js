/* ---------------------------------------------------------------- componenti comuni */
const REV = {};            // enunciati e tracce aperti in questa visita
const KCS = {};            // punti spuntati nelle domande aperte (solo in questa visita)
const SHORT = { t: 'Teoria', e: 'Enunciati', v: 'V/F', m: 'Multiple', a: 'Aperta' };
const ccls = s => 'ch' + s.ch;
const fq = s => s.st.app ? 'Esce in <b>' + s.st.app + ' prove su ' + D.days + '</b> · ' + s.st.vf + ' Vero/Falso e ' + s.st.mc + ' multiple veri' : 'Nei fogli veri non è mai uscita da sola: serve come strumento';
const pills = s => '<div class="pills">' + STAGES.map(([g]) => {
  const p = stageProg(s, g);
  return '<span class="pill ' + (p.state === 'done' ? 'done' : p.state === 'part' ? 'part' : p.state === 'none' ? 'none' : '') + '"><i></i>' + SHORT[g] + '</span>';
}).join('') + '</div>';
const meter = (f, cls) => '<div class="meter' + (cls ? ' ' + cls : '') + '"><i style="width:' + pct(f) + '%"></i></div>';
const dateStr = ts => { const d = new Date(ts); return d.getDate() + '/' + (d.getMonth() + 1); };

function methodBody(m) {
  return '<div class="key mc"><span class="lab">Quando lo riconosci</span>' + fx(m.when) + '</div>'
    + '<div class="key mc"><span class="lab">L’idea</span>' + fx(m.idea) + '</div>'
    + '<h3 class="h3">I passi</h3>' + fx(m.steps)
    + '<div class="key mc" style="border-left-color:var(--bad)"><span class="lab" style="color:var(--bad)">Le trappole</span>' + fx(m.trap) + '</div>';
}
function guideCards(gl) {
  return gl.map(g => {
    const st = S.g[g], gs = GD[g].s.length, k = S.gp[g] || 0;
    return '<a class="gcard" href="#/g/' + g + '"><b>' + fx(GD[g].t) + '</b><span>' + (st === 'ok' ? '<span class="tag ok">Capita</span>' : st === 'rev' ? '<span class="tag warn">Da rivedere</span>' : k ? '<span class="tag">Iniziata: passo ' + Math.min(k, gs) + ' di ' + gs + '</span>' : '<span class="tag mc">Da leggere</span>') + '<span>' + gs + ' passi</span><span>' + esc(srcLabel(g)) + '</span></span></a>';
  }).join('');
}
const qItems = l => '<ul class="qlist">' + l.map(q => '<li><a href="#/q/' + q + '">' + sqHTML(q) + '<span>' + fx(EX[q].t) + '<small>' + (isReal(q) ? esc(srcLabel(q)) : 'Nuovo, per allenarti') + '</small></span></a></li>').join('') + '</ul>';

function conceptHTML(c, inSection) {
  const s = cst(c), real = c.real.length;
  let h = '<p class="small">' + (real ? 'Compare in ' + plural(real, 'quesito vero', 'quesiti veri') + ' su ' + NREALVF + ' (' + pct(c.wt) + '% dei Vero/Falso dei capitoli 9 e 10).' : 'Nei fogli veri non è mai uscito un Vero/Falso su questo concetto: i quesiti qui sotto li ho scritti io, nello stesso formato.') + '</p>'
    + '<div class="key"><span class="lab">Cosa ti chiedono</span>' + fx(c.key) + '</div>'
    + '<div class="key"><span class="lab">Come si ragiona</span>' + fx(c.how) + '</div>';
  if (real) {
    h += '<h3 class="h3">Le regole che ti chiedono</h3>';
    c.rules.forEach((r, ri) => {
      h += '<div class="rule"><div class="v"><span class="rl">È vero che</span>' + fx(r.v) + '</div>' + (r.f ? '<div class="f"><span class="rl">È falso quando</span>' + fx(r.f) + '</div>' : '')
        + '<div class="w"><span class="rl">Perché</span>' + fx(r.w) + '</div>' + (r.q.length ? '<div class="rq"><span>' + plural(r.q.length, 'quesito vero', 'quesiti veri') + ':</span><span class="sqs">' + r.q.map(sqHTML).join('') + '</span>'
          + '<button type="button" class="btn sm vf sec" data-act="playrule" data-c="' + c.id + '" data-r="' + ri + '">Provala</button></div>' : '') + '</div>';
    });
  } else {
    c.rules.forEach(r => { h += '<div class="rule"><div class="v"><span class="rl">È vero che</span>' + fx(r.v) + '</div>' + (r.f ? '<div class="f"><span class="rl">È falso quando</span>' + fx(r.f) + '</div>' : '') + '<div class="w"><span class="rl">Perché</span>' + fx(r.w) + '</div></div>'; });
  }
  h += '<h3 class="h3">Mettiti alla prova</h3><div class="row">'
    + (real ? '<button type="button" class="btn vf" data-act="playc" data-c="' + c.id + '">Allenati: ' + plural(real, 'quesito vero', 'quesiti veri') + '</button>' : '')
    + (c.extra.length ? '<button type="button" class="btn vf' + (real ? ' sec' : '') + '" data-act="playcx" data-c="' + c.id + '">' + (real ? 'Altri ' + c.extra.length + ' nuovi' : 'Allenati: ' + plural(c.extra.length, 'quesito nuovo', 'quesiti nuovi')) + '</button>' : '') + '</div>'
    + '<p class="small" style="margin-top:.8rem">' + (s.m ? 'Finora: ' + pct(s.p) + '% su ' + plural(s.m, 'quesito', 'quesiti') + '.' : 'Non hai ancora risposto a nessuno.') + (c.extra.length ? ' I quesiti “nuovi” li ho scritti io: non vengono dai fogli.' : '') + '</p>';
  return h;
}

function examList(s) {
  const l = s.vfq.filter(isReal).concat(s.mcReal).sort((a, b) => a.localeCompare(b));
  if (!l.length) return '';
  return '<h3 class="h3">I ' + l.length + ' quesiti veri di questa sezione, uno per uno</h3><p class="small">Così vedi con che forma si presenta davvero. Toccane uno per aprirlo: i Vero/Falso portano al loro concetto, le multiple alla soluzione.</p><ul class="qlist">'
    + l.map(q => {
      const vf = EX[q].k === 'vf', href = vf ? '#/c/' + CID[q][0] : GD[q] ? '#/g/' + q : '#/q/' + q;
      return '<li><a href="' + href + '">' + sqHTML(q) + '<span>' + fx(EX[q].t) + '<small>' + (vf ? 'Vero/Falso' : GD[q] ? 'Multipla, svolta passo per passo' : 'Multipla') + ' · ' + esc(srcLabel(q)) + '</small></span></a></li>';
    }).join('') + '</ul>';
}

/* ---------------------------------------------------------------- Mappa */
function viewHome() {
  const R = readiness(S.pf.mode), T = totalProg(), due = dueIds(), nx = nextStep(), nAns = Object.keys(S.a).length;
  let h = '<section class="hero"><p class="crumb">Capitoli 9 e 10</p><h1 class="h1">Equazioni differenziali e serie, a fondo</h1>'
    + '<p class="lead">Dieci sezioni da studiare a tappe: teoria, enunciati, Vero/Falso, multiple, domanda aperta. Ogni esempio viene da un quesito vero degli scritti, con il motivo di ogni passaggio.</p>'
    + '<div class="big"><b>' + pct(T.f) + '%</b><span>del percorso fatto<br>' + T.done + ' tappe su ' + T.stages + ' · ' + T.secs + ' sezioni su ' + SECS.length + ' complete</span></div>' + meter(T.f) + '</section>';
  const cont = [];
  if (S.last && S.last.h) cont.push('<p>Riprendi da dove eri<small>' + esc(S.last.t) + '</small></p><a class="btn" href="' + esc(S.last.h) + '">Riprendi</a>');
  if (nx && !(S.last && S.last.h === nx.h)) cont.push('<p>Prossima tappa<small>Sezione ' + nx.sec.n + ' · ' + nx.name + (nx.p.tot > 1 ? ' (' + nx.p.done + ' di ' + nx.p.tot + ')' : '') + '</small></p><a class="btn sec" href="' + nx.h + '">Vai</a>');
  if (due.length) cont.push('<p>' + plural(due.length, 'domanda da ripassare', 'domande da ripassare') + '<small>Sono quelle che stai per dimenticare</small></p><button type="button" class="btn sec" data-act="due">Ripassa ora</button>');
  cont.forEach(c => { h += '<div class="cont">' + c + '</div>'; });

  h += '<h2 class="h2" style="margin-top:1.4rem">Quanto sei pronto su questa parte</h2>';
  if (R.enough) {
    h += '<div class="panel"><div class="ptgrid"><div class="ptile"><b>' + num(R.exp) + '</b><span>punti attesi su ' + num(R.max) + '</span></div><div class="ptile"><b>' + pct(R.frac) + '%</b><span>del massimo di questa parte</span></div><div class="ptile"><b>' + pct(THR / 33) + '%</b><span>serve in media per la soglia ' + THR + ' su 33</span></div></div>'
      + '<p class="small">Su un foglio vero escono in media ' + num(R.avgV) + ' Vero/Falso e ' + num(R.avgM) + ' multiple di questi due capitoli. La stima usa le tue risposte, pesate come escono nei fogli, rispondendo solo dove conviene; gli argomenti che non hai provato valgono il 40%. È un modello, non una previsione.</p></div>';
  } else {
    h += '<div class="need">Per stimare i punti servono almeno ' + R.needV + ' Vero/Falso e ' + R.needM + ' multiple diverse. Ne hai fatti <b>' + R.nv + '</b> e <b>' + R.nm + '</b>. Prima non mostro percentuali: sarebbero inventate.</div>';
  }
  [9, 10].forEach(ch => {
    h += '<div class="chead ch' + ch + '"><b>Capitolo ' + ch + '</b><span>' + chT(ch) + '</span></div><div class="sgrid">';
    SECS.filter(s => s.ch === ch).forEach(s => {
      const p = secProg(s);
      h += '<a class="scard ' + ccls(s) + '" href="#/s/' + s.n + '"><span class="no">' + s.n + '</span><h3>' + secT(s.n) + '</h3><p class="fr">' + fq(s) + '</p>' + pills(s) + meter(p.f) + '</a>';
    });
    h += '</div>';
  });
  h += '<h2 class="h2">Gli strumenti per i dubbi</h2><div class="tgrid">'
    + '<a class="tcard" href="#/t/serie"><span class="k">ALBERO</span><h3>Quale criterio uso per questa serie?</h3><p>Rispondi a poche domande e arrivi al criterio giusto.</p></a>'
    + '<a class="tcard" href="#/t/eq"><span class="k">ALBERO</span><h3>Che equazione differenziale ho?</h3><p>Dal tipo di equazione al metodo, senza dubbi.</p></a>'
    + '<a class="tcard" href="#/t/somiglianza"><span class="k">GENERATORE</span><h3>La soluzione particolare</h3><p>Forma, risonanza e coefficienti, passo per passo.</p></a>'
    + '<a class="tcard" href="#/tools"><span class="k">ALTRI</span><h3>Somme parziali, variabile composta, formulario</h3><p>Tutti gli strumenti in un posto.</p></a></div>';
  h += '<h2 class="h2">Ultimi 14 giorni</h2><div class="days" role="img" aria-label="Giorni di studio">';
  const t0 = new Date(); for (let k = 13; k >= 0; k--) { const d = new Date(t0.getFullYear(), t0.getMonth(), t0.getDate() - k), n = S.log[isoOf(d)] || 0; h += '<i class="' + (n >= 20 ? 'l3' : n >= 8 ? 'l2' : n ? 'l1' : '') + '" title="' + d.getDate() + '/' + (d.getMonth() + 1) + ': ' + plural(n, 'azione', 'azioni') + '"></i>'; }
  h += '</div>';
  if (S.sim.length) h += '<h2 class="h2">Le tue simulazioni</h2><ul class="hist">' + S.sim.slice(0, 5).map(s => '<li><b>' + s.pts + (s.max ? '/' + s.max : '') + '</b><span>' + esc(s.label) + ' · ' + dateStr(s.t) + '</span></li>').join('') + '</ul>';
  if (!nAns && !Object.keys(S.t).length) h += '<p class="small" style="margin-top:1.4rem">Si comincia dalla prima sezione, 9.1: apri la carta e leggi la teoria. Le spunte e le risposte restano salvate.</p>';
  return '<div class="wide">' + h + '</div>';
}

/* ---------------------------------------------------------------- pagina di sezione, a tappe */
function stageT(s) {
  let h = '<div class="note"><span class="lab">Che cosa serve all’esame</span>' + fx(s.serve) + '</div>'
    + '<h2 class="h2">La teoria</h2><div class="mt">' + fx(s.theory) + '</div>'
    + '<details class="fold" open><summary>Per capirla a fondo</summary><div class="fb mt">' + fx(s.deep) + '</div></details>'
    + '<div class="note"><span class="lab">Da sapere</span>' + fx(s.sap) + '</div>'
    + '<div class="note bad"><span class="lab">Gli errori tipici</span>' + fx(s.err) + '</div>'
    + '<h2 class="h2">Come si presenta all’esame</h2>'
    + (s.esame ? '<div class="note exam"><span class="lab">Nei fogli veri</span>' + fx(s.esame) + '</div>' : '') + examList(s);
  const on = !!S.t[s.n];
  h += '<div class="seen' + (on ? ' on' : '') + '"><p>' + (on ? 'Hai segnato questa teoria come letta.' : 'Quando hai letto e capito la teoria, segnala: la tappa si colora nella mappa.') + '</p><button type="button" class="btn' + (on ? ' sec' : '') + '" data-act="tseen" data-n="' + s.n + '">' + (on ? '✓ Letta (tocca per togliere)' : 'Ho letto e capito') + '</button></div>';
  return h;
}
function stageE(s) {
  let h = '<p class="lead">Per ogni enunciato: prova a dirlo a voce, con le ipotesi, poi aprilo e controlla. I Vero/Falso cambiano proprio un’ipotesi o una conclusione.</p>';
  s.ths.forEach(k => {
    const t = TH[k], st = S.k[k], open = REV[k];
    h += '<article class="ecard ' + (st === 'ok' ? 'ok' : st === 'rev' ? 'rev' : '') + '"><h3>' + esc(t.n) + (st === 'ok' ? ' <span class="tag ok">Lo so</span>' : st === 'rev' ? ' <span class="tag warn">Da rivedere</span>' : '') + '</h3>';
    if (!open) h += '<p class="small">Dillo a voce, poi apri l’enunciato.</p><button type="button" class="btn sm" data-act="erev" data-k="' + esc(k) + '">Mostra l’enunciato</button>';
    else h += '<div class="ans">' + fx(t.h) + '</div><div class="mark2"><button type="button" class="btn sm' + (st === 'ok' ? '' : ' sec') + '" data-act="emark" data-k="' + esc(k) + '" data-v="ok">' + (st === 'ok' ? '✓ Lo sapevo' : 'Lo sapevo') + '</button><button type="button" class="btn sm sec" data-act="emark" data-k="' + esc(k) + '" data-v="rev">Da rivedere</button><button type="button" class="btn sm ghost" data-act="ehide" data-k="' + esc(k) + '">Nascondi</button></div>';
    h += '</article>';
  });
  return h;
}
function stageV(s) {
  if (!s.cons.length) return '<div class="note"><span class="lab">Nessun concetto</span>In questa sezione non ci sono Vero/Falso.</div>';
  let h = '<p class="lead">Un Vero/Falso è quasi sempre una regola vera con un dettaglio cambiato. Ogni concetto raccoglie le regole che i quesiti veri mettono alla prova, la trappola tipica e il perché.</p>';
  s.cons.forEach(c => { h += '<h2 class="h2">' + fx(c.t) + '</h2>' + conceptHTML(c, true); });
  return h;
}
function stageM(s) {
  let h = '';
  if (!s.meth.length && !s.mcReal.length && !s.mcNew.length) return '<div class="note"><span class="lab">Nessuna multipla</span>In questa sezione non ci sono multiple.</div>';
  if (!s.mcReal.length) h += '<div class="note exam"><span class="lab">Nei fogli veri</span>In questa sezione non è mai uscita una multipla: gli esercizi veri sono Vero/Falso. Qui trovi il metodo e ' + (s.mcNew.length ? 'i quesiti nuovi che ho scritto per allenarti.' : 'nulla da calcolare.') + '</div>';
  s.meth.forEach(m => { h += '<details class="fold"' + (s.mcReal.length ? ' open' : '') + '><summary>Il metodo: ' + fx(m.t) + '</summary><div class="fb">' + methodBody(m) + '<p><a href="#/m/' + m.id + '">Apri la pagina del metodo</a>, con tutte le sezioni che lo usano.</p></div></details>'; });
  if (s.gl.length) h += '<h2 class="h2">' + (s.gl.length === 1 ? 'Un esempio svolto per intero' : 'Esempi svolti per intero') + '</h2><p>Un quesito vero, passo per passo: ogni passaggio dice che cosa si fa, perché e da dove viene la regola usata. In fondo c’è l’analisi di ogni opzione.</p>' + guideCards(s.gl);
  if (s.tocca.length) h += '<h2 class="h2">Tocca a te: quesiti veri</h2><p>' + plural(s.tocca.length, 'multipla vera', 'multiple vere') + ' di questa sezione. Rispondi, poi leggi la soluzione. ' + (s.mcReal.length ? '' : '') + '</p><div class="row"><button type="button" class="btn" data-act="plays" data-n="' + s.n + '" data-w="tocca">Allenati su queste ' + s.tocca.length + '</button></div>' + qItems(s.tocca);
  if (s.mcNew.length) h += '<h2 class="h2">Quesiti nuovi, per allenarti di più</h2><p>Li ho scritti io nello stesso formato dei veri, con la soluzione svolta: non vengono dai fogli.</p><div class="row"><button type="button" class="btn sec" data-act="plays" data-n="' + s.n + '" data-w="new">Allenati su questi ' + s.mcNew.length + '</button></div><details class="fold"><summary>Elenco dei ' + s.mcNew.length + ' quesiti nuovi</summary><div class="fb">' + qItems(s.mcNew) + '</div></details>';
  return h;
}
function stageA(s) {
  if (!s.open) return '<div class="note"><span class="lab">Nessuna domanda aperta</span>Per questa sezione non c’è una domanda di teoria scritta per esteso. Gli enunciati che servono sono nella tappa «Enunciati».</div>';
  const e = EX[s.open], st = S.o[s.open], shown = REV['o' + s.open], kc = KCS[s.open] || [];
  let h = '<p class="lead">Alcune domande si scrivono per esteso. Rispondi su un foglio senza guardare, poi confronta con la traccia e spunta i punti che hai scritto davvero.</p>'
    + '<article class="qc"><div class="meta"><span class="tag">Domanda di teoria</span>' + (st === 'ok' ? '<span class="tag ok">La so</span>' : st === 'rev' ? '<span class="tag warn">Da rivedere</span>' : '') + '</div><div class="qt">' + fx(e.q) + '</div>';
  if (!shown) h += '<button type="button" class="btn" data-act="orev" data-id="' + s.open + '">Ho risposto: mostra la traccia</button>';
  else {
    h += '<div class="ans" style="padding:.7rem .95rem;border-left:4px solid var(--c1);background:var(--bg);border-radius:0 10px 10px 0"><span class="lab" style="display:block;font:750 .78rem/1 var(--sans);color:var(--c1);margin-bottom:.4rem">Traccia di risposta</span>' + fx(e.a) + '</div>';
    if (e.kc && e.kc.length) h += '<h3 class="h3">Hai scritto tutti questi punti?</h3><ul class="kcl">' + e.kc.map((x, i) => '<li><label><input type="checkbox" data-kc="' + i + '" data-id="' + s.open + '"' + (kc[i] ? ' checked' : '') + '><span>' + fx(x) + '</span></label></li>').join('') + '</ul>';
    h += '<div class="mark2"><button type="button" class="btn sm' + (st === 'ok' ? '' : ' sec') + '" data-act="omark" data-id="' + s.open + '" data-v="ok">' + (st === 'ok' ? '✓ La so' : 'La so') + '</button><button type="button" class="btn sm sec" data-act="omark" data-id="' + s.open + '" data-v="rev">Da rivedere</button><button type="button" class="btn sm ghost" data-act="ohide" data-id="' + s.open + '">Nascondi la traccia</button></div>';
  }
  return h + '</article>';
}
function viewSection(n, g) {
  const s = SECBY[n]; if (!s) return viewHome();
  if (!STAGES.some(x => x[0] === g)) g = 't';
  let h = '<div class="col ' + ccls(s) + '"><p class="crumb"><a href="#/">Mappa</a> · Capitolo ' + s.ch + ' · ' + chT(s.ch) + '</p><div class="sechd ' + ccls(s) + '"><span class="no">' + s.n + '</span></div><h1 class="h1">' + secT(s.n) + '</h1><p class="small">' + fq(s) + '</p></div>';
  h += '<nav class="stagenav ' + ccls(s) + '" aria-label="Tappe della sezione">' + STAGES.map(([k, name]) => {
    const p = stageProg(s, k);
    return '<a class="stg ' + (p.state === 'done' ? 'done' : p.state === 'part' ? 'part' : p.state === 'none' ? 'none' : '') + '" href="#/s/' + s.n + '/' + k + '"' + (k === g ? ' aria-current="page"' : '') + '><i class="dot"></i>' + name + (p.tot > 1 ? ' <small>' + p.done + '/' + p.tot + '</small>' : '') + '</a>';
  }).join('') + '</nav>';
  h += '<div class="col ' + ccls(s) + '">' + ({ t: stageT, e: stageE, v: stageV, m: stageM, a: stageA }[g])(s);
  const gi = STAGES.findIndex(x => x[0] === g), pv = STAGES[gi - 1], nx = STAGES[gi + 1], si = SECIDX[s.n];
  h += '<div class="pn">' + (pv ? '<a href="#/s/' + s.n + '/' + pv[0] + '"><small>← Tappa precedente</small>' + pv[1] + '</a>' : si > 0 ? '<a href="#/s/' + SECS[si - 1].n + '/a"><small>← Sezione precedente</small>' + SECS[si - 1].n + '</a>' : '<span></span>')
    + (nx ? '<a href="#/s/' + s.n + '/' + nx[0] + '"><small>Tappa successiva →</small>' + nx[1] + '</a>' : SECS[si + 1] ? '<a href="#/s/' + SECS[si + 1].n + '"><small>Sezione successiva →</small>' + SECS[si + 1].n + '</a>' : '<a href="#/esame"><small>Fine →</small>Come si presenta all’esame</a>') + '</div></div>';
  return h;
}

/* ---------------------------------------------------------------- concetto e metodo (pagine di dettaglio) */
function viewConcept(id) {
  const c = CONBY[id]; if (!c) return viewHome();
  const i = CON.indexOf(c), pv = CON[i - 1], nx = CON[i + 1];
  return '<div class="col"><p class="crumb"><a href="#/">Mappa</a> · <a href="#/s/' + c.sec + '/v">sezione ' + c.sec + ' · Vero/Falso</a></p><h1 class="h1">' + fx(c.t) + '</h1>'
    + conceptHTML(c)
    + '<div class="pn">' + (pv ? '<a href="#/c/' + pv.id + '"><small>← Precedente</small>' + fx(pv.t) + '</a>' : '<span></span>') + (nx ? '<a href="#/c/' + nx.id + '"><small>Successivo →</small>' + fx(nx.t) + '</a>' : '') + '</div></div>';
}
function viewMethod(id) {
  const m = METBY[id]; if (!m) return viewHome();
  const i = MET.indexOf(m), s = mst(m);
  let h = '<div class="col"><p class="crumb"><a href="#/">Mappa</a> · metodo · sezioni ' + m.secs.join(', ') + '</p><h1 class="h1">' + fx(m.t) + '</h1>'
    + '<p class="small">Uscito in ' + m.app + ' prove su ' + D.days + ' · ' + plural(m.q.length, 'multipla vera', 'multiple vere') + ' nei fogli.</p>' + methodBody(m);
  if (m.g.length) h += '<h2 class="h2">' + (m.g.length === 1 ? 'Un esempio svolto per intero' : 'Esempi svolti per intero') + '</h2>' + guideCards(m.g);
  if (m.tocca.length) h += '<h2 class="h2">Tocca a te</h2><p>' + plural(m.tocca.length, 'multipla vera', 'multiple vere') + ' dello stesso metodo. ' + (s.m ? 'Finora: ' + pct(s.p) + '% su ' + plural(s.m, 'quesito', 'quesiti') + '.' : '') + '</p><div class="row"><button type="button" class="btn" data-act="playm" data-m="' + m.id + '">Allenati su queste ' + m.tocca.length + '</button></div>' + qItems(m.tocca);
  if (m.nuovi.length) h += '<h2 class="h2">Quesiti nuovi</h2><p>Scritti da me nello stesso formato, non vengono dai fogli.</p><div class="row"><button type="button" class="btn sec" data-act="playmn" data-m="' + m.id + '">Allenati su questi ' + m.nuovi.length + '</button></div><details class="fold"><summary>Elenco dei ' + m.nuovi.length + ' quesiti nuovi</summary><div class="fb">' + qItems(m.nuovi) + '</div></details>';
  const pv = MET[i - 1], nx = MET[i + 1];
  return h + '<div class="pn">' + (pv ? '<a href="#/m/' + pv.id + '"><small>← Precedente</small>' + fx(pv.t) + '</a>' : '<span></span>') + (nx ? '<a href="#/m/' + nx.id + '"><small>Successivo →</small>' + fx(nx.t) + '</a>' : '') + '</div></div>';
}
function viewQ(id) {
  if (!EX[id] || EX[id].k !== 'mc') return viewHome();
  const e = EX[id], s = SECBY[e.sec], l = s.mcReal.concat(s.mcNew), i = l.indexOf(id), nx = l[i + 1];
  return '<div class="col"><p class="crumb"><a href="#/">Mappa</a> · <a href="#/s/' + s.n + '/m">sezione ' + s.n + ' · Multiple</a></p>' + qcard(id, ANS[id])
    + '<div class="row"><button type="button" class="btn sec" data-act="reset1" data-id="' + id + '"' + (ANS[id] ? '' : ' hidden') + '>Riprova</button>' + (nx ? '<a class="btn" href="#/q/' + nx + '">Prossima della sezione</a>' : '<a class="btn" href="#/s/' + s.n + '/m">Torna alla sezione</a>') + '</div></div>';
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
  const g = GD[id]; if (!g) return viewHome();
  const e = EX[id], m = METBY[g.m], n = g.s.length, k = Math.min(S.gp[id] || 0, n), pick = GPICK[id];
  let h = '<div class="col"><p class="crumb"><a href="#/">Mappa</a> · <a href="#/s/' + g.sec + '/m">sezione ' + g.sec + ' · Multiple</a> · ' + fx(m.t) + '</p><h1 class="h1">' + fx(g.t) + '</h1>'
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
      + '<p>Ora prova da solo: <a href="#/s/' + g.sec + '/m">le altre multiple di questa sezione</a>.</p>';
  }
  const gl = Object.keys(GD), gi = gl.indexOf(id), prv = gl[gi - 1], nxt = gl[gi + 1];
  h += '<div class="pn">' + (prv ? '<a href="#/g/' + prv + '"><small>← Guida precedente</small>' + fx(GD[prv].t) + '</a>' : '<span></span>') + (nxt ? '<a href="#/g/' + nxt + '"><small>Guida successiva →</small>' + fx(GD[nxt].t) + '</a>' : '') + '</div></div>';
  return h;
}

/* ---------------------------------------------------------------- Rivedi */
function viewRev() {
  const due = dueIds(), wr = wrongIds(), grev = Object.keys(GD).filter(g => S.g[g] === 'rev');
  const erev = SECS.flatMap(s => s.ths.filter(k => S.k[k] === 'rev').map(k => [s.n, k])), orev = SECS.filter(s => s.open && S.o[s.open] === 'rev');
  let h = '<div class="col"><p class="crumb">Rivedi</p><h1 class="h1">Ripasso e errori</h1>'
    + '<p class="lead">Una domanda giusta torna dopo 1, 3, 7, 14, 30 giorni; una sbagliata torna il giorno dopo e riparte da capo. Così ripassi quello che stai per dimenticare.</p>'
    + '<h2 class="h2">Da ripassare oggi</h2>' + (due.length ? '<p>' + plural(due.length, 'domanda', 'domande') + ' in scadenza.</p><div class="row"><button class="btn" data-act="due">Ripassa ora</button></div>' : '<p>Niente in scadenza. Torna domani, o vai avanti con il percorso.</p>');
  h += '<h2 class="h2">Sbagliate all’ultima volta</h2>';
  if (!wr.length) h += '<p>Nessuna. Quando sbagli una domanda la trovi qui, finché non la rifai giusta.</p>';
  else {
    h += '<div class="row"><button class="btn" data-act="wrong">Rifai le ' + Math.min(wr.length, 20) + ' più recenti</button></div><ul class="qlist">' + wr.slice(0, 40).map(q => {
      const vf = EX[q].k === 'vf', link = vf ? '#/c/' + CID[q][0] : '#/q/' + q;
      return '<li><a href="' + link + '">' + sqHTML(q) + '<span>' + fx(EX[q].t) + '<small>' + (vf ? 'Vero/Falso · ' + plain(CONBY[CID[q][0]].t) : 'Multipla · sezione ' + EX[q].sec) + (isReal(q) ? '' : ' · nuovo') + '</small></span></a></li>';
    }).join('') + '</ul>' + (wr.length > 40 ? '<p class="small">Mostrate le 40 più recenti.</p>' : '');
    const bySec = {}; wr.forEach(q => { bySec[EX[q].sec] = (bySec[EX[q].sec] || 0) + 1; });
    const top = Object.keys(bySec).sort((a, b) => bySec[b] - bySec[a]).slice(0, 4);
    h += '<h2 class="h2">Dove sbagli di più</h2><ul class="qlist">' + top.map(n => '<li><a href="#/s/' + n + '"><span class="tag ' + (SECBY[n].ch === 9 ? 'mc' : 'warn') + '">' + n + '</span><span>' + secT(n) + '<small>' + plural(bySec[n], 'sbagliata', 'sbagliate') + '</small></span></a></li>').join('') + '</ul>';
  }
  if (grev.length) h += '<h2 class="h2">Guide da rivedere</h2>' + guideCards(grev);
  if (erev.length) h += '<h2 class="h2">Enunciati da rivedere</h2><ul class="qlist">' + erev.map(([n, k]) => '<li><a href="#/s/' + n + '/e"><span class="tag warn">' + n + '</span><span>' + esc(TH[k].n) + '</span></a></li>').join('') + '</ul>';
  if (orev.length) h += '<h2 class="h2">Domande aperte da rivedere</h2><ul class="qlist">' + orev.map(s => '<li><a href="#/s/' + s.n + '/a"><span class="tag warn">' + s.n + '</span><span>' + fx(EX[s.open].t) + '</span></a></li>').join('') + '</ul>';
  return h + '</div>';
}

/* ---------------------------------------------------------------- Esame */
function viewEsame() {
  const pg = D.pages.esame, byFreq = SECS.slice().sort((a, b) => b.st.app - a.st.app || (b.st.vf + b.st.mc) - (a.st.vf + a.st.mc));
  let h = '<div class="col"><p class="crumb">Esame</p><h1 class="h1">' + fx(pg.t) + '</h1><div class="mt">' + fx(pg.h) + '</div>';
  h += '<h2 class="h2">Da dove cominciare</h2><p>In ordine di frequenza nei fogli veri. La barra è il numero di prove su ' + D.days + ' in cui la sezione compare; a destra c’è il tuo avanzamento.</p><div class="bars">'
    + byFreq.map(s => '<div class="bar-r ' + ccls(s) + '" style="--cc:var(--ch' + s.ch + ')"><a href="#/s/' + s.n + '"><b>' + s.n + '</b></a><div class="tr"><i style="width:' + pct(s.st.app / D.days) + '%"></i></div><small>' + s.st.app + '/' + D.days + ' · ' + pct(secProg(s).f) + '%</small></div>').join('') + '</div>'
    + '<div class="legend"><span><i style="background:var(--ch9)"></i>Capitolo 9</span><span><i style="background:var(--ch10)"></i>Capitolo 10</span></div>';
  const eras = Object.keys(D.rules), last = eras[eras.length - 1];
  h += '<h2 class="h2">Come si calcolano i punti</h2><p>Le regole sono stampate sui fogli e sono cambiate nel tempo. Quelle dell’ultimo foglio:</p><div class="panel"><ul>' + D.rules[last].righe.map(r => '<li>' + esc(r) + '</li>').join('') + '</ul></div>'
    + '<details class="fold"><summary>Le regole degli altri fogli</summary><div class="fb">' + eras.filter(e => e !== last).map(e => '<ul>' + D.rules[e].righe.map(r => '<li>' + esc(r) + '</li>').join('') + '</ul>').join('<hr style="border:0;border-top:1px solid var(--line2);margin:.8rem 0">') + '</div></details>';
  return h + '</div>';
}

/* ---------------------------------------------------------------- Come funziona */
function viewInfo() {
  const pg = D.pages.percorso;
  return '<div class="col info"><p class="crumb">Come funziona</p><h1 class="h1">' + fx(pg.t) + '</h1><div class="mt">' + fx(pg.h) + '</div>'
    + '<h2 class="h2">Il punteggio stimato</h2><p>È un modello, non una previsione. Prende le tue risposte per ogni concetto e metodo, le pesa per quanto spesso quell’argomento esce nei fogli veri, e calcola quanti punti ti aspetti sulla parte dei capitoli 9 e 10 di un foglio. Compare solo dopo almeno 6 Vero/Falso e 4 multiple diverse, perché prima sarebbe inventato.</p>'
    + '<h2 class="h2">Cosa so e cosa no</h2><ul><li>I quesiti «veri» sono trascritti dai fogli dei compiti. Le soluzioni, le regole e le spiegazioni le ho scritte io: confrontale con quelle del docente.</li><li>I quesiti «nuovi» li ho scritti io nello stesso formato. Sono segnati come tali.</li><li>Nelle sezioni 9.1, 9.4, 10.2 e 10.5 non ci sono multiple vere, e in 10.5 non ci sono nemmeno Vero/Falso veri: lì trovi quesiti miei.</li><li>Dai fogli non risulta la durata della prova, se si può usare la calcolatrice o se c’è un orale: non lo invento. I tempi del cronometro sono una mia stima.</li></ul>'
    + '<h2 class="h2">I tuoi dati</h2><p>I progressi si salvano in questo browser e, se sei collegato, nel tuo account: restano quando richiudi e riapri, anche da un altro dispositivo. Non li condivido con nessuno.</p>'
    + '<div class="row"><button type="button" class="btn danger" data-act="reset">Azzera tutti i progressi</button></div></div>';
}
