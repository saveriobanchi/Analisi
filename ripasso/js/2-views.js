/* Le tre sezioni: Argomenti (home e schede), Teoria, Modello. Ogni vista restituisce HTML; fx() disegna le formule. */
const chip = n => '<span class="chip ch' + n + '">Cap. ' + n + '</span>';
const CHEV = '<svg class="chev" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>';
const BACK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg>';
const CHECK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.2 4.2L19 7"/></svg>';
const LET = 'ABCDE';
const syncLine = () => '<p class="sync" id="sync">' + esc(syncText) + '</p>';

/* ---------------------------------------------------------------- Argomenti: home */
const norm = s => plain(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
const topicMeta = t => t.st.pr ? 'Esce in ' + t.st.pr + ' prove su ' + ST.nd : 'Serve dentro altri argomenti';
function groupsHTML(q) {
  const k = norm(q || '');
  let out = '';
  for (let n = 1; n <= 10; n++) {
    const rows = TOP.filter(t => t.ch === n && (!k || norm(t.t + ' ' + CHM[n].t + ' ' + t.secs.join(' ')).includes(k)));
    if (!rows.length) continue;
    out += '<section class="grp"><h2>' + chip(n) + '<span>' + CHM[n].t + '</span></h2><ul class="rows">' + rows.map(t => {
      const seen = on('seen', t.id);
      return '<li><a class="row' + (seen ? ' is-seen' : '') + '" href="#a-' + t.id + '"><span class="tk" aria-hidden="true"></span>' +
        '<span class="rt">' + t.t + '<small>' + topicMeta(t) + (seen ? ' · riletto' : '') + '</small></span>' + CHEV + '</a></li>';
    }).join('') + '</ul></section>';
  }
  return out || '<p class="empty">Nessun argomento con questa parola. Prova con un’altra, per esempio «serie», «Hessiana» o «Green».</p>';
}
function viewHome() {
  const n = seenN();
  return '<h1 class="title">Ripasso sereno</h1>' +
    '<p class="lead">Apri quello che vuoi, quando vuoi. Ogni scheda si legge in un paio di minuti e non ti chiede niente in cambio.</p>' +
    '<section class="pick" aria-label="Un argomento scelto per te"><button type="button" class="btn pri big" data-act="pick">Spiegamene uno</button>' +
    '<p class="hint">Ti propongo un argomento tra quelli che non hai ancora riletto, di preferenza i più frequenti nei fogli.' + (n ? ' Ne hai riletti ' + n + ' su ' + TOP.length + '.' : '') + '</p></section>' +
    '<div class="search"><label class="vh" for="find">Cerca un argomento</label><input id="find" type="search" placeholder="Cerca: Hessiana, serie, Green" autocomplete="off"></div>' +
    '<div id="groups">' + groupsHTML('') + '</div>' +
    '<p class="note">I quesiti d’esame sono presi dai ' + ST.nd + ' fogli reali. Le schede, le spiegazioni e le soluzioni sono scritte per questo ripasso: non sono del docente, quindi confrontale con le sue.</p>' + syncLine();
}

/* ---------------------------------------------------------------- Argomenti: una scheda */
const VST = {};                       // risposte date in questa visita ai Vero/Falso (non si salvano: niente voti)
function vfCard(id) {
  const e = VF[id], a = VST[id];
  let fb = '';
  if (a) {
    const ok = a === e.a, word = e.a === 'V' ? 'Vero' : 'Falso';
    fb = '<div class="fb ' + (ok ? 'good' : 'soft') + '"><p class="verdict">' + (ok ? 'Giusto: è ' : 'Non proprio: è ') + word + '.</p>' +
      '<div class="prose">' + (plain(e.r).length > 14 ? '<p>' + e.r + '</p>' : '') + VFW[id] + '</div></div>';
  }
  return '<div class="vq" id="vq-' + id + '"><p class="src">Vero/Falso reale · ' + esc(e.s) + '</p><div class="qt">' + e.q + '</div>' +
    '<div class="vb"><button type="button" class="btn" data-act="vf" data-id="' + id + '" data-a="V">Vero</button><button type="button" class="btn" data-act="vf" data-id="' + id + '" data-a="F">Falso</button></div>' + fb + '</div>';
}
function examLine(t) {
  const { vf, mc, pr } = t.st;
  if (!vf && !mc) return 'Nei ' + ST.nd + ' fogli reali non è mai uscito come quesito a sé: serve dentro altri argomenti, quindi lo trovi nelle altre schede.';
  const parts = [];
  if (vf) parts.push(plural(vf, 'Vero/Falso', 'Vero/Falso'));
  if (mc) parts.push(plural(mc, 'multipla', 'multiple'));
  return 'Nei ' + ST.nd + ' fogli reali: ' + parts.join(' e ') + ', in ' + pr + ' prove diverse.';
}
function viewTopic(id) {
  const t = TM[id];
  if (!t) return viewHome();
  const i = TOP.indexOf(t), prev = TOP[i - 1], next = TOP[i + 1], seen = on('seen', id);
  const mqs = MOD.filter(m => m.top.includes(id));
  const tqs = t.tq.filter(k => TQ[k]);
  let h = '<a class="crumb" href="#argomenti">' + BACK + 'Argomenti</a>' +
    '<p class="meta">' + chip(t.ch) + ' <span>' + (t.secs.length > 1 ? 'Sezioni ' : 'Sezione ') + t.secs.join(', ') + '</span></p>' +
    '<h1 class="tt">' + t.t + '</h1>' +
    '<div class="brief prose">' + t.b + '</div>' +
    '<h2 class="sh">La teoria</h2><div class="prose">' + t.th + '</div>' +
    '<h2 class="sh">In pratica</h2><div class="prose">' + t.pr + '</div>' +
    '<div class="warn"><h2 class="sh">Attenzione</h2><div class="prose">' + t.at + '</div></div>' +
    '<h2 class="sh">Così esce all’esame</h2><p class="meta">' + examLine(t) + '</p>';
  if (t.ex.length) h += t.ex.map(vfCard).join('');
  mqs.forEach(m => {
    h += '<a class="link-card" href="#q-' + m.id + '"><span class="lt">Una multipla vera su questo, svolta passo per passo<small>' + esc(m.tipo) + ' · ' + esc(EXQ[m.id].s) + '</small></span>' + CHEV + '</a>';
  });
  if (tqs.length) {
    h += '<h2 class="sh">Domande di teoria su questo argomento</h2>' + tqs.map(k =>
      '<a class="tql" href="#t-' + k + '"><span class="n">n. ' + k.slice(1) + '</span><span class="qq">' + TQ[k].q + '</span></a>').join('');
  }
  h += '<div class="acts"><button type="button" class="btn ' + (seen ? 'on' : 'pri') + '" data-act="seen" data-id="' + id + '" aria-pressed="' + seen + '">' + CHECK + (seen ? 'Riletto' : 'Segna come riletto') + '</button>' +
    '<button type="button" class="btn" data-act="pick" data-from="' + id + '">Spiegamene un altro</button></div>' +
    '<nav class="pn" aria-label="Altri argomenti">' + (prev ? '<a href="#a-' + prev.id + '">' + BACK + '<span>' + prev.t + '</span></a>' : '<span></span>') +
    (next ? '<a href="#a-' + next.id + '"><span>' + next.t + '</span>' + CHEV + '</a>' : '') + '</nav>' + syncLine();
  return h;
}

/* ---------------------------------------------------------------- Teoria */
const TQOPEN = new Set();
let ONLY = false;
function qRow(id, num, head, body, related) {
  const open = TQOPEN.has(id), k = on('know', id);
  const rel = related && related.length ? '<p class="rel-t"><span>Argomenti collegati:</span>' + related.map(r => '<a class="chip ch' + TM[r].ch + '" href="#a-' + r + '">' + TM[r].t + '</a>').join('') + '</p>' : '';
  return '<li class="tq' + (open ? ' open' : '') + (k ? ' got' : '') + '" id="tq-' + id + '">' +
    '<div class="tqh"><button type="button" class="tick" data-act="know" data-id="' + id + '" aria-pressed="' + k + '" aria-label="' + (k ? 'La so. Tocca per togliere il segno' : 'Segna: la so') + '"><span></span></button>' +
    '<button type="button" class="tqt" data-act="tog" data-id="' + id + '" aria-expanded="' + open + '"><span class="tn">' + num + '</span><span class="tqq">' + head + '</span>' + CHEV + '</button></div>' +
    '<div class="tqb"' + (open ? '' : ' hidden') + '>' + body + rel + '</div></li>';
}
function viewTeoria() {
  const known = TQIDS.filter(k => on('know', k)).length;
  const chs = [...new Set(TQIDS.map(k => TQ[k].ch))].sort((a, b) => a - b);
  let h = '<h1 class="title">Teoria</h1><p class="lead">Le ' + TQIDS.length + ' domande di teoria del corso con la risposta, e in fondo gli altri enunciati del manuale. Apri una domanda e leggi: se la sai, toccala a sinistra, così la ritrovi.</p>' +
    '<div class="tools" role="group" aria-label="Vai al capitolo">' + chs.map(n => '<button type="button" class="chip ch' + n + '" data-act="jump" data-ch="' + n + '">Cap. ' + n + '</button>').join('') + '</div>' +
    '<label class="check"><input type="checkbox" id="only"' + (ONLY ? ' checked' : '') + '>Mostra solo quelle che non so ancora' + (known ? ' (' + (TQIDS.length - known) + ')' : '') + '</label>';
  chs.forEach(n => {
    const ids = TQIDS.filter(k => TQ[k].ch === n && !(ONLY && on('know', k)));
    if (!ids.length) return;
    h += '<section class="grp" id="tch-' + n + '"><h2>' + chip(n) + '<span>' + CHM[n].t + '</span></h2><ul class="tqs">' +
      ids.map(k => qRow(k, k.slice(1), TQ[k].q, '<div class="prose">' + TQ[k].a + '</div>', TQ[k].top)).join('') + '</ul></section>';
  });
  const ex = EXT.filter(e => !(ONLY && on('know', e.id)));
  if (ex.length) {
    h += '<section class="grp" id="tch-x"><h2><span>Altri enunciati del manuale</span></h2><p class="meta" style="margin:-.2rem 0 .6rem">Definizioni e teoremi che nessuna risposta riporta per intero, ma che il corso dà.</p><ul class="tqs">' +
      ex.map(e => qRow(e.id, e.sec, '<p>' + e.t + '</p>', '<div class="prose">' + e.h + '</div>', e.top)).join('') + '</ul></section>';
  }
  return h + syncLine();
}

/* ---------------------------------------------------------------- Modello */
const QOPEN = new Set();
function viewModello() {
  const done = MOD.filter(m => S.mq[m.id]).length;
  let h = '<h1 class="title">Modello</h1><p class="lead">Sette multiple vere, una per ognuno dei capitoli che nelle ultime prove hanno avuto una domanda in ogni foglio: ' + MOD.map(m => m.ch).join(', ') + '.</p>' +
    '<p class="hint" style="margin-top:.7rem">Ho guardato gli ultimi ' + ST.streak + ' appelli (' + ST.nsheets + ' fogli, file A e B) e per ogni capitolo ho scelto il tipo di multipla uscito più spesso. È il più probabile, non una garanzia. Apri una multipla: provi tu, oppure vai dritto allo svolgimento.' + (done ? ' Ne hai aperte ' + done + ' su ' + MOD.length + '.' : '') + '</p>';
  MOD.forEach(m => {
    h += '<a class="mq' + (S.mq[m.id] ? ' tried' : '') + '" href="#q-' + m.id + '"><span class="mn ch' + m.ch + '">' + m.ch + '</span>' +
      '<span class="mt"><b>' + esc(m.tipo) + '</b><small>Uscito in ' + m.st.recq + ' dei ' + ST.nsheets + ' fogli più recenti<br>' + m.st.mc + ' multiple reali di questo tipo in tutto</small></span>' + CHEV + '</a>';
  });
  return h + '<p class="note">Le soluzioni sono scritte per questo ripasso, non sono del docente. Il testo dei quesiti è quello dei fogli veri.</p>' + syncLine();
}
function optsHTML(m, e) {
  const right = Number(e.a), pick = S.mq[m.id] ? S.mq[m.id].a : 0, shown = QOPEN.has(m.id) || pick;
  return '<ul class="opts">' + e.o.map((o, i) => {
    const n = i + 1, cls = shown ? (n === right ? ' right' : n === pick ? ' wrong' : '') : '';
    return '<li><button type="button" class="opt' + cls + '" data-act="opt" data-id="' + m.id + '" data-i="' + n + '"' + (shown ? ' disabled' : '') + '><span class="ol">' + LET[i] + '</span><span class="ot">' + o + '</span></button></li>';
  }).join('') + '</ul>';
}
function solHTML(m, e) {
  const right = Number(e.a);
  let h = '<h2 class="sh">Come lo riconosci</h2><div class="prose">' + m.r + '</div>' +
    '<h2 class="sh">Lo svolgimento, passo per passo</h2><ol class="stp">' + m.s.map(s => {
      const d = s.o && DER[s.o] ? '<details class="orig"><summary>Da dove viene: ' + DER[s.o].t + '</summary><div class="prose">' + DER[s.o].h + '</div></details>' : '';
      return '<li class="step"><h3>' + s.t + '</h3><p class="sl">Cosa fai</p><div class="prose">' + s.fa + '</div>' +
        '<p class="sl">Il conto</p><div class="conto">' + s.conto + '</div>' +
        '<p class="sl">Perché</p><div class="prose">' + s.w + '</div>' + d + '</li>';
    }).join('') + '</ol>' +
    '<h2 class="sh">Le opzioni, una per una</h2><ul class="oa">' + m.o.map((o, i) =>
      '<li' + (i + 1 === right ? ' class="right"' : '') + '><span class="ol">' + LET[i] + '</span><div class="ob"><span class="vt">' + (i + 1 === right ? 'Giusta' : 'Sbagliata') + '</span>' + o + '</div></li>').join('') + '</ul>' +
    '<div class="rec"><h2 class="sh">Da ricordare</h2><div class="prose">' + m.k + '</div></div>';
  if (m.top.length) h += '<h2 class="sh">Gli argomenti dietro questa multipla</h2><div class="topl">' + m.top.map(t => '<a href="#a-' + t + '">' + TM[t].t + '</a>').join('') + '</div>';
  return h;
}
function viewQ(id) {
  const m = QM[id];
  if (!m) return viewModello();
  const e = EXQ[id], i = MOD.indexOf(m), prev = MOD[i - 1], next = MOD[i + 1];
  const pick = S.mq[id] ? S.mq[id].a : 0, shown = QOPEN.has(id) || pick;
  const alt = m.alt && m.alt.length ? ' Nello stesso posto è uscito anche: ' + m.alt.map(a => esc(a[0]) + ' (' + a[1] + ' fogli)').join(', ') + '.' : '';
  let h = '<a class="crumb" href="#modello">' + BACK + 'Modello</a>' +
    '<p class="meta">' + chip(m.ch) + ' <span>' + esc(m.tipo) + ' · uscito in ' + m.st.recq + ' dei ' + ST.nsheets + ' fogli recenti.' + alt + '</span></p>' +
    '<h1 class="tt">' + m.t + '</h1>' +
    '<div class="quest"><p class="src">Esame vero · ' + esc(e.s) + '</p><div class="qt">' + e.q + '</div>' + optsHTML(m, e) +
    (shown ? (pick ? '<div class="fb ' + (pick === Number(e.a) ? 'good' : 'soft') + '" style="margin-top:.9rem"><p class="verdict">' + (pick === Number(e.a) ? 'Giusto.' : 'Non è questa: la giusta è la ' + LET[Number(e.a) - 1] + '.') + ' Qui sotto trovi come arrivarci.</p></div>' : '') :
      '<div class="try"><p class="hint">Se vuoi, prova prima: tocca un’opzione. Altrimenti guarda subito lo svolgimento.</p><button type="button" class="btn" data-act="show" data-id="' + id + '">Mostra lo svolgimento</button></div>') + '</div>';
  if (shown) h += solHTML(m, e);
  h += '<nav class="pn" aria-label="Altre multiple">' + (prev ? '<a href="#q-' + prev.id + '">' + BACK + '<span>Cap. ' + prev.ch + ' · ' + esc(prev.tipo) + '</span></a>' : '<span></span>') +
    (next ? '<a href="#q-' + next.id + '"><span>Cap. ' + next.ch + ' · ' + esc(next.tipo) + '</span>' + CHEV + '</a>' : '') + '</nav>' + syncLine();
  return h;
}
