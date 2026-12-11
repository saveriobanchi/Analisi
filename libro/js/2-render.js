'use strict';
/* Pezzi di pagina: ogni funzione restituisce HTML con i segnaposto delle formule, che fx() espande alla fine. */
const cap = s => s ? s.charAt(0).toUpperCase() + s.slice(1) : s;
const para = h => /^\s*<(p|ul|ol|div|table)/.test(h) ? h : '<p>' + h + '</p>';
const lead1 = (h, label) => h.replace(/^<p>/, '<p><span class="lab">' + label + '</span>');
const optList = o => '<ol class="qo">' + o.map(x => '<li><div>' + x + '</div></li>').join('') + '</ol>';
const qBox = e => '<div class="qz"><div class="q">' + e.q + '</div>' + (e.o ? optList(e.o) : '') + '</div>';
const SOL = () => PF.think ? '' : ' open';

/* ---------------------------------------------------------------- Vero/Falso */
function realItem(i) {
  const v = VF[i];
  return '<div class="ri"><p class="src">' + esc(cap(v.s)) + '</p><div class="rq">' + v.q + '</div><div class="ra">' + v.r + '</div></div>';
}
function ruleHTML(r) {
  let h = '<div class="rl"><div class="vf"><span class="vfc v">Vero</span><div>' + r.v + '</div></div>';
  if (r.f) h += '<div class="vf"><span class="vfc f">Falso, se dicono</span><div>' + r.f + '</div></div>';
  h += '<details class="sol"' + SOL() + '><summary>Perché</summary><div class="why">' + r.w + '</div></details>';
  if (r.q.length) h += '<details class="rv"><summary>Com’è uscito davvero · ' + plural(r.q.length, 'quesito', 'quesiti') + '</summary>' + r.q.slice().sort().reverse().map(realItem).join('') + '</details>';
  else h += '<p class="fine-print">Nei fogli non è uscito da solo: lo trovi qui perché completa il ragionamento.</p>';
  return h + '</div>';
}
const conceptHTML = id => {
  const c = CON[id];
  return '<div class="cn"><h4>' + c.t + '</h4><div class="key">' + c.key + '</div><div class="how">' + c.how + '</div>' + c.rules.map(ruleHTML).join('') + '</div>';
};

/* ---------------------------------------------------------------- multiple: metodo, guide, casi */
const metHTML = id => {
  const m = MET[id];
  return '<aside class="mt"><span class="lab">Il metodo</span><h4>' + m.t + '</h4><span class="lab">Quando lo usi</span>' + m.when + '<span class="lab">L’idea</span>' + m.idea
    + '<span class="lab">I passi</span>' + m.steps + '<span class="lab">Le trappole</span>' + m.trap + '</aside>';
};
const derHTML = k => '<details class="der"><summary>Da dove viene: ' + DER[k].t + '</summary><div>' + DER[k].h + '</div></details>';
function guideHTML(id) {
  const g = GD[id], e = EXQ[id];
  const steps = g.s.map(s => '<li><h5>' + s.t + '</h5><div class="fa">' + s.fa + '</div><div class="cv">' + s.conto + '</div>'
    + '<div class="why"><span class="lab">Perché</span>' + s.w + '</div>' + (s.o ? derHTML(s.o) : '') + '</li>').join('');
  const opts = '<div class="opts"><h5>Le opzioni, una per una</h5><ol>' + g.o.map((o, i) => '<li' + (i + 1 === e.a ? ' class="ok"' : '') + '><div>'
    + (i + 1 === e.a ? lead1(para(o), 'Giusta.') : para(o)) + '</div></li>').join('') + '</ol></div>';
  return '<article class="gd" id="g-' + id + '"><header class="gd-h"><span class="gd-tag">Quesito reale · ' + esc(cap(e.s)) + '</span><h4>' + g.t + '</h4></header>'
    + qBox(e) + '<div class="rec">' + lead1(para(g.r), 'Come lo riconosci.') + '</div>'
    + '<details class="sol"' + SOL() + '><summary>La soluzione, passo per passo</summary><ol class="walk">' + steps + '</ol>' + opts
    + '<div class="mem"><span class="lab">Da ricordare</span>' + g.k + '</div></details></article>';
}
function caseHTML(id) {
  const c = CS[id];
  const steps = c.st.map((h, i) => '<li><div class="fa">' + h + '</div>' + (c.n[i] ? '<div class="why"><span class="lab">Perché</span>' + para(c.n[i]) + '</div>' : '') + '</li>').join('');
  return '<article class="gd" id="g-' + id + '"><header class="gd-h"><span class="gd-tag">Quesito reale · ' + esc(cap(c.s)) + '</span><h4>' + fx(c.t) + '</h4></header>'
    + qBox(c) + '<div class="rec">' + lead1(para(c.w), 'Come lo riconosci.') + '</div>'
    + '<details class="sol"' + SOL() + '><summary>La soluzione, passo per passo</summary><ol class="walk">' + steps + '</ol>'
    + '<p class="rs">' + c.res + '</p>' + (c.trap ? '<div class="trap"><span class="lab">Attenzione</span><p>' + c.trap + '</p></div>' : '')
    + (c.r ? '<div class="mem"><span class="lab">Da ricordare</span>' + para(c.r) + '</div>' : '') + '</details></article>';
}
function openHTML(id) {
  const o = OP[id];
  return '<div class="op"><span class="lab">Domanda di teoria, a risposta aperta</span><div class="op-q">' + para(o.q) + '</div>'
    + '<details class="sol"' + SOL() + '><summary>La risposta modello e i punti di controllo</summary><div>' + para(o.a) + '</div>'
    + (o.kc && o.kc.length ? '<span class="lab">Punti di controllo</span><ul class="kc">' + o.kc.map(k => '<li>' + k + '</li>').join('') + '</ul>' : '') + '</details></div>';
}

