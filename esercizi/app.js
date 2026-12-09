/* Esercizi di Analisi 2: banca degli esercizi, correzioni, simulazione dello scritto, prove passate, ripasso.
   I testi arrivano dai file data/*.json (formule gia' disegnate in SVG); i progressi restano nel browser e,
   aperta da claude.ai, anche in un documento privato dell'account (capacita' db). */
(function () {
  'use strict';
  const B = BOOT;
  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.from((r || document).querySelectorAll(s));
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const app = $('#app');
  const MANUAL = 'https://claude.ai/artifact/XjNgLLo2xher9ULaa5Td55';                       // indirizzo del manuale di teoria: i paragrafi citati diventano link
  const RULE25 = Object.assign({ righe: B.rules.r25.righe }, B.rules.r25.modi[0]);   // regole della simulazione casuale: quelle stampate dal 2025
  const ptsOf = (k, rule) => (rule || RULE25)[k];
  const num = n => (n < 0 ? '−' + (-n) : String(n));                     // meno tipografico nei punteggi
  const KIND = { vf: 'Vero o falso', mc: 'Risposta multipla', open: 'Domanda aperta' };
  const ICON = {
    left: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>',
    right: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>',
    pen: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20l1.2-4.6L15.6 5a2 2 0 0 1 2.8 0l.6.6a2 2 0 0 1 0 2.8L8.6 18.8z"/><path d="M13.5 7l3.5 3.5"/></svg>',
    clock: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></svg>',
    flag: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 21V4M5 4h11l-2 4 2 4H5"/></svg>'
  };

  /* ---------------------------------------------------------------- indici dei metadati */
  const META = {}, BYCH = {}, PAPER = {};
  B.meta.forEach(m => { META[m.i] = m; (BYCH[m.c] = BYCH[m.c] || []).push(m.i); });
  B.papers.forEach(p => { PAPER[p.id] = p; });
  const ruleOfId = id => { const m = META[id]; return m && m.p && PAPER[m.p] ? PAPER[m.p].r.modi[0] : RULE25; };   // punteggio del foglio da cui viene il quesito
  const sheetDate = p => p.l.replace(', fila ', ' – Fila ');
  const filaOf = p => { const m = p.l.match(/fila (\w+)$/); return m ? 'Fila ' + m[1] : 'Foglio unico'; };
  const dayOf = p => p.l.replace(/, fila \w+$/, '');
  const andList = a => a.length < 2 ? String(a[0]) : a.slice(0, -1).join(', ') + ' e ' + a[a.length - 1];
  const CHS = Object.keys(B.chapters).map(Number).sort((a, b) => a - b);
  const scored = id => META[id] && META[id].k !== 'open';
  const WEIGHT = {};
  CHS.forEach(c => { WEIGHT[c] = 0; });
  // quesiti per appello: le file dello stesso giorno contano come un solo appello
  const DAYS = {};
  B.papers.forEach(p => { const d = p.l.replace(/, fila \w+$/, ''); (DAYS[d] = DAYS[d] || []).push(p); });
  const ND = Object.keys(DAYS).length;
  Object.values(DAYS).forEach(ps => ps.forEach(p => p.q.forEach(id => { WEIGHT[META[id].c] += 1 / ps.length / ND; })));
  const fmt1 = x => x.toFixed(1).replace('.', ',');

  /* ---------------------------------------------------------------- tema */
  const root = document.documentElement;
  const store = {
    get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch (e) { /* nessuna memoria locale */ } },
    del(k) { try { localStorage.removeItem(k); } catch (e) { /* idem */ } }
  };
  const MODES = ['auto', 'light', 'dark'], MNAME = { auto: 'automatico', light: 'chiaro', dark: 'scuro' };
  let mode = store.get('a2-theme');
  if (MODES.indexOf(mode) < 0) mode = 'auto';
  function applyTheme() {
    if (mode === 'auto') root.removeAttribute('data-theme'); else root.setAttribute('data-theme', mode);
    $$('[data-theme-toggle]').forEach(b => b.setAttribute('aria-label', 'Tema ' + MNAME[mode] + ': tocca per cambiarlo'));
  }
  $$('[data-theme-toggle]').forEach(b => b.addEventListener('click', () => {
    mode = MODES[(MODES.indexOf(mode) + 1) % 3]; store.set('a2-theme', mode); applyTheme();
  }));
  applyTheme();

  /* ---------------------------------------------------------------- stato e salvataggio */
  const KEY = 'a2-esercizi-v1';
  const DEF = () => ({ v: 1, upd: 0, att: {}, flag: {}, sims: [], open: {}, last: '', st: {} });
  let S = DEF();
  try { const r = store.get(KEY); if (r) S = Object.assign(DEF(), JSON.parse(r)); } catch (e) { S = DEF(); }
  function persist() { store.set(KEY, JSON.stringify(S)); }
  function save() { S.upd = Date.now(); persist(); cloudSchedule(); paintCounts(); }
  const status = id => { const a = S.att[id]; return !a ? '' : a.r === 1 ? 'ok' : a.r === 0 ? 'ko' : 'seen'; };
  function record(id, ok, ans) {
    const a = S.att[id] || { n: 0, ok: 0 };
    a.n += 1; if (ok) a.ok += 1; a.r = ok ? 1 : 0; a.t = Date.now(); a.a = ans;
    S.att[id] = a;
  }
  function markSeen(id) { if (!S.att[id]) S.att[id] = { n: 0, ok: 0, r: -1, t: Date.now() }; }
  const reviewIds = () => B.meta.filter(m => (S.att[m.i] && S.att[m.i].r === 0) || S.flag[m.i]).map(m => m.i);
  function paintCounts() {
    const n = reviewIds().length;
    $$('[data-review-count]').forEach(e => { e.textContent = n ? String(n) : ''; });
  }

  /* due copie (questo browser e l'account) si fondono: per ogni esercizio vince il tentativo piu' recente */
  function merge(a, b) {
    const out = DEF();
    out.upd = Math.max(a.upd || 0, b.upd || 0);
    out.att = Object.assign({}, a.att);
    Object.keys(b.att || {}).forEach(k => { if (!out.att[k] || (b.att[k].t || 0) > (out.att[k].t || 0)) out.att[k] = b.att[k]; });
    const newer = (b.upd || 0) > (a.upd || 0) ? b : a;
    out.flag = Object.assign({}, newer.flag || {});
    out.open = Object.assign({}, a.open || {}, b.open || {}, newer.open || {});
    const seen = {};
    out.sims = (a.sims || []).concat(b.sims || []).filter(s => !seen[s.t] && (seen[s.t] = 1)).sort((x, y) => x.t - y.t).slice(-200);
    out.st = Object.assign({}, a.st || {}, b.st || {});                     // casi studiati: l'unione delle due copie
    out.last = newer.last || '';
    return out;
  }
  const CLOUD = { db: null, path: '', st: 'connecting', busy: false, again: false, timer: 0 };
  const withTimeout = (p, ms) => Promise.race([p, new Promise((_, rej) => setTimeout(() => rej(new Error('timeout')), ms || 10000))]);
  async function cloudInit() {
    if (!window.claude || typeof window.claude.use !== 'function') { CLOUD.st = 'local'; paintSync(); return; }
    try {
      const [db, user] = await Promise.all([window.claude.use('db'), window.claude.use('user')]);
      const uid = db && user ? await user.id() : null;
      if (!db || !uid) { CLOUD.st = 'local'; paintSync(); return; }
      CLOUD.db = db; CLOUD.path = 'data/users/' + uid + '/esercizi';
      const snap = await withTimeout(db.doc(CLOUD.path).get());
      const remote = snap.exists ? JSON.parse(snap.data().json || 'null') : null;
      if (remote) {
        const before = JSON.stringify(S);
        S = merge(S, remote); persist();
        if (JSON.stringify(S) !== before) { paintCounts(); route(); }
      }
      CLOUD.st = 'cloud'; await cloudPush();
    } catch (e) { CLOUD.st = 'error'; }
    paintSync();
  }
  function cloudSchedule() { if (!CLOUD.db) return; clearTimeout(CLOUD.timer); CLOUD.timer = setTimeout(cloudPush, 2000); }
  async function cloudPush() {
    if (!CLOUD.db) return;
    if (CLOUD.busy) { CLOUD.again = true; return; }
    CLOUD.busy = true; CLOUD.st = 'saving'; paintSync();
    try { await withTimeout(CLOUD.db.doc(CLOUD.path).set({ json: JSON.stringify(S), updatedAt: S.upd || Date.now(), v: 1 })); CLOUD.st = 'cloud'; CLOUD.at = Date.now(); }
    catch (e) { CLOUD.st = 'error'; }
    CLOUD.busy = false; paintSync();
    if (CLOUD.again) { CLOUD.again = false; cloudSchedule(); }
  }
  function paintSync() {
    const L = {
      connecting: ['', 'Collegamento all’account…'], saving: ['', 'Salvataggio…'],
      cloud: ['ok', 'Salvato nel tuo account'], local: ['', 'Salvato in questo browser'],
      error: ['err', 'Salvataggio nell’account non riuscito: i progressi restano nel browser']
    }[CLOUD.st];
    $$('[data-sync]').forEach(e => { e.className = 'sync ' + L[0]; e.innerHTML = '<i></i><span>' + esc(L[1]) + '</span>'; e.title = L[1]; });
  }

  /* ---------------------------------------------------------------- dati: teoria e capitoli */
  const TOK = B.tok;
  const expand = s => s.replace(/[~[\]{}|]/g, c => TOK[c]);
  const mathSpan = m => m[0] === 'd' ? '<span class="mxd">' + expand(m[1]) + '</span>'
    : '<span class="mx" style="vertical-align:' + m[1] + '">' + expand(m[2]) + '</span>';
  function fill(x, table, cache) {
    if (typeof x === 'string') return x.replace(/<!--m(\d+)-->/g, (_, i) => cache[i] || (cache[i] = mathSpan(table[i])));
    if (Array.isArray(x)) return x.map(v => fill(v, table, cache));
    if (x && typeof x === 'object') { const o = {}; Object.keys(x).forEach(k => { o[k] = fill(x[k], table, cache); }); return o; }
    return x;
  }
  async function getJSON(path, onBytes) {
    const r = await fetch(path);
    if (!r.ok) throw new Error(path + ': ' + r.status);
    if (!r.body || !r.body.getReader || !onBytes) return r.json();
    const rd = r.body.getReader(); const parts = []; let n = 0;
    for (;;) { const { done, value } = await rd.read(); if (done) break; parts.push(value); n += value.length; onBytes(n); }
    const buf = new Uint8Array(n); let o = 0; parts.forEach(p => { buf.set(p, o); o += p.length; });
    return JSON.parse(new TextDecoder().decode(buf));
  }
  const DATA = { ch: {}, th: null, ex: {}, pt: {} };
  let bytes = 0;
  function loadTheory() {
    if (!DATA.th) DATA.th = getJSON('data/teoria.json').then(d => fill(d.x, d.m, {})).catch(e => { DATA.th = null; throw e; });
    return DATA.th;
  }
  function loadChapter(c) {
    if (!DATA.ch[c]) {
      DATA.ch[c] = getJSON('data/c' + String(c).padStart(2, '0') + '.json', n => { bytes += n; paintLoading(); })
        .then(d => { const cache = {}; d.x.forEach(e => { DATA.ex[e.id] = fill(e, d.m, cache); }); Object.assign(DATA.pt, fill(d.p || {}, d.m, cache)); return true; })
        .catch(e => { DATA.ch[c] = null; throw e; });
    }
    return DATA.ch[c];
  }
  async function need(ids) {
    const chs = Array.from(new Set(ids.map(id => META[id].c)));
    bytes = 0;
    await Promise.all(chs.map(loadChapter));
    DATA.thv = await loadTheory();
    return DATA.thv;
  }
  function paintLoading() { const e = $('[data-bytes]'); if (e) e.textContent = Math.round(bytes / 1024) + ' KB'; }
  function loadingHTML(what) { return '<div class="loading" role="status"><p>' + esc(what) + ' <span class="muted" data-bytes></span></p></div>'; }
  function errorHTML(retry) {
    return '<div class="err"><p><b>Non riesco a caricare gli esercizi.</b> I testi sono in file separati dalla pagina: controlla la connessione e riprova. Se hai aperto il file dal computer, avvia un server nella cartella (ad esempio <code>python3 -m http.server</code>).</p><button class="btn" data-act="retry" data-to="' + esc(retry) + '">Riprova</button></div>';
  }
  async function withData(ids, what, render) {
    const token = ++NAV;
    app.innerHTML = loadingHTML(what);
    try { await need(ids); } catch (e) { if (token === NAV) app.innerHTML = errorHTML(location.hash); return; }
    if (token === NAV) render();
  }

  /* ---------------------------------------------------------------- router */
  let NAV = 0;
  let CTX = null;                         // { ids, label, back } per Precedente / Successivo
  const F = { src: 'all', k: 'all', st: 'all' };
  function setTab(t) { $$('.tabs a').forEach(a => { if (a.dataset.tab === t) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); }); }
  function route() {
    const h = decodeURIComponent(location.hash.slice(1));
    clearInterval(TICK);
    let m;
    if ((m = h.match(/^es-([\w-]+)$/)) && META[m[1]]) { setTab(''); return viewExercise(m[1]); }
    if ((m = h.match(/^capitolo-(\d+)$/)) && B.chapters[m[1]]) { setTab('home'); return viewChapter(+m[1]); }
    if (h === 'simulazione') { setTab(EXAM && EXAM.paper ? 'prove' : 'sim'); return viewSim(); }
    if (h === 'studia') { setTab('studia'); return viewStudia(); }
    if ((m = h.match(/^punto-(\d+\.\d+)$/)) && hasPt(m[1])) { setTab('studia'); return viewPunto(m[1]); }
    if (h === 'prove') { setTab('prove'); return viewPapers(); }
    if ((m = h.match(/^prova-([\w-]+)$/)) && PAPER[m[1]]) { setTab('prove'); return viewPaper(m[1]); }
    if (h === 'rivedere') { setTab('rivedere'); return viewReview(); }
    setTab('home'); viewHome();
  }
  function go(hash) { if (location.hash === hash) route(); else location.hash = hash; }
  window.addEventListener('hashchange', () => { route(); window.scrollTo(0, 0); });

  /* ---------------------------------------------------------------- pezzi comuni */
  const srcShort = m => m.p ? PAPER[m.p].l.replace(/^Esempio /, 'esempio ').replace(' 2025', ' 2025').replace(', fila ', ' · fila ') + ', n. ' + m.n : 'Esercizio nuovo';
  function cellsHTML(ids) {
    return '<div class="cells" aria-hidden="true">' + ids.map(id => {
      const m = META[id], st = status(id);
      return '<a tabindex="-1" class="cell' + (m.p ? ' r' : '') + (m.k === 'open' ? ' open' : '') + (st ? ' ' + st : '') + '" href="#es-' + id + '" title="' + esc(m.s + ' · ' + m.t + ' · ' + srcShort(m)) + '"></a>';
    }).join('') + '</div>';
  }
  function chStats(c) {
    const ids = BYCH[c] || [];
    let ok = 0, tried = 0;
    ids.forEach(id => { const s = status(id); if (s === 'ok') ok++; if (s === 'ok' || s === 'ko') tried++; });
    return { n: ids.length, ok, tried, real: ids.filter(id => META[id].p).length };
  }
  function exRow(id, extra) {
    const m = META[id], st = status(id);
    return '<li><a class="ex-row ' + st + '" href="#es-' + id + '" data-ctx="' + (extra || '') + '"><span class="st" aria-label="' + ({ ok: 'giusto', ko: 'sbagliato', seen: 'visto' }[st] || 'da fare') + '"></span>'
      + '<span class="tt">' + esc(m.t) + (S.flag[id] ? ' <span class="tag flag">da rivedere</span>' : '') + '</span>'
      + '<span class="src">' + esc(m.s + ' · ' + srcShort(m)) + '</span>'
      + '<span class="tag' + (m.p ? ' real' : '') + '">' + (m.k === 'vf' ? 'V/F' : m.k === 'mc' ? 'Multipla' : 'Aperta') + '</span></a></li>';
  }
  function nextTodo(ids) { return ids.find(id => !S.att[id]) || ids.find(id => status(id) === 'ko') || ids[0]; }

  /* ---------------------------------------------------------------- percorsi di studio: un punto = una sezione */
  const PT = B.pt || {};
  const LV = ['', 'Base', 'Standard', 'Impegnativo'];
  const secSort = (a, b) => { const x = a.split('.').map(Number), y = b.split('.').map(Number); return x[0] - y[0] || x[1] - y[1]; };
  const SECS = Object.keys(B.st).sort(secSort);
  const chOf = s => +s.split('.')[0];
  const hasPt = s => !!PT[s];
  const casesOf = s => (PT[s] && PT[s].c) || [];                         // [[id, gemelli...], ...] nell'ordine di studio
  const idsOfPt = s => casesOf(s).reduce((a, g) => a.concat(g), []);
  const daysOf = ids => new Set(ids.map(id => dayOf(PAPER[META[id].p]))).size;
  const NDAYS = new Set(B.papers.map(dayOf)).size;
  const studied = id => !!(S.st && S.st[id]);
  let PMODE = store.get('a2-pt-mode') === 'ripasso' ? 'ripasso' : 'studio';
  const secTitle = s => esc(B.st[s] || '');
  const plural = (n, one, many) => n + ' ' + (n === 1 ? one : many);

  function viewStudia() {
    NAV++;
    let h = '<h1>Studia per punto</h1><p class="lead">Ogni punto del corso ha un percorso con i quesiti reali usciti negli scritti, raggruppati per caso e risolti passo per passo, con il perché di ogni passo. Prima leggi in modalità Studio, poi rifai gli stessi quesiti in modalità Ripasso.</p>';
    CHS.forEach(c => {
      h += '<section class="sec-block"><h2 class="sec-h"><span class="sn">' + c + '</span><span>' + esc(B.chapters[c]) + '</span><small class="sec-w">in media ' + fmt1(WEIGHT[c]) + ' quesiti per appello</small></h2><ul class="pt-list">';
      SECS.filter(s => chOf(s) === c && hasPt(s)).forEach(s => {
        const cs = casesOf(s), ids = idsOfPt(s), done = cs.filter(g => studied(g[0])).length;
        h += '<li><a class="pt-row" href="#punto-' + s + '"><span class="sn">' + s + '</span><span class="tt">' + secTitle(s) + '</span>'
          + '<span class="src">' + (cs.length ? plural(cs.length, 'caso', 'casi') + ' · ' + plural(ids.length, 'quesito reale', 'quesiti reali') + ' · in ' + daysOf(ids) + ' appelli' : 'mai chiesto da solo: serve dentro altri quesiti') + '</span>'
          + (cs.length ? '<span class="bar" aria-hidden="true"><i style="width:' + Math.round(100 * done / cs.length) + '%"></i></span><span class="fr">' + done + '/' + cs.length + '</span>' : '') + '</a></li>';
      });
      h += '</ul></section>';
    });
    app.innerHTML = h;
  }

  function viewPunto(sec) {
    NAV++;
    const ids = idsOfPt(sec);
    withData(ids.length ? ids : [BYCH[chOf(sec)][0]], 'Carico il capitolo ' + chOf(sec) + '…', () => renderPunto(sec));
  }
  function caseAnswers(e, id, ripasso) {
    const opts = e.k === 'vf' ? [['V', 'Vero', 'V'], ['F', 'Falso', 'F']] : e.o.map((o, i) => [String(i + 1), o, OPTN[i]]);
    return '<div class="answers' + (e.k === 'vf' ? ' vf' : '') + (ripasso ? '' : ' done') + '" role="group" aria-label="Risposta">' + opts.map(([v, label, mark]) =>
      '<button type="button" class="opt' + (!ripasso && String(e.a) === v ? ' right' : '') + '" data-ans="' + v + '" data-q="' + id + '"' + (ripasso ? '' : ' disabled') + '><span class="on">' + mark + '</span><span>' + label + '</span></button>').join('') + '</div>';
  }
  function caseSolution(e, id, tw) {
    const sd = e.sd;
    let h = e.idea ? '<p class="idea"><b>Come si imposta.</b>' + e.idea + '</p>' : '';
    h += '<ol class="steps">' + e.st.map((s, i) => '<li>' + s + (sd.n[i] ? '<p class="why"><b>Perché.</b> ' + sd.n[i] + '</p>' : '') + '</li>').join('') + '</ol>'
      + '<p class="res">' + e.res + '</p>'
      + '<div class="remember"><b>Da ricordare</b><p>' + sd.r + '</p></div>'
      + (e.trap ? '<p class="trap"><b>Errore tipico.</b>' + e.trap + '</p>' : '');
    if (tw.length) h += '<p class="twins"><b>Stesso tipo, altri dati:</b> ' + tw.map(t => '<a href="#es-' + t + '" data-ptctx="' + META[id].s + '">' + esc(srcShort(META[t])) + '</a>').join(', ') + '. Il metodo è identico: provali.</p>';
    if (e.th.length) h += '<details class="case-th"><summary>Teoria usata in questo caso (' + e.th.length + ')</summary>' + thItems(e.th, TH()) + '</details>';
    return h;
  }
  function caseHTML(g, i) {
    const id = g[0], e = DATA.ex[id], m = META[id], sd = e.sd, tw = g.slice(1), ripasso = PMODE === 'ripasso', done = studied(id);
    const pl = ruleOfId(id)[m.k];
    return '<article class="case' + (done ? ' fatto' : '') + '" id="caso-' + id + '" data-case="' + id + '"><header class="case-h"><span class="cn">' + (i + 1) + '</span><div><h2>' + sd.t + '</h2>'
      + '<p class="case-meta"><span class="lv lv' + sd.l + '">' + LV[sd.l] + '</span><span>' + KIND[m.k] + (pl ? ' · +' + pl[0] + ' / ' + num(pl[1]) : '') + '</span><span>' + esc(srcShort(m)) + '</span>'
      + (tw.length ? '<span>' + plural(tw.length + 1, 'quesito', 'quesiti') + ' di questo tipo</span>' : '') + '</p></div>'
      + '<label class="tick"><input type="checkbox" data-studied="' + id + '"' + (done ? ' checked' : '') + '><span>Fatto</span></label></header>'
      + '<p class="quando"><b>Come lo riconosci.</b> ' + sd.q + '</p>'
      + '<div class="q">' + e.q + '</div>' + caseAnswers(e, id, ripasso) + '<div data-verdict></div>'
      + '<div class="case-sol"' + (ripasso ? ' hidden' : '') + '>' + caseSolution(e, id, tw) + '</div>'
      + '<div class="row-btns case-act">' + (ripasso ? '<button class="btn" type="button" data-act="pt-show">Mostra la soluzione</button>' : '')
      + '<a class="btn quiet" href="#es-' + id + '" data-ptctx="' + m.s + '">' + (ripasso ? 'Aprilo come all’esame' : 'Provalo come all’esame') + '</a></div></article>';
  }
  function renderPunto(sec) {
    const c = chOf(sec), cases = casesOf(sec), ids = idsOfPt(sec), th = TH(), pt = DATA.pt[sec] || { b: '' };
    const list = SECS.filter(hasPt), pos = list.indexOf(sec), prev = list[pos - 1], next = list[pos + 1];
    const done = cases.filter(g => studied(g[0])).length;
    const fresh = B.meta.filter(m => m.s === sec && !m.p).length;
    let h = '<nav class="crumbs"><a href="#studia">Studia</a><span>/</span><a href="#capitolo-' + c + '">Capitolo ' + c + '</a><span>/</span><span>' + sec + '</span></nav>'
      + '<header class="ch-head pt-head"><span class="num">' + sec + '</span><div><h1>' + secTitle(sec) + '</h1><p>'
      + (cases.length ? plural(ids.length, 'quesito reale', 'quesiti reali') + ' in ' + plural(cases.length, 'caso', 'casi') + ', usciti in ' + daysOf(ids) + ' appelli su ' + NDAYS + ' · ' + done + ' fatti' : 'Nei fogli d’esame questo punto non è mai stato chiesto da solo: serve dentro altri quesiti, elencati sotto.') + '</p>'
      + (cases.length ? '<div class="pt-mode"><div class="seg" role="group" aria-label="Modo di lettura"><button type="button" data-pmode="studio" aria-pressed="' + (PMODE === 'studio') + '">Studio</button><button type="button" data-pmode="ripasso" aria-pressed="' + (PMODE === 'ripasso') + '">Ripasso</button></div>'
        + '<p class="muted small">' + (PMODE === 'studio' ? 'Soluzioni aperte, con il perché di ogni passo.' : 'Rispondi tu: la soluzione si apre dopo la risposta.') + '</p></div>' : '') + '</div></header>'
      + '<section class="pt-brief"><h2>In breve</h2><p>' + pt.b + '</p></section>';
    const keys = Object.keys(th).filter(k => th[k].s === sec);
    if (keys.length) h += '<details class="pt-theory"><summary>Teoria di questo punto <small>' + plural(keys.length, 'enunciato', 'enunciati') + '</small></summary>' + thItems(keys, th) + '</details>';
    if (cases.length) {
      h += '<nav class="pt-map" aria-label="I casi"><h2>I casi</h2><ol>' + cases.map((g, i) => {
        const sd = DATA.ex[g[0]].sd;
        return '<li class="' + (studied(g[0]) ? 'fatto' : '') + '"><a href="#" data-goto="caso-' + g[0] + '"><span class="cn">' + (i + 1) + '</span><span class="mt">' + sd.t + '</span><span class="lv lv' + sd.l + '">' + LV[sd.l] + '</span><span class="mc">' + g.length + '×</span></a></li>';
      }).join('') + '</ol><p class="muted small">Il numero a destra dice quante volte il caso è uscito negli scritti. In ordine dal più semplice al più impegnativo.</p></nav>';
      h += cases.map(caseHTML).join('');
      h += '<section class="pt-recap" id="riepilogo"><h2>Da ricordare in un minuto</h2><ul>' + cases.map(g => { const e = DATA.ex[g[0]]; return '<li><b>' + e.sd.t + '.</b> ' + e.sd.r + '</li>'; }).join('') + '</ul></section>';
    } else {
      const u = (PT[sec].u || []);
      h += '<section class="pt-use"><h2>Dove serve negli scritti</h2>' + (u.length ? '<ul class="ex-list">' + u.map(id => exRow(id, '')).join('') + '</ul>' : '<p class="empty">Non compare nemmeno dentro altri quesiti reali: è una premessa del corso.</p>') + '</section>';
    }
    h += '<p class="pt-more">' + (fresh ? plural(fresh, 'esercizio nuovo', 'esercizi nuovi') + ' su questo punto, scritti per allenarsi oltre gli scritti veri: <a href="#capitolo-' + c + '">nel capitolo ' + c + '</a>.' : '') + '</p>'
      + '<div class="ex-foot">' + (prev ? '<a class="btn" href="#punto-' + prev + '">' + ICON.left + '<span>' + prev + ' ' + secTitle(prev) + '</span></a>' : '<span></span>') + (next ? '<a class="btn" href="#punto-' + next + '"><span>' + next + ' ' + secTitle(next) + '</span>' + ICON.right + '</a>' : '<a class="btn" href="#studia">Tutti i punti</a>') + '</div>';
    app.innerHTML = h;
    CTX = { ids, label: 'Punto ' + sec, back: '#punto-' + sec };
    markOverflow();
  }
  function casePick(cs, v) {
    const id = cs.dataset.case, e = DATA.ex[id];
    if (cs.classList.contains('done')) return;
    cs.classList.add('done');
    const ok = String(v) === String(e.a), p = ruleOfId(id)[e.k];
    $$('.opt', cs).forEach(b => {
      b.disabled = true;
      if (b.dataset.ans === String(v)) b.classList.add('pick');
      if (b.dataset.ans === String(e.a)) b.classList.add('right'); else if (b.dataset.ans === String(v)) b.classList.add('wrong');
    });
    $('[data-verdict]', cs).innerHTML = '<div class="verdict ' + (ok ? 'ok' : 'ko') + '" role="status">' + (ok ? 'Giusto' : 'Sbagliato') + ' <span>' + (ok ? '+' + p[0] : num(p[1])) + ' punt' + (Math.abs(ok ? p[0] : p[1]) === 1 ? 'o' : 'i') + ' nello scritto · risposta corretta: ' + (e.k === 'vf' ? (e.a === 'V' ? 'Vero' : 'Falso') : e.a) + '</span></div>';
    record(id, ok, v); save();
    $('.case-sol', cs).hidden = false;
    const b = $('[data-act="pt-show"]', cs); if (b) b.hidden = true;
    markOverflow();
  }

  /* ---------------------------------------------------------------- home */
  function viewHome() {
    NAV++;
    const all = B.meta.length, real = B.meta.filter(m => m.p).length;
    const answered = B.meta.filter(m => { const s = status(m.i); return s === 'ok' || s === 'ko'; });
    const right = answered.filter(m => status(m.i) === 'ok').length;
    const best = bestSim(S.sims);
    const allIds = CHS.reduce((a, c) => a.concat(BYCH[c] || []), []);
    const todo = nextTodo(allIds.filter(scored));
    const last = S.last && META[S.last] ? S.last : null;
    let h = '<div class="home-head"><div><h1>Esercizi di Analisi 2</h1>'
      + '<p class="lead">' + all + ' esercizi nel formato dello scritto: i ' + real + ' quesiti di ' + paperGroups().length + ' appelli reali, dal 2023 al 2026, e ' + (all - real) + ' nuovi dello stesso tipo. Ognuno ha la correzione passo per passo e, a fianco, gli enunciati che usa.</p>'
      + '<div class="row-btns"><a class="btn primary" href="#studia">Studia per punto</a><a class="btn" href="#simulazione">Simula uno scritto</a><a class="btn" href="#prove">Svolgi un appello reale</a>'
      + (last ? '<a class="btn" href="#es-' + last + '">Riprendi da ' + esc(META[last].s) + '</a>' : '<a class="btn" href="#es-' + todo + '">Inizia dal primo esercizio</a>') + '</div></div>'
      + '<div class="tally"><div><b>' + answered.length + '</b><span>svolti su ' + all + '</span></div>'
      + '<div><b>' + (answered.length ? Math.round(100 * right / answered.length) + '%' : '–') + '</b><span>giusti</span></div>'
      + '<div><b>' + (best ? num(best.s) + '/' + best.m : '–') + '</b><span>miglior simulazione</span></div></div></div>';
    h += '<section class="bank" aria-labelledby="bank-h"><div class="bank-head"><h2 id="bank-h">La banca degli esercizi</h2>'
      + '<ul class="legend"><li><span class="cell"></span>da fare</li><li><span class="cell ok"></span>giusto</li><li><span class="cell ko"></span>sbagliato</li><li><span class="cell seen"></span>correzione vista</li><li><span class="cell r"></span>dagli appelli reali</li><li><span class="cell open"></span>domanda aperta</li></ul></div>';
    CHS.forEach(c => {
      const st = chStats(c);
      h += '<div class="bank-row"><a class="lab" href="#capitolo-' + c + '"><span class="ln">' + c + '</span><span class="lt">' + esc(B.chapters[c]) + '</span><span class="lc">' + st.ok + '/' + st.n + '</span></a>'
        + cellsHTML(BYCH[c] || []) + '<span class="w">' + st.real + ' dagli appelli · in media ' + fmt1(WEIGHT[c]) + ' quesiti per appello</span></div>';
    });
    h += '</section><div class="home-cols"><section><h2>Ultime simulazioni</h2>' + simTable(S.sims.slice(-6).reverse(), true) + '</section>'
      + '<section><h2>Come usarlo</h2><div class="rules"><p><b>Studia per punto.</b> Ogni punto del corso ha un percorso con i quesiti reali usciti negli scritti, risolti passo per passo con il perché di ogni passo. In modalità Ripasso li rifai tu.</p><p><b>Per capitolo.</b> Apri un capitolo, rispondi, poi leggi la correzione: ogni passo cita l’enunciato che usa, numerato nella colonna della teoria.</p>'
      + '<p><b>Simulazione.</b> 13 quesiti come nello scritto vero (6 Vero/Falso, 7 multiple), con timer e punteggio +2/−1, +3/−1. Puoi aggiungere la domanda di teoria del formato 2026.</p>'
      + '<p><b>Appelli reali.</b> I ' + B.papers.length + ' fogli degli appelli dal 2023 al 2026, da svolgere esattamente come all’esame: stesso ordine, stesso punteggio e stessa soglia del foglio, con la modalità a scelta per luglio 2026.</p>'
      + '<p><b>Da rivedere.</b> Raccoglie gli esercizi sbagliati e quelli che segni.</p></div></section></div>';
    app.innerHTML = h;
  }
  function simTable(list, compact) {
    if (!list.length) return '<p class="empty">Nessuna simulazione ancora. La prima ti dice da dove partire.</p>';
    return '<div class="tw"><table class="t"><thead><tr><th>Data</th><th>Prova</th><th class="n">Punti</th>' + (compact ? '' : '<th class="n">V/F</th><th class="n">Multiple</th><th class="n">Tempo</th>') + '<th>Esito</th></tr></thead><tbody>'
      + list.map(s => '<tr><td>' + new Date(s.t).toLocaleDateString('it-IT', { day: 'numeric', month: 'short' }) + '</td><td>' + esc(s.p && PAPER[s.p] ? PAPER[s.p].l + (s.mo ? ', ' + s.mo.toLowerCase() : '') : 'Scritto casuale') + '</td><td class="n">' + num(s.s) + '/' + s.m + '</td>'
        + (compact ? '' : '<td class="n">' + s.vf[0] + '/' + (s.vf[0] + s.vf[1] + s.vf[2]) + '</td><td class="n">' + s.mc[0] + '/' + (s.mc[0] + s.mc[1] + s.mc[2]) + '</td><td class="n">' + Math.round(s.d / 60) + ' min</td>')
        + '<td class="' + (s.s >= (s.g || 16) ? 'pass' : 'fail') + '">' + (s.s >= (s.g || 16) ? 'Superato' : 'Sotto soglia') + '</td></tr>').join('') + '</tbody></table></div>';
  }

  /* ---------------------------------------------------------------- capitolo */
  function chapterIds(c) {
    return (BYCH[c] || []).filter(id => {
      const m = META[id], st = status(id);
      if (F.src === 'real' && !m.p) return false;
      if (F.src === 'new' && m.p) return false;
      if (F.k !== 'all' && m.k !== F.k) return false;
      if (F.st === 'todo' && (st === 'ok' || st === 'ko')) return false;
      if (F.st === 'ko' && st !== 'ko') return false;
      return true;
    });
  }
  function seg(name, opts) {
    return '<div class="seg" role="group" aria-label="' + esc(opts.label) + '">' + opts.items.map(([v, l]) => '<button type="button" data-filter="' + name + '" data-v="' + v + '" aria-pressed="' + (F[name] === v) + '">' + l + '</button>').join('') + '</div>';
  }
  function viewChapter(c) {
    NAV++;
    const st = chStats(c), ids = chapterIds(c);
    let h = '<nav class="crumbs"><a href="#">Capitoli</a><span>/</span><span>Capitolo ' + c + '</span></nav>'
      + '<header class="ch-head"><span class="num">' + c + '</span><div><h1>' + esc(B.chapters[c]) + '</h1>'
      + '<p>' + st.n + ' esercizi, di cui ' + st.real + ' dagli appelli reali · ' + st.ok + ' giusti, ' + (st.tried - st.ok) + ' sbagliati · in media ' + fmt1(WEIGHT[c]) + ' quesiti per appello</p>'
      + cellsHTML(BYCH[c] || []) + '<div class="row-btns">' + (ids.length ? '<a class="btn primary" href="#es-' + nextTodo(ids) + '" data-ctx="list">Esercitati' + (F.src + F.k + F.st !== 'allallall' ? ' sui filtrati' : '') + '</a>' : '') + '</div></div></header>'
      + '<div class="filters">' + seg('src', { label: 'Provenienza', items: [['all', 'Tutti'], ['real', 'Appelli reali'], ['new', 'Nuovi']] })
      + seg('k', { label: 'Tipo', items: [['all', 'Tutti i tipi'], ['vf', 'Vero/Falso'], ['mc', 'Multipla'], ['open', 'Aperte']] })
      + seg('st', { label: 'Stato', items: [['all', 'Tutti'], ['todo', 'Da fare'], ['ko', 'Sbagliati']] }) + '</div>';
    if (!ids.length) h += '<p class="empty">Nessun esercizio con questi filtri. Togline uno per vedere il resto del capitolo.</p>';
    const secs = Array.from(new Set(ids.map(id => META[id].s)));
    secs.forEach(s => {
      const cs = casesOf(s), dn = cs.filter(g => studied(g[0])).length;
      h += '<section class="sec-block"><h2 class="sec-h"><span class="sn">' + s + '</span><span>' + esc(B.st[s] || '') + '</span>'
        + (hasPt(s) ? '<a class="sec-go" href="#punto-' + s + '">Studia questo punto' + (cs.length ? '<small>' + dn + '/' + cs.length + '</small>' : '') + '</a>' : '') + '</h2><ul class="ex-list">'
        + ids.filter(id => META[id].s === s).map(id => exRow(id, 'list')).join('') + '</ul></section>';
    });
    app.innerHTML = h;
    CTX = { ids, label: 'Capitolo ' + c, back: '#capitolo-' + c };
  }

  /* ---------------------------------------------------------------- esercizio */
  const OPTN = ['1', '2', '3', '4', '5'];
  function answersHTML(e, name) {
    if (e.k === 'vf') return '<div class="answers vf" role="group" aria-label="Risposta">' + [['V', 'Vero'], ['F', 'Falso']].map(([v, l]) => '<button type="button" class="opt" data-ans="' + v + '" data-q="' + name + '"><span class="on">' + v + '</span><span>' + l + '</span></button>').join('') + '</div>';
    if (e.k === 'mc') return '<div class="answers" role="group" aria-label="Risposta">' + e.o.map((o, i) => '<button type="button" class="opt" data-ans="' + (i + 1) + '" data-q="' + name + '"><span class="on">' + OPTN[i] + '</span><span>' + o + '</span></button>').join('') + '</div>';
    return '';
  }
  function corrHTML(e, partial) {
    let h = '<section class="corr" aria-label="Correzione"><h2>' + ICON.pen + 'Correzione</h2>';
    if (e.k === 'open') {
      h += '<div class="model">' + e.a + '</div><h3 style="margin-top:1.2rem">Autovalutazione: la tua risposta contiene…</h3><ul class="checks">'
        + e.kc.map((c, i) => '<li><label><input type="checkbox" data-check="' + i + '"' + ((S.open[e.id] || []).indexOf(i) >= 0 ? ' checked' : '') + '><span>' + c + '</span></label></li>').join('') + '</ul>';
      return h + '</section>';
    }
    if (e.idea) h += '<p class="idea"><b>Come si imposta.</b>' + e.idea + '</p>';
    h += '<ol class="steps' + (partial ? ' hidden-rest' : '') + '">' + e.st.map((s, i) => '<li' + (i ? ' class="later"' : '') + '>' + s + '</li>').join('') + '</ol>';
    if (partial) h += '<div class="row-btns" data-more><button class="btn" type="button" data-act="more">Passo successivo</button><button class="btn quiet" type="button" data-act="solve">Tutta la correzione</button></div>';
    h += '<div data-tail' + (partial ? ' hidden' : '') + '><p class="res">' + e.res + '</p>' + (e.trap ? '<p class="trap"><b>Errore tipico.</b>' + e.trap + '</p>' : '') + '</div>';
    return h + '</section>';
  }
  function thItems(keys, th) {
    return '<ol class="th-list">' + keys.map((k, i) => {
      const t = th[k], sec = MANUAL ? '<a href="' + MANUAL + '#s-' + t.s.replace('.', '-') + '" target="_blank" rel="noopener">§' + t.s + '</a>' : '<a>§' + t.s + '</a>';
      return '<li data-t="' + k + '"><div class="th-h"><b>' + (i + 1) + '</b><span>' + esc(t.n) + '</span>' + sec + '</div><div class="th-body">' + t.h + '</div></li>';
    }).join('') + '</ol>';
  }
  function theoryHTML(e, th) {
    if (!e.th.length) return '<h2>Teoria usata</h2><p class="side-note">Questo esercizio usa solo calcoli diretti.</p>';
    return '<h2>Teoria usata<small>' + e.th.length + (e.th.length === 1 ? ' enunciato' : ' enunciati') + '</small></h2>' + thItems(e.th, th);
  }
  function sideBefore(e, id) {
    const p = ruleOfId(id)[e.k];
    return '<h2>Prima di rispondere</h2><div class="side-note">'
      + (p ? '<p>' + (META[id].p ? 'Nel foglio di questo appello' : 'Nello scritto') + ': <b>+' + p[0] + '</b> se giusta, <b>' + num(p[1]) + '</b> se sbagliata, 0 in bianco. Se non sei sicuro, chiediti se sapresti escludere almeno due opzioni.</p>' : '<p>Scrivi la tua risposta come all’esame, poi confrontala con quella modello e spunta i punti che hai toccato.</p>')
      + '<p>La teoria usata compare qui insieme alla correzione.</p>'
      + (p ? '<p>Tasti: <span class="kbd">' + (e.k === 'vf' ? 'V' : '1') + '</span> ' + (e.k === 'vf' ? '<span class="kbd">F</span>' : '–<span class="kbd">4</span>') + ' per rispondere, <span class="kbd">C</span> correzione, <span class="kbd">←</span> <span class="kbd">→</span> esercizi.</p>' : '') + '</div>';
  }
  function viewExercise(id) {
    const m = META[id];
    if (!CTX || CTX.ids.indexOf(id) < 0) CTX = { ids: BYCH[m.c], label: 'Capitolo ' + m.c, back: '#capitolo-' + m.c };
    withData([id], 'Carico il capitolo ' + m.c + '…', () => renderExercise(id));
  }
  function renderExercise(id) {
    const e = DATA.ex[id], m = META[id];
    const ids = CTX.ids, pos = ids.indexOf(id), prev = ids[pos - 1], next = ids[pos + 1];
    S.last = id; persist();
    const prevA = S.att[id];
    const pl = ruleOfId(id)[m.k];
    let h = '<div class="ex-top"><nav class="crumbs"><a href="' + CTX.back + '">' + esc(CTX.label) + '</a><span>/</span><span>' + m.s + ' ' + esc(B.st[m.s] || '') + '</span></nav>'
      + '<div class="pager"><a class="icon-btn" href="' + (prev ? '#es-' + prev : '#') + '" aria-label="Esercizio precedente"' + (prev ? '' : ' aria-disabled="true"') + '>' + ICON.left + '</a><span>' + (pos + 1) + ' di ' + ids.length + '</span><a class="icon-btn" href="' + (next ? '#es-' + next : '#') + '" aria-label="Esercizio successivo"' + (next ? '' : ' aria-disabled="true"') + '>' + ICON.right + '</a></div></div>'
      + '<div class="ex-grid"><article class="ex-main" data-ex="' + id + '"><div class="ex-meta"><span class="tag' + (m.p ? ' real' : '') + '">' + (m.p ? 'Appello reale' : 'Nuovo') + '</span><span>' + KIND[m.k] + (pl ? ' · +' + pl[0] + ' / ' + num(pl[1]) : '') + '</span><span>' + esc(m.p ? PAPER[m.p].l + ', n. ' + m.n : m.t) + '</span>'
      + (prevA && prevA.r !== -1 && prevA.r !== undefined ? '<span class="muted">· l’ultima volta: ' + (prevA.r === 1 ? 'giusto' : 'sbagliato') + '</span>' : '') + '</div>'
      + '<div class="q">' + e.q + '</div>' + answersHTML(e, id)
      + (m.k === 'open' ? '<textarea class="draft" id="draft-' + id + '" placeholder="Scrivi qui la tua risposta (resta solo in questo browser)">' + esc(store.get('a2-draft-' + id) || '') + '</textarea>' : '')
      + '<div data-verdict></div><div class="ex-actions row-btns">'
      + (m.k === 'open' ? '<button class="btn primary" type="button" data-act="solve">Mostra la risposta modello</button>' : '<button class="btn" type="button" data-act="hint">Primo passo</button><button class="btn quiet" type="button" data-act="solve">Mostra la correzione</button>')
      + '<button class="btn quiet' + (S.flag[id] ? ' flagged' : '') + '" type="button" data-act="flag" aria-pressed="' + !!S.flag[id] + '">' + ICON.flag + (S.flag[id] ? 'Segnato da rivedere' : 'Segna da rivedere') + '</button></div>'
      + '<div data-corr></div>'
      + '<div class="ex-foot">' + (prev ? '<a class="btn" href="#es-' + prev + '">' + ICON.left + '<span>' + esc(META[prev].t) + '</span></a>' : '<span></span>') + (next ? '<a class="btn" href="#es-' + next + '"><span>' + esc(META[next].t) + '</span>' + ICON.right + '</a>' : '<a class="btn" href="' + CTX.back + '">Fine: torna all’elenco</a>') + '</div>'
      + '</article><aside class="side" data-side>' + sideBefore(e, id) + '</aside></div>';
    app.innerHTML = h;
    markOverflow();
  }
  function reveal(id, partial) {
    const e = DATA.ex[id], box = $('[data-corr]');
    if (!box) return;
    box.innerHTML = corrHTML(e, partial);
    $('[data-side]').innerHTML = theoryHTML(e, TH());
    $$('.ex-actions [data-act="hint"], .ex-actions [data-act="solve"]').forEach(b => { b.hidden = true; });
    markOverflow();
  }
  const TH = () => DATA.thv || {};
  function answer(id, v) {
    const e = DATA.ex[id], main = $('[data-ex="' + id + '"]');
    if (!main || main.classList.contains('done')) return;
    main.classList.add('done');
    const ok = String(v) === String(e.a);
    $$('.opt', main).forEach(b => {
      b.disabled = true;
      if (b.dataset.ans === String(v)) b.classList.add('pick');
      if (b.dataset.ans === String(e.a)) b.classList.add('right'); else if (b.dataset.ans === String(v)) b.classList.add('wrong');
    });
    const p = ruleOfId(id)[e.k];
    $('[data-verdict]').innerHTML = '<div class="verdict ' + (ok ? 'ok' : 'ko') + '" role="status">' + (ok ? 'Giusto' : 'Sbagliato') + ' <span>' + (ok ? '+' + p[0] : num(p[1])) + ' punt' + (Math.abs(ok ? p[0] : p[1]) === 1 ? 'o' : 'i') + ' nello scritto · risposta corretta: ' + (e.k === 'vf' ? (e.a === 'V' ? 'Vero' : 'Falso') : e.a) + '</span></div>';
    record(id, ok, v); save();
    reveal(id, false);
  }

  /* ---------------------------------------------------------------- simulazione */
  let EXAM = null, TICK = 0;
  try { EXAM = JSON.parse(store.get('a2-esercizi-exam') || 'null'); } catch (e) { EXAM = null; }
  if (EXAM && (!EXAM.items || EXAM.items.some(id => !META[id]))) EXAM = null;
  const saveExam = () => { if (EXAM) store.set('a2-esercizi-exam', JSON.stringify(EXAM)); else store.del('a2-esercizi-exam'); };
  const SIMO = { src: 'mix', time: 45, open: false };
  function pickExam(opt) {
    const tpls = B.papers.filter(p => p.q.length === 13);
    const tpl = tpls[Math.floor(Math.random() * tpls.length)];
    const okSrc = m => opt.src === 'mix' || (opt.src === 'real' ? !!m.p : !m.p);
    const used = {};
    const score = id => { const s = status(id); return (s === '' ? 3 : s === 'ko' ? 2 : s === 'seen' ? 1.5 : 1) + Math.random(); };
    const best = list => list.filter(id => !used[id]).sort((a, b) => score(b) - score(a))[0];
    const items = tpl.q.map(qid => {
      const t = META[qid];
      let id = best(B.meta.filter(m => m.c === t.c && m.k === t.k && okSrc(m)).map(m => m.i))
        || best(B.meta.filter(m => m.k === t.k && okSrc(m)).map(m => m.i))
        || best(B.meta.filter(m => m.k === t.k).map(m => m.i));
      used[id] = 1; return id;
    });
    items.sort((a, b) => (META[a].k === 'vf' ? 0 : 1) - (META[b].k === 'vf' ? 0 : 1));
    let open = null;
    if (opt.open) { const os = B.meta.filter(m => m.k === 'open').map(m => m.i); open = best(os); }
    return { items, open, paper: null };
  }
  function startExam(cfg) {
    EXAM = { items: cfg.items, open: cfg.open || null, paper: cfg.paper || null, rule: cfg.rule || RULE25, svq: cfg.svq || [], svt: {}, t0: Date.now(), lim: cfg.lim || 0, ans: {}, draft: '', done: false };
    saveExam(); go('#simulazione'); if (location.hash === '#simulazione') route();
  }
  function viewSim() {
    if (EXAM && !EXAM.done) return withData(EXAM.items.concat(EXAM.open ? [EXAM.open] : []), 'Preparo lo scritto…', renderExam);
    if (EXAM && EXAM.done) return withData(EXAM.items.concat(EXAM.open ? [EXAM.open] : []), 'Preparo la correzione…', renderResult);
    NAV++;
    const radio = (name, v, l, d) => '<label class="chk"><input type="radio" name="' + name + '" value="' + v + '"' + (String(SIMO[name]) === String(v) ? ' checked' : '') + '><span>' + l + (d ? ' <span class="muted">' + d + '</span>' : '') + '</span></label>';
    app.innerHTML = '<h1>Simulazione dello scritto</h1><p class="lead">Un foglio nuovo ogni volta, estratto con la stessa distribuzione per capitolo di un appello reale e con le regole stampate dal 2025. Alla consegna ricevi punteggio, esito e la correzione di ogni quesito.</p>'
      + '<div class="sim-setup"><form class="setup-form" id="sim-form"><div class="field"><span>Quesiti</span>' + radio('src', 'mix', 'Appelli reali e nuovi insieme') + radio('src', 'new', 'Solo esercizi nuovi', 'per non ritrovare quesiti già visti') + radio('src', 'real', 'Solo quesiti degli appelli reali') + '</div>'
      + '<div class="field"><span>Tempo</span><div class="row-btns">' + radio('time', 45, '45 min') + radio('time', 60, '60 min') + radio('time', 90, '90 min') + radio('time', 0, 'senza limite') + '</div></div>'
      + '<label class="chk"><input type="checkbox" name="open"' + (SIMO.open ? ' checked' : '') + '><span>Aggiungi la domanda di teoria aperta, come nel formato 2026</span></label>'
      + '<div class="row-btns"><button class="btn primary" type="submit">Inizia lo scritto</button><a class="btn quiet" href="#prove">Oppure svolgi un appello reale</a></div></form>'
      + '<div><h2>Come funziona</h2><div class="rules"><p><b>13 quesiti</b>: 6 Vero/Falso (+2 se giusto, −1 se sbagliato) e 7 a risposta multipla (+3, −1). In bianco vale 0. Massimo 33, soglia <b>16/33</b>.</p>'
      + '<p>Il tempo dello scritto non è stampato sui fogli: 45 minuti è una stima prudente, cambiala se il tuo appello dice altro.</p>'
      + '<p>Le risposte compaiono nella griglia in alto, come nel riquadro «Riportare tutte le risposte qui».</p>'
      + '<p>A parità di capitolo vengono scelti prima gli esercizi che non hai mai fatto, poi quelli sbagliati.</p></div></div></div>'
      + '<h2 style="margin-top:2.6rem;margin-bottom:.8rem">Storico</h2>' + simTable(S.sims.slice().reverse(), false);
  }
  function sheetHTML(items, res) {
    return '<div class="sheet-cap">Riportare tutte le risposte qui</div><div class="sheet" style="--n:' + items.length + '">' + items.map((id, i) => {
      const a = EXAM.ans[id], r = res && res[i];
      const v = a === undefined ? '' : String(a);
      const cls = r ? (r.skip ? 'bl' : r.ok ? 'ok' : 'ko') : '';
      return '<a href="#" data-goto="q-' + (i + 1) + '" class="' + cls + '" aria-label="Quesito ' + (i + 1) + (v ? ', risposta ' + v : ', in bianco') + '"><span class="sn">' + (i + 1) + '</span><span class="sv">' + (v || (r ? '–' : '')) + '</span></a>';
    }).join('') + '</div>';
  }
  /* intestazione come sul foglio: riga del corso con data e fila, poi le righe di regole che non fanno da titolo di sezione */
  const isVfLine = l => /^(Domande )?Vero\/Falso/.test(l), isMcLine = l => /^Risposta multipla/.test(l);
  function ruleHead(R, k) {
    const l = (R.righe || []).find(k === 'vf' ? isVfLine : isMcLine);
    if (l) return l;
    const p = ptsOf(k, R);
    return (k === 'vf' ? 'Vero/Falso' : 'Risposta multipla') + ': ' + p[0] + (p[0] === 1 ? ' punto' : ' punti') + ' per ogni risposta corretta, ' + num(p[1]) + ' per ogni errore.';
  }
  function sheetHead(P, R, inExam) {
    const lines = (R.righe || []).filter(l => !isVfLine(l) && !isMcLine(l));
    return '<header class="sheet-head"><h1 class="sh-top"><span>Analisi 2 per Ingegneria Meccanica e Gestionale</span><span>' + esc(P ? sheetDate(P) : 'Scritto simulato') + '</span></h1>'
      + (P && P.sv ? '<p class="sh-sv">' + esc(P.sv) + '</p>' : '')
      + lines.map(l => '<p>' + esc(l) + '</p>').join('')
      + (inExam && R.nome ? '<p class="sh-mode">Stai svolgendo la prova nella <b>' + esc(R.nome.toLowerCase()) + '</b>: Vero/Falso +' + R.vf[0] + ' / ' + num(R.vf[1]) + ', multiple +' + R.mc[0] + ' / ' + num(R.mc[1]) + '.</p>' : '')
      + (R.soglia === null && inExam ? '<p class="sh-note">Il foglio non stampa una soglia: alla consegna l’esito si confronta con 16 punti, la soglia degli appelli dal 2025.</p>' : '')
      + '</header>';
  }
  const svReq = n => !!(EXAM && EXAM.svq && EXAM.svq.indexOf(n) >= 0);
  function svqOf(p, rule) {
    const m = p.sv && p.sv.match(/domande ([\d ,e]+)/);
    if (!m || (/nuova modalità/i.test(p.sv) && rule.nome !== 'Nuova modalità')) return [];
    return m[1].match(/\d+/g).map(Number);
  }
  function renderExam() {
    const items = EXAM.items, R = EXAM.rule || RULE25;
    const left = () => EXAM.lim ? EXAM.lim * 60 - Math.floor((Date.now() - EXAM.t0) / 1000) : null;
    let h = '<div class="exam-bar"><div class="row"><div class="timer" data-timer>' + ICON.clock + '<span></span></div><span class="muted" data-count></span><button class="btn primary" type="button" data-act="submit">Consegna</button></div><div data-sheet>' + sheetHTML(items) + '</div></div>'
      + sheetHead(EXAM.paper && PAPER[EXAM.paper], R, true);
    let prevK = null;
    items.forEach((id, i) => {
      const e = DATA.ex[id], k = e.k, p = ptsOf(k, R);
      if (k !== prevK) { h += '<h2 class="eq-sec">' + esc(ruleHead(R, k)) + '</h2>'; prevK = k; }
      h += '<section class="eq" id="q-' + (i + 1) + '"><div class="eq-h"><span class="qn">' + (i + 1) + '.</span><span class="qk">' + KIND[k] + ' · +' + p[0] + ' / ' + num(p[1]) + '</span></div><div class="q">' + e.q + '</div>' + answersHTML(e, id)
        + (svReq(i + 1) ? '<label class="sv-lab" for="sv-' + id + '">Svolgimento richiesto dal foglio</label><textarea class="draft sv" id="sv-' + id + '" data-sv="' + id + '" placeholder="Scrivi i passaggi come li consegneresti">' + esc((EXAM.svt || {})[id] || '') + '</textarea>' : '')
        + '<button class="btn quiet blank-btn" type="button" data-blank="' + id + '"' + (EXAM.ans[id] === undefined ? ' hidden' : '') + '>Lascia in bianco</button></section>';
    });
    if (EXAM.open) {
      const e = DATA.ex[EXAM.open];
      h += '<section class="eq" id="q-open"><div class="eq-h"><span class="qn">' + (items.length + 1) + '.</span><span class="qk">Domanda di teoria · autovalutata dopo la consegna</span></div><div class="q">' + e.q + '</div><textarea class="draft" data-exam-draft placeholder="Scrivi la risposta come sul foglio">' + esc(EXAM.draft || '') + '</textarea></section>';
    }
    h += '<div data-confirm></div><div class="row-btns" style="margin-top:1.4rem"><button class="btn primary" type="button" data-act="submit">Consegna lo scritto</button><button class="btn quiet danger" type="button" data-act="abandon">Abbandona</button></div>';
    app.innerHTML = h;
    items.forEach(id => { const a = EXAM.ans[id]; if (a !== undefined) { const b = $('.opt[data-q="' + id + '"][data-ans="' + a + '"]'); if (b) b.classList.add('pick'); } });
    const paint = () => {
      const t = left(), el = $('[data-timer]');
      if (!el) return clearInterval(TICK);
      if (t === null) { el.querySelector('span').textContent = Math.floor((Date.now() - EXAM.t0) / 60000) + ' min'; }
      else {
        const s = Math.max(0, t); el.querySelector('span').textContent = Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0');
        el.classList.toggle('low', s < 300);
        if (s <= 0) { clearInterval(TICK); submitExam(); return; }
      }
      const n = items.filter(id => EXAM.ans[id] !== undefined).length;
      const c = $('[data-count]'); if (c) c.textContent = n + ' risposte su ' + items.length;
    };
    paint(); clearInterval(TICK); TICK = setInterval(paint, 1000);
    markOverflow();
  }
  function pickExam_answer(id, v) {
    if (!EXAM || EXAM.done) return;
    EXAM.ans[id] = v; saveExam();
    $$('.opt[data-q="' + id + '"]').forEach(b => b.classList.toggle('pick', b.dataset.ans === String(v)));
    const bb = $('[data-blank="' + id + '"]'); if (bb) bb.hidden = false;
    $('[data-sheet]').innerHTML = sheetHTML(EXAM.items);
  }
  function grade() {
    return EXAM.items.map(id => {
      const e = DATA.ex[id], a = EXAM.ans[id];
      if (a === undefined) return { id, skip: true, pts: 0 };
      const ok = String(a) === String(e.a);
      return { id, ok, pts: ok ? ptsOf(e.k, EXAM.rule)[0] : ptsOf(e.k, EXAM.rule)[1] };
    });
  }
  function submitExam(confirmed) {
    if (!EXAM || EXAM.done) return;
    const blanks = EXAM.items.filter(id => EXAM.ans[id] === undefined).length;
    const left = EXAM.lim ? EXAM.lim * 60 - (Date.now() - EXAM.t0) / 1000 : 1;
    if (!confirmed && blanks && left > 0) {
      const box = $('[data-confirm]');
      box.innerHTML = '<div class="confirm" role="alertdialog" aria-label="Conferma la consegna"><p>Hai lasciato <b>' + blanks + '</b> ' + (blanks === 1 ? 'quesito' : 'quesiti') + ' in bianco: valgono 0. Consegni lo stesso?</p><div class="row-btns"><button class="btn primary" type="button" data-act="submit-ok">Consegna</button><button class="btn" type="button" data-act="submit-no">Torna allo scritto</button></div></div>';
      box.scrollIntoView({ block: 'center', behavior: 'smooth' });
      return;
    }
    clearInterval(TICK);
    const res = grade();
    const by = k => res.filter(r => DATA.ex[r.id].k === k);
    const cnt = list => [list.filter(r => r.ok).length, list.filter(r => !r.ok && !r.skip).length, list.filter(r => r.skip).length];
    const score = res.reduce((s, r) => s + r.pts, 0);
    const max = res.reduce((s, r) => s + ptsOf(DATA.ex[r.id].k, EXAM.rule)[0], 0);
    const perCh = {};
    res.forEach(r => { const c = META[r.id].c; perCh[c] = perCh[c] || [0, 0]; perCh[c][1]++; if (r.ok) perCh[c][0]++; if (!r.skip) record(r.id, r.ok, EXAM.ans[r.id]); });
    EXAM.done = true; EXAM.res = res; EXAM.score = score; EXAM.max = max; EXAM.t1 = Date.now();
    const R = EXAM.rule || RULE25;
    S.sims.push({ t: EXAM.t0, d: Math.round((EXAM.t1 - EXAM.t0) / 1000), p: EXAM.paper, s: score, m: max, g: R.soglia || 16, mo: R.nome || '', vf: cnt(by('vf')), mc: cnt(by('mc')), c: perCh });
    if (S.sims.length > 200) S.sims.splice(0, S.sims.length - 200);
    saveExam(); save();
    window.scrollTo(0, 0);
    renderResult();
  }
  function renderResult() {
    NAV++;
    const res = EXAM.res, R = EXAM.rule || RULE25, thr = R.soglia || 16, pass = EXAM.score >= thr, P = EXAM.paper && PAPER[EXAM.paper];
    const by = k => res.filter(r => DATA.ex[r.id].k === k);
    const c3 = l => [l.filter(r => r.ok).length, l.filter(r => !r.ok && !r.skip).length, l.filter(r => r.skip).length];
    const vf = c3(by('vf')), mc = c3(by('mc'));
    const lost = -(vf[1] * R.vf[1] + mc[1] * R.mc[1]);
    const verdict = R.soglia ? (pass ? 'Superato: sei sopra la soglia di ' + thr : 'Sotto la soglia di ' + thr) : (pass ? 'Sopra 16, la soglia di riferimento' : 'Sotto 16, la soglia di riferimento');
    let h = '<div class="score-head"><div class="score">' + num(EXAM.score) + '<small>/' + EXAM.max + '</small></div><div><h1 style="font-size:1.7rem" class="' + (pass ? 'pass' : 'fail') + '">' + verdict + '</h1>'
      + '<p class="muted" style="margin-top:.4rem">' + esc(P ? P.l : 'Scritto simulato') + (R.nome ? ', ' + esc(R.nome.toLowerCase()) : '') + ' · ' + (mins => mins + (mins === 1 ? ' minuto' : ' minuti'))(Math.max(1, Math.round((EXAM.t1 - EXAM.t0) / 60000))) + '</p>'
      + (R.soglia ? '' : '<p class="muted">Questo foglio non stampa una soglia: il riferimento è quella degli appelli dal 2025, 16 su un massimo che anche qui è ' + EXAM.max + '.</p>')
      + (R.nota ? '<p class="muted">' + esc(R.nota) + '</p>' : '') + '</div></div>'
      + '<div class="breakdown"><div><b>' + vf[0] + '/' + (vf[0] + vf[1] + vf[2]) + '</b><span>Vero/Falso giusti · ' + vf[1] + ' sbagliati, ' + vf[2] + ' in bianco</span></div>'
      + '<div><b>' + mc[0] + '/' + (mc[0] + mc[1] + mc[2]) + '</b><span>multiple giuste · ' + mc[1] + ' sbagliate, ' + mc[2] + ' in bianco</span></div>'
      + '<div><b>' + (vf[1] + mc[1]) + '</b><span>errori, ' + (lost ? '−' + lost : '0') + ' punti</span></div>'
      + '<div><b>' + (vf[0] * R.vf[0] + mc[0] * R.mc[0]) + '</b><span>punti dalle risposte giuste (+' + R.vf[0] + ' ogni Vero/Falso, +' + R.mc[0] + ' ogni multipla)</span></div></div>'
      + sheetHTML(EXAM.items, res)
      + (EXAM.svq && EXAM.svq.length ? '<p class="sv-box">Il foglio chiedeva anche lo svolgimento ' + (EXAM.svq.length === 1 ? 'della domanda ' : 'delle domande ') + andList(EXAM.svq) + '. Aprile qui sotto: accanto allo svolgimento completo trovi quello che hai scritto.</p>' : '')
      + '<div class="row-btns" style="margin:1.4rem 0 2rem"><button class="btn primary" type="button" data-act="new-exam">' + (P ? 'Torna all’appello' : 'Nuova simulazione') + '</button>' + (vf[1] + mc[1] ? '<a class="btn" href="#rivedere">Rivedi gli sbagliati</a>' : '') + (P ? '<a class="btn quiet" href="#prove">Altri appelli</a>' : '') + '</div>'
      + '<h2 style="margin-bottom:.4rem">Correzione quesito per quesito</h2><p class="muted" style="margin-bottom:.6rem">Apri un quesito per vedere lo svolgimento e la teoria usata.</p>';
    res.forEach((r, i) => {
      const e = DATA.ex[r.id], a = EXAM.ans[r.id];
      const show = v => e.k === 'vf' ? (v === 'V' ? 'Vero' : 'Falso') : v;
      h += '<details class="rq" id="q-' + (i + 1) + '"' + (r.ok ? '' : ' data-wrong') + '><summary><span class="qn">' + (i + 1) + '.</span><span>' + esc(META[r.id].t) + ' <span class="muted">· cap. ' + META[r.id].c + '</span>' + (svReq(i + 1) ? ' <span class="tag">svolgimento</span>' : '') + '</span><span class="rv ' + (r.skip ? 'muted' : r.ok ? 'pass' : 'fail') + '">' + (r.skip ? 'in bianco · giusta ' + show(e.a) : r.ok ? 'giusto ' + show(a) + ' · +' + r.pts : 'hai messo ' + show(a) + ', giusta ' + show(e.a) + ' · ' + num(r.pts)) + '</span></summary>'
        + '<div class="rq-body" data-rq="' + r.id + '"></div></details>';
    });
    if (EXAM.open) {
      const e = DATA.ex[EXAM.open];
      h += '<details class="rq" open><summary><span class="qn">' + (res.length + 1) + '.</span><span>Domanda di teoria: ' + esc(META[EXAM.open].t) + '</span><span class="rv muted">autovalutazione</span></summary><div class="rq-body"><div class="q">' + e.q + '</div>'
        + (EXAM.draft ? '<h3 style="margin-top:1rem">La tua risposta</h3><p class="model" style="white-space:pre-wrap">' + esc(EXAM.draft) + '</p>' : '') + corrHTML(e, false) + '</div></details>';
    }
    app.innerHTML = h;
    markOverflow();
  }
  function fillRq(det) {
    const body = $('[data-rq]', det);
    if (!body || body.dataset.ready) return;
    const id = body.dataset.rq, e = DATA.ex[id], a = EXAM && EXAM.ans[id];
    body.dataset.ready = '1';
    const mine = EXAM && EXAM.svt && EXAM.svt[id];
    body.innerHTML = '<div class="ex-grid"><div><div class="q">' + e.q + '</div>' + answersHTML(e, 'r' + id) + (mine ? '<h3 style="margin-top:1rem">Il tuo svolgimento</h3><p class="model" style="white-space:pre-wrap">' + esc(mine) + '</p>' : '') + corrHTML(e, false) + '<p style="margin-top:1rem"><a href="#es-' + id + '">Apri come esercizio</a></p></div><aside class="side">' + theoryHTML(e, TH()) + '</aside></div>';
    $$('.opt', body).forEach(b => { b.disabled = true; if (b.dataset.ans === String(a)) b.classList.add('pick'); if (b.dataset.ans === String(e.a)) b.classList.add('right'); else if (b.dataset.ans === String(a)) b.classList.add('wrong'); });
    body.querySelector('.answers') && body.querySelector('.answers').parentElement.classList.add('done');
    markOverflow();
  }

  /* ---------------------------------------------------------------- appelli reali */
  function ruleLine(r) {
    const m = r.modi;
    if (m.length > 1) return 'Due modalità: Vero/Falso +' + m[0].vf[0] + ' oppure +' + m[1].vf[0] + ', multiple +' + m[0].mc[0] + ', soglia ' + m[0].soglia;
    return 'Vero/Falso +' + m[0].vf[0] + ' / ' + num(m[0].vf[1]) + ', multiple +' + m[0].mc[0] + ' / ' + num(m[0].mc[1]) + ', ' + (m[0].soglia ? 'soglia ' + m[0].soglia : 'soglia non stampata');
  }
  function paperGroups() {                 // un gruppo per appello (stessa data), dal piu' recente
    const groups = [];
    B.papers.slice().sort((x, y) => (x.id < y.id ? 1 : -1)).forEach(p => {
      const d = p.id.slice(0, 10), g = groups.find(z => z.d === d);
      if (g) g.ps.unshift(p); else groups.push({ d, ps: [p] });
    });
    return groups;
  }
  function bestSim(list) { return list.length ? list.reduce((a, x) => (x.s > a.s ? x : a)) : null; }
  function paperCard(p) {
    const best = bestSim(S.sims.filter(x => x.p === p.id));
    const done = p.q.filter(id => status(id) === 'ok').length;
    const chs = Array.from(new Set(p.q.map(id => META[id].c))).sort((x, y) => x - y).join(', ');
    return '<a class="paper" href="#prova-' + p.id + '"><span class="pf">' + filaOf(p) + '</span><span class="mini" aria-hidden="true">' + p.q.map(id => '<i class="' + META[id].k + '"></i>').join('') + '</span>'
      + '<span class="meta">Capitoli ' + chs + '</span><span class="meta">' + done + '/' + p.q.length + ' quesiti giusti' + (best ? ' · migliore ' + num(best.s) + '/' + best.m : '') + '</span>'
      + (p.nt ? '<span class="nt">' + esc(p.nt) + '</span>' : '') + '</a>';
  }
  function viewPapers() {
    NAV++;
    const groups = paperGroups();
    let h = '<h1>Appelli reali</h1><p class="lead">I ' + B.papers.length + ' fogli di ' + groups.length + ' appelli, da giugno 2023 a luglio 2026, così come sono stati consegnati: stessi quesiti nello stesso ordine, stesso punteggio, stessa soglia. Scegli un foglio, svolgilo a tempo e alla consegna hai il punteggio e lo svolgimento completo di ogni quesito.</p>'
      + '<ul class="legend paper-legend"><li><span class="lk vf"></span>Vero/Falso</li><li><span class="lk mc"></span>risposta multipla</li></ul>';
    let year = '';
    groups.forEach(g => {
      const y = g.d.slice(0, 4), p0 = g.ps[0];
      if (y !== year) { h += (year ? '</div>' : '') + '<h2 class="year-h">' + y + '</h2><div class="appelli">'; year = y; }
      h += '<section class="appello"><div class="ap-h"><h3>' + esc(dayOf(p0)) + '</h3><p>' + ruleLine(p0.r) + '</p><p>' + p0.q.length + ' quesiti' + (g.ps.length > 1 ? ', ' + g.ps.length + ' file' : '') + '</p></div><div class="papers">' + g.ps.map(paperCard).join('') + '</div></section>';
    });
    app.innerHTML = h + '</div>';
  }
  const radioIn = (name, v, l, d, on) => '<label class="chk"><input type="radio" name="' + name + '" value="' + v + '"' + (on ? ' checked' : '') + '><span>' + l + (d ? ' <span class="muted">' + d + '</span>' : '') + '</span></label>';
  function viewPaper(pid) {
    NAV++;
    const p = PAPER[pid], R = p.r, sims = S.sims.filter(x => x.p === pid);
    const nv = p.q.filter(id => META[id].k === 'vf').length, nm = p.q.length - nv;
    const maxOf = m => nv * m.vf[0] + nm * m.mc[0];
    let h = '<nav class="crumbs"><a href="#prove">Appelli reali</a><span>/</span><span>' + esc(p.l) + '</span></nav>'
      + '<div class="paper-top"><div>' + sheetHead(p, Object.assign({ righe: R.righe }, R.modi[0]), false)
      + '<p class="paper-sum">' + p.q.length + ' quesiti: ' + nv + ' Vero/Falso e ' + nm + ' a risposta multipla, nell’ordine del foglio.' + (R.modi.length > 1 ? '' : ' Massimo ' + maxOf(R.modi[0]) + ' punti' + (R.modi[0].soglia ? ', soglia ' + R.modi[0].soglia + '.' : '; il foglio non stampa una soglia, e alla consegna si usa 16 come riferimento.')) + '</p>'
      + (p.nt ? '<p class="muted">' + esc(p.nt) + '</p>' : '') + '</div>'
      + '<form class="setup-form" id="paper-form" data-pid="' + pid + '">'
      + (R.modi.length > 1 ? '<div class="field"><span>Modalità</span>' + R.modi.map((m, i) => radioIn('mode', i, m.nome, 'Vero/Falso +' + m.vf[0] + ', multiple +' + m.mc[0] + ', massimo ' + maxOf(m) + (p.sv && /nuova modalità/i.test(p.sv) && m.nome === 'Nuova modalità' ? ', con gli svolgimenti richiesti' : ''), i === 0)).join('') + '</div>' : '')
      + '<div class="field"><span>Tempo</span><div class="row-btns">' + [[45, '45 min'], [60, '60 min'], [90, '90 min'], [0, 'senza limite']].map(([v, l]) => radioIn('time', v, l, '', SIMO.time === v)).join('') + '</div></div>'
      + '<div class="row-btns"><button class="btn primary" type="submit">Inizia l’appello</button></div>'
      + '<p class="muted small">Il tempo non è stampato sui fogli: 45 minuti è una stima prudente. Le risposte vanno nella griglia in alto, come nel riquadro del foglio.</p></form></div>'
      + (sims.length ? '<h2 class="list-h">I tuoi tentativi</h2>' + simTable(sims.slice().reverse(), false) : '')
      + '<h2 class="list-h">I quesiti uno per uno</h2><p class="muted">Per studiare senza tempo: apri un quesito, rispondi e leggi lo svolgimento.</p><ul class="ex-list">' + p.q.map(id => exRow(id, 'paper')).join('') + '</ul>';
    app.innerHTML = h;
    CTX = { ids: p.q.slice(), label: p.l, back: '#prova-' + pid };
  }

  /* ---------------------------------------------------------------- da rivedere */
  function viewReview() {
    NAV++;
    const ids = reviewIds();
    let h = '<h1>Da rivedere</h1><p class="lead">Gli esercizi che hai sbagliato l’ultima volta e quelli che hai segnato. Escono dall’elenco quando li rifai giusti e togli il segno.</p>';
    if (!ids.length) h += '<p class="empty" style="margin-top:1rem">Per ora niente da rivedere. Gli errori delle simulazioni e degli esercizi finiscono qui da soli.</p>';
    else {
      h += '<div class="row-btns" style="margin:1.2rem 0"><a class="btn primary" href="#es-' + ids[0] + '" data-ctx="review">Ripassa in sequenza</a></div>';
      CHS.forEach(c => {
        const mine = ids.filter(id => META[id].c === c);
        if (mine.length) h += '<section class="sec-block"><h2 class="sec-h"><span class="sn">' + c + '</span><span>' + esc(B.chapters[c]) + '</span></h2><ul class="ex-list">' + mine.map(id => exRow(id, 'review')).join('') + '</ul></section>';
      });
    }
    app.innerHTML = h;
    CTX = { ids, label: 'Da rivedere', back: '#rivedere' };
  }

  /* ---------------------------------------------------------------- formule larghe: sfumatura sul bordo */
  function markOverflow() {
    requestAnimationFrame(() => $$('.mx, .mxd', app).forEach(el => {
      const over = el.scrollWidth > el.clientWidth + 1;
      el.classList.toggle('more', over && el.scrollLeft + el.clientWidth < el.scrollWidth - 2);
      if (over && !el.hasAttribute('tabindex')) {
        el.setAttribute('tabindex', '0');
        el.addEventListener('scroll', () => el.classList.toggle('more', el.scrollLeft + el.clientWidth < el.scrollWidth - 2), { passive: true });
      }
    }));
  }
  let rT = 0;
  window.addEventListener('resize', () => { clearTimeout(rT); rT = setTimeout(markOverflow, 150); });

  /* ---------------------------------------------------------------- eventi */
  app.addEventListener('click', ev => {
    const t = ev.target.closest('a, button, input');
    if (!t) return;
    if (t.matches('.tc')) {
      ev.preventDefault();
      const scope = t.closest('.ex-grid') || t.closest('.case') || app;
      const dt = $('details.case-th', scope); if (dt) dt.open = true;
      const li = $('.th-list li[data-t="' + t.dataset.t + '"]', scope);
      if (li) { $$('.th-list li.lit', scope).forEach(x => x.classList.remove('lit')); li.classList.add('lit'); li.scrollIntoView({ block: 'nearest', behavior: 'smooth' }); setTimeout(() => li.classList.remove('lit'), 2600); }
      return;
    }
    if (t.dataset.ctx === 'list' || t.dataset.ctx === 'paper' || t.dataset.ctx === 'review') { /* il contesto e' gia' impostato dalla vista */ }
    if (t.dataset.ptctx) { const ids = idsOfPt(t.dataset.ptctx); CTX = { ids, label: 'Punto ' + t.dataset.ptctx, back: '#punto-' + t.dataset.ptctx }; return; }
    if (t.dataset.pmode) { PMODE = t.dataset.pmode; store.set('a2-pt-mode', PMODE); renderPunto(location.hash.slice(7)); return; }
    if (t.dataset.studied) {
      const id = t.dataset.studied; S.st = S.st || {};
      if (t.checked) S.st[id] = 1; else delete S.st[id];
      save(); const cs = t.closest('.case'); if (cs) cs.classList.toggle('fatto', t.checked);
      const sec = META[id].s, n = casesOf(sec).filter(g => studied(g[0])).length;
      const st = $('.pt-head p'); if (st) st.textContent = st.textContent.replace(/\d+ fatti$/, n + ' fatti');
      $$('.pt-map li').forEach((li, i) => li.classList.toggle('fatto', studied(casesOf(sec)[i][0])));
      return;
    }
    if (t.dataset.filter) { F[t.dataset.filter] = t.dataset.v; const c = +location.hash.split('-')[1]; viewChapter(c); return; }
    if (t.dataset.ans) {
      const cs = t.closest('[data-case]'); if (cs) { casePick(cs, t.dataset.ans); return; }
      if (EXAM && !EXAM.done && t.closest('.eq')) { pickExam_answer(t.dataset.q, t.dataset.ans); return; }
      const main = t.closest('[data-ex]'); if (main) answer(main.dataset.ex, t.dataset.ans);
      return;
    }
    if (t.dataset.blank) { delete EXAM.ans[t.dataset.blank]; saveExam(); $$('.opt[data-q="' + t.dataset.blank + '"]').forEach(b => b.classList.remove('pick')); t.hidden = true; $('[data-sheet]').innerHTML = sheetHTML(EXAM.items); return; }
    if (t.dataset.goto) { ev.preventDefault(); const q = document.getElementById(t.dataset.goto); if (q) { if (q.tagName === 'DETAILS') { q.open = true; fillRq(q); } q.scrollIntoView({ behavior: 'smooth', block: 'start' }); } return; }
    if (t.dataset.check !== undefined) {
      const host = t.closest('[data-ex]');
      const oid = host ? host.dataset.ex : (EXAM && EXAM.open);
      if (oid) { S.open[oid] = $$('[data-check]', t.closest('.corr')).filter(x => x.checked).map(x => +x.dataset.check); save(); }
      return;
    }
    const act = t.dataset.act;
    if (!act) return;
    if (act === 'pt-show') { const cs = t.closest('.case'); if (cs) { $('.case-sol', cs).hidden = false; t.hidden = true; markSeen(cs.dataset.case); save(); markOverflow(); } return; }
    const main = $('[data-ex]'), id = main && main.dataset.ex;
    if (act === 'hint' && id) { reveal(id, true); }
    else if (act === 'more') { const nx = $('ol.steps > li.later'); if (nx) nx.classList.remove('later'); if (!$('ol.steps > li.later')) { $('ol.steps').classList.remove('hidden-rest'); $('[data-more]').remove(); $('[data-tail]').hidden = false; } markOverflow(); }
    else if (act === 'solve' && id) {
      if (!main.classList.contains('done')) {
        main.classList.add('done');
        if (META[id].k !== 'open') {
          $$('.opt', main).forEach(b => { b.disabled = true; if (b.dataset.ans === String(DATA.ex[id].a)) b.classList.add('right'); });
          $('[data-verdict]').innerHTML = '<div class="verdict blank" role="status">Correzione vista senza rispondere <span>risposta corretta: ' + (DATA.ex[id].k === 'vf' ? (DATA.ex[id].a === 'V' ? 'Vero' : 'Falso') : DATA.ex[id].a) + '</span></div>';
        }
        markSeen(id); save();
      }
      reveal(id, false);
    }
    else if (act === 'flag' && id) { if (S.flag[id]) delete S.flag[id]; else S.flag[id] = 1; save(); t.classList.toggle('flagged', !!S.flag[id]); t.setAttribute('aria-pressed', String(!!S.flag[id])); t.innerHTML = ICON.flag + (S.flag[id] ? 'Segnato da rivedere' : 'Segna da rivedere'); }
    else if (act === 'submit') submitExam(false);
    else if (act === 'submit-ok') submitExam(true);
    else if (act === 'submit-no') { $('[data-confirm]').innerHTML = ''; }
    else if (act === 'abandon') { EXAM = null; saveExam(); clearInterval(TICK); route(); }
    else if (act === 'new-exam') { const pid = EXAM && EXAM.paper; EXAM = null; saveExam(); if (pid && PAPER[pid]) go('#prova-' + pid); else route(); }
    else if (act === 'retry') { route(); }
  });
  app.addEventListener('toggle', ev => { if (ev.target.matches && ev.target.matches('details.rq') && ev.target.open) fillRq(ev.target); }, true);
  app.addEventListener('submit', ev => {
    if (ev.target.id === 'paper-form') {
      ev.preventDefault();
      const fd = new FormData(ev.target), p = PAPER[ev.target.dataset.pid];
      const rule = Object.assign({ righe: p.r.righe }, p.r.modi[+(fd.get('mode') || 0)] || p.r.modi[0]);
      SIMO.time = +(fd.get('time') || 0);
      startExam({ items: p.q.slice(), paper: p.id, lim: SIMO.time, rule, svq: svqOf(p, rule) });
      return;
    }
    if (ev.target.id !== 'sim-form') return;
    ev.preventDefault();
    const fd = new FormData(ev.target);
    SIMO.src = fd.get('src') || 'mix'; SIMO.time = +(fd.get('time') || 0); SIMO.open = !!fd.get('open');
    const ex = pickExam(SIMO);
    startExam({ items: ex.items, open: ex.open, lim: SIMO.time });
  });
  app.addEventListener('input', ev => {
    if (ev.target.matches('[data-exam-draft]') && EXAM) { EXAM.draft = ev.target.value; saveExam(); }
    else if (ev.target.dataset.sv && EXAM) { EXAM.svt = EXAM.svt || {}; EXAM.svt[ev.target.dataset.sv] = ev.target.value; saveExam(); }
    else if (ev.target.matches('textarea.draft') && ev.target.id) store.set('a2-draft-' + ev.target.id.slice(6), ev.target.value);
  });
  document.addEventListener('keydown', ev => {
    if (ev.target.closest && ev.target.closest('input, textarea, select') || ev.metaKey || ev.ctrlKey || ev.altKey) return;
    const main = $('[data-ex]'); if (!main) return;
    const k = ev.key.toLowerCase();
    if (k === 'arrowleft' || k === 'arrowright') { const a = $$('.pager .icon-btn')[k === 'arrowleft' ? 0 : 1]; if (a && a.getAttribute('aria-disabled') !== 'true') location.hash = a.getAttribute('href'); return; }
    if (main.classList.contains('done')) return;
    const b = $('.opt[data-ans="' + (k === 'v' || k === 'f' ? k.toUpperCase() : k) + '"]', main);
    if (b) { b.click(); return; }
    if (k === 'c') { const s = $('[data-act="solve"]', main); if (s && !s.hidden) s.click(); }
  });

  /* ---------------------------------------------------------------- avvio */
  loadTheory().then(th => { DATA.thv = th; }).catch(() => { /* la teoria si ricarica al primo esercizio */ });
  paintSync(); paintCounts(); route(); cloudInit();
})();