/* ---------------------------------------------------------------- controllo a mente */
function cardHTML(c) {
  const [qid, cid, ri] = c, v = VF[qid], st = cardState(qid);
  const chip = st ? '<span class="cd-st ' + (st === 1 ? 'ok' : 'no') + '">' + (st === 1 ? 'Lo sapevo' : 'Da rivedere') + '</span>' : '';
  return '<div class="cd" data-id="' + qid + '"><div class="cd-q"><p class="fine-print" style="margin:0 0 .3rem">Vero o falso? ' + chip + '</p>' + v.q + '</div>'
    + '<button class="btn sm sec2" type="button" data-act="show">Mostra la risposta</button>'
    + '<div class="cd-a" hidden>' + v.r + CON[cid].rules[ri].w
    + '<div class="cd-act"><button class="btn sm" type="button" data-act="know">Lo sapevo</button><button class="btn sm sec2" type="button" data-act="again">Da rivedere</button></div></div></div>';
}
const checkHTML = n => {
  const cs = CARDS[n];
  return cs.length ? '<div class="chk"><h3>Controllo a mente</h3><p class="hint">Leggi l’affermazione, pensa se è vera o falsa, poi tocca. Sono quesiti veri dell’esame.</p>' + cs.map(cardHTML).join('') + '</div>' : '';
};

/* ---------------------------------------------------------------- sezione */
function examPart(n) {
  const s = SEC[n];
  let h = '';
  if (s.con.length) h += '<h4 class="sub">Nei Vero/Falso</h4>' + s.con.map(conceptHTML).join('');
  if (s.gd.length || s.cs.length) {
    h += '<h4 class="sub">Nelle multiple</h4>' + s.met.map(metHTML).join('') + s.gd.map(guideHTML).join('') + s.cs.map(caseHTML).join('');
  }
  if (s.op.length) h += '<h4 class="sub">Domanda di teoria</h4>' + s.op.map(openHTML).join('');
  if (!h) return '<div class="part"><h3>All’esame <small>' + esc(examLine(n)) + '</small></h3><p>Questa sezione non è uscita da sola nei fogli, né tra i Vero/Falso né tra le multiple. La teoria che hai appena letto serve a capire le sezioni che escono.</p></div>';
  return '<div class="part"><h3>All’esame <small>' + esc(examLine(n)) + '</small></h3>' + (s.ex && s.ex.esame ? '<div class="xt">' + s.ex.esame + '</div>' : '') + h + '</div>';
}
function footHTML(n) {
  const i = SECIDX[n], nx = ORDER[i + 1];
  return '<footer class="sf"><button class="btn sm sec2" type="button" data-act="read" data-sec="' + n + '" aria-pressed="' + isRead(n) + '">' + (isRead(n) ? '✓ Letta' : 'Segna come letta') + '</button>'
    + '<button class="btn sm sec2" type="button" data-act="reread" data-sec="' + n + '" aria-pressed="' + isRe(n) + '">Da rileggere</button>'
    + (nx ? '<a class="nx" href="#/s/' + nx + '">Avanti: ' + nx + ' ' + secTitle(nx) + ' →</a>' : '<a class="nx" href="#/fine">Avanti: l’ultimo giorno →</a>') + '</footer>';
}
function sectionHTML(n) {
  const s = SEC[n];
  let h = '<section class="sec" id="sec-' + n + '" data-sec="' + n + '"><header class="sh"><span class="snum">' + n + '</span><h2>' + s.t + '</h2>'
    + '<p class="smeta"><span class="chip pri">' + dots(s.pr) + PRL[s.pr] + '</span><span>' + esc(examLine(n)) + '</span><span>≈ ' + fmtMin(secMin(n)) + '</span></p></header>';
  if (collapsed(n)) {
    h += '<div class="sbrief">' + para(s.ex ? s.ex.serve : s.b) + '</div><div class="skip-note">Nel percorso essenziale questa sezione si salta: esce poco o mai da sola. Se hai tempo, leggila comunque.<br>'
      + '<button class="btn sm sec2" type="button" data-act="open" data-sec="' + n + '">Leggi comunque (≈ ' + fmtMin(s.m) + ')</button></div>';
    return h + footHTML(n) + '</section>';
  }
  h += '<div class="sbrief">' + para(s.ex ? s.ex.serve : s.b) + '</div><div class="th">' + s.h + '</div>';
  if (s.ex) {
    h += '<div class="xt"><h4>Da saper fare</h4>' + s.ex.sapere + '<h4>Per capirlo a fondo</h4>' + s.ex.approfondimento + '<h4>Gli errori tipici</h4>' + s.ex.errori + '</div>';
  }
  return h + examPart(n) + checkHTML(n) + footHTML(n) + '</section>';
}
const sheetHTML = c => c.sheet.length
  ? '<div class="cfm"><h2>Da ricordare, capitolo ' + c.n + '</h2><p class="hint">Il formulario del capitolo, in una pagina: rileggilo prima di chiudere.</p><div class="tw"><table class="two"><thead><tr><th>Argomento</th><th>Da ricordare</th></tr></thead><tbody>'
    + c.sheet.map(r => '<tr><td>' + r[0] + '</td><td>' + r[1] + '</td></tr>').join('') + '</tbody></table></div></div>' : '';
