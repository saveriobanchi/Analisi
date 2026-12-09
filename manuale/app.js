'use strict';
/* Manuale di Analisi 2: teoria, esame e casi reali in una pagina. I dati arrivano già pronti da build.py. */
const D = /*@DATA@*/null;
const $ = (s, r) => (r || document).querySelector(s);
const $$ = (s, r) => [...(r || document).querySelectorAll(s)];
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
const plural = (n, one, many) => n + ' ' + (n === 1 ? one : many);
const fmt = x => (Math.round(x * 10) / 10).toString().replace('.', ',').replace('-', '−');
const cap = s => s.charAt(0).toUpperCase() + s.slice(1);
const MONTHS = ['gennaio', 'febbraio', 'marzo', 'aprile', 'maggio', 'giugno', 'luglio', 'agosto', 'settembre', 'ottobre', 'novembre', 'dicembre'];
const MON = ['gen', 'feb', 'mar', 'apr', 'mag', 'giu', 'lug', 'ago', 'set', 'ott', 'nov', 'dic'];
const dateIt = iso => { const p = iso.split('-'); return +p[2] + ' ' + MONTHS[+p[1] - 1] + ' ' + p[0]; };
const isoOf = d => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
const todayD = () => { const d = new Date(); return new Date(d.getFullYear(), d.getMonth(), d.getDate()); };
const norm = s => String(s).normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();

/* ---------------------------------------------------------------- formule (già disegnate) */
const FM = D.fm, TOK = D.tok, TH = D.th;
const expand = x => x.replace(/[~[\]{}|]/g, c => TOK[c]);
const mathSpan = m => m[0] === 'd' ? '<span class="mxd">' + expand(m[1]) + '</span>'
  : '<span class="mx" style="vertical-align:' + m[1] + '">' + expand(m[2]) + '</span>';
const FC = {};
const fx = x => x ? String(x).replace(/<!--m(\d+)-->/g, (_, i) => FC[i] || (FC[i] = mathSpan(FM[i]))) : '';
const plain = x => String(x || '').replace(/<!--m\d+-->/g, ' ').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ')
  .replace(/&#x([0-9a-f]+);/gi, (_, h) => String.fromCodePoint(parseInt(h, 16))).replace(/&nbsp;/g, ' ').replace(/&[a-z]+;/g, ' ').replace(/\s+/g, ' ').trim();
function markOverflow(root) {
  requestAnimationFrame(() => $$('.mx,.mxd', root || document).forEach(el => {
    const over = el.scrollWidth > el.clientWidth + 1;
    el.classList.toggle('more', over && el.scrollLeft + el.clientWidth < el.scrollWidth - 2);
    if (over && !el.hasAttribute('tabindex')) {
      el.setAttribute('tabindex', '0');
      el.addEventListener('scroll', () => el.classList.toggle('more', el.scrollLeft + el.clientWidth < el.scrollWidth - 2), { passive: true });
    }
  }));
}

/* ---------------------------------------------------------------- dati derivati */
const SEC = D.sec, ORDER = D.order, CHS = D.chapters;
const CHBY = {}; CHS.forEach(c => { CHBY[c.n] = c; });
const CASE = {}; ORDER.forEach(n => SEC[n].c.forEach(c => { CASE[c.i] = { c, s: n }; }));
const OPEN = {}; D.open.forEach(o => { OPEN[o.i] = o; });
const LVL = ['', 'Base', 'Standard', 'Impegnativo'], KIND = { vf: 'Vero o falso', mc: 'Risposta multipla' };
const PRL = { fondamentale: 'Fondamentale', frequente: 'Frequente', occasionale: 'Occasionale', base: 'Mai chiesta da sola' };
const PRC = { fondamentale: 'f', frequente: 'q', occasionale: 'o', base: 'b' };
const PW = { fondamentale: 3, frequente: 2, occasionale: 1, base: 0 };
const NDAYS = D.esame.days;
const PTS = { old: { vf: 2, mc: 3 }, nuovo: { vf: 1, mc: 3 } };
const secTitle = n => fx(SEC[n].t);
const secPlain = n => plain(SEC[n].t);

/* ---------------------------------------------------------------- stato e salvataggio */
const KEY = 'analisi2-manuale-v1';
const blank = () => ({ rd: {}, kn: {}, cd: {}, op: {}, pm: 'studio', mode: 'old', exam: '', last: '', log: {}, upd: 0, rst: 0 });
let S = blank();
try { const s = JSON.parse(localStorage.getItem(KEY) || 'null'); if (s && typeof s === 'object') S = Object.assign(blank(), s); } catch (e) { /* niente memoria locale */ }
const CLOUD = { db: null, path: '', timer: 0 };
const syncEl = $('#sync');
const setSync = t => { syncEl.textContent = t; };
function save() {
  S.upd = Date.now();
  try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { /* ignora */ }
  if (CLOUD.db) { clearTimeout(CLOUD.timer); CLOUD.timer = setTimeout(push, 1500); } else if (!CLOUD.tried) setSync('Salvato in questo browser');
}
const withTimeout = (p, ms) => Promise.race([p, new Promise((_, rej) => setTimeout(() => rej(new Error('timeout')), ms || 10000))]);
async function push() {
  setSync('Salvataggio…');
  try { await withTimeout(CLOUD.db.doc(CLOUD.path).set({ json: JSON.stringify(S), updatedAt: S.upd })); setSync('Salvato nel tuo account'); }
  catch (e) { setSync('Salvato in questo browser'); }
}
/* Unisce due copie: i passi fatti non si perdono mai; per lo stesso passo vince la copia più recente. */
function merge(a, b) {
  if ((a.rst || 0) > (b.upd || 0)) return a;
  if ((b.rst || 0) > (a.upd || 0)) return b;
  const nw = (a.upd || 0) >= (b.upd || 0) ? a : b, old = nw === a ? b : a;
  const out = Object.assign(blank(), old, nw);
  ['rd', 'kn', 'cd', 'op'].forEach(m => { out[m] = Object.assign({}, old[m], nw[m]); });
  out.log = {};
  new Set([...Object.keys(a.log || {}), ...Object.keys(b.log || {})]).forEach(d => { out.log[d] = Math.max((a.log || {})[d] || 0, (b.log || {})[d] || 0); });
  out.upd = Math.max(a.upd || 0, b.upd || 0);
  return out;
}
async function cloud() {
  CLOUD.tried = true;
  if (!window.claude || typeof window.claude.use !== 'function') { setSync('Salvato in questo browser'); return; }
  try {
    const [db, user] = await Promise.all([window.claude.use('db'), window.claude.use('user')]);
    const uid = db && user ? await user.id() : null;
    if (!db || !uid) { setSync('Salvato in questo browser'); return; }
    CLOUD.db = db; CLOUD.path = 'data/users/' + uid + '/manuale';
    setSync('Collegamento all’account…');
    const snap = await withTimeout(db.doc(CLOUD.path).get());
    const remote = snap.exists ? JSON.parse(snap.data().json || 'null') : null;
    if (remote) {
      const m = merge(S, remote);
      const changed = JSON.stringify(m) !== JSON.stringify(S);
      S = m;
      try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { /* ignora */ }
      if (changed) render(true);
      if (JSON.stringify(m) !== JSON.stringify(remote)) await push(); else setSync('Salvato nel tuo account');
    } else if (S.upd) await push(); else setSync('Salvato nel tuo account');
  } catch (e) { setSync('Salvato in questo browser'); }
}

/* ---------------------------------------------------------------- progressi */
const stOf = (m, id) => S[m][id] || 0;
const itemsOf = n => [['rd', n]].concat(SEC[n].k.map(k => ['kn', k]), SEC[n].c.map(c => ['cd', c.i]));
function prog(n) {
  const it = itemsOf(n); let d = 0, r = 0;
  it.forEach(([m, id]) => { const v = S[m][id]; if (v === 'ok') d++; else if (v === 'rev') r++; });
  return { d, t: it.length, r };
}
function totals() {
  let d = 0, t = 0, full = 0, cases = 0, stm = 0, rev = 0;
  ORDER.forEach(n => { const p = prog(n); d += p.d; t += p.t; rev += p.r; if (p.d === p.t) full++; });
  Object.keys(CASE).forEach(i => { if (S.cd[i] === 'ok') cases++; });
  Object.keys(TH).forEach(k => { if (S.kn[k] === 'ok') stm++; });
  Object.keys(OPEN).forEach(i => { if (S.op[i] === 'rev') rev++; });
  return { d, t, full, cases, stm, rev, pct: Math.floor(100 * d / t) };
}
const secState = n => { const p = prog(n); return p.d === p.t ? 'done' : p.d || p.r ? 'part' : 'new'; };
function chProg(c) { let d = 0, t = 0; c.secs.forEach(n => { const p = prog(n); d += p.d; t += p.t; }); return { d, t }; }
function streak() {
  let n = 0; const d = todayD();
  if (!S.log[isoOf(d)]) d.setDate(d.getDate() - 1);
  while (S.log[isoOf(d)]) { n++; d.setDate(d.getDate() - 1); }
  return n;
}
const bump = () => { const k = isoOf(todayD()); S.log[k] = (S.log[k] || 0) + 1; };
const secOf = (m, id) => m === 'rd' ? id : m === 'kn' ? TH[id].s : m === 'cd' ? CASE[id].s : '';

/* ---------------------------------------------------------------- tema, indice laterale, avvisi */
const THEME_KEY = 'a2m-theme';
function applyTheme(t) {
  if (t === 'light' || t === 'dark') document.documentElement.dataset.theme = t; else delete document.documentElement.dataset.theme;
  $$('[data-theme-label]').forEach(el => { el.textContent = 'Tema: ' + (t === 'light' ? 'chiaro' : t === 'dark' ? 'scuro' : 'automatico'); });
}
let theme = 'auto';
try { theme = localStorage.getItem(THEME_KEY) || 'auto'; } catch (e) { /* ignora */ }
applyTheme(theme);
$$('[data-theme-toggle]').forEach(b => b.addEventListener('click', () => {
  theme = theme === 'auto' ? 'dark' : theme === 'dark' ? 'light' : 'auto';
  try { localStorage.setItem(THEME_KEY, theme); } catch (e) { /* ignora */ }
  applyTheme(theme);
}));
const side = $('#toc'), scrim = $('#scrim'), tocOpen = $('#tocOpen');
function drawer(open) {
  side.classList.toggle('open', open); scrim.hidden = !open; tocOpen.setAttribute('aria-expanded', open);
  if (open) { const cur = $('.nc.cur', side) || $('.cur', side); if (cur) cur.scrollIntoView({ block: 'center' }); }
}
tocOpen.addEventListener('click', () => drawer(true));
$('#tocClose').addEventListener('click', () => drawer(false));
scrim.addEventListener('click', () => drawer(false));
document.addEventListener('keydown', e => { if (e.key === 'Escape') drawer(false); });
let toastT = 0;
function toast(html, ms) {
  const t = $('#toast'); t.innerHTML = html; t.classList.add('on');
  clearTimeout(toastT); toastT = setTimeout(() => t.classList.remove('on'), ms || 5200);
}
const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---------------------------------------------------------------- percorso (hash) */
function parseRoute() {
  let h = location.hash.replace(/^#\/?/, '');
  try { h = decodeURIComponent(h); } catch (e) { /* ignora */ }
  const p = h.split('/');
  if (p[0] === 's' && SEC[p[1]]) return { kind: 's', n: p[1], a: p[2] || '' };
  if (p[0] === 'c' && CHBY[p[1]]) return { kind: 'c', n: +p[1] };
  if (['esame', 'aperte', 'formulario', 'kit', 'rivedi'].includes(p[0])) return { kind: p[0] };
  if (p[0] === 'cerca') return { kind: 'cerca', q: p.slice(1).join('/') };
  return { kind: 'home' };
}
let CUR = { kind: 'home' };
const href = r => r.kind === 'home' ? '#/' : r.kind === 's' ? '#/s/' + r.n : r.kind === 'c' ? '#/c/' + r.n : '#/' + r.kind;

/* ---------------------------------------------------------------- indice */
function navHTML() {
  $('#navTop').innerHTML = [['home', 'Oggi', '#/'], ['esame', 'L’esame', '#/esame']].map(([k, t, h]) =>
    '<li><a href="' + h + '"' + (CUR.kind === k ? ' class="cur" aria-current="page"' : '') + '>' + t + '</a></li>').join('');
  $('#nav').innerHTML = CHS.map(c => {
    const p = chProg(c), cur = (CUR.kind === 'c' && CUR.n === c.n) || (CUR.kind === 's' && SEC[CUR.n].ch === c.n);
    const subs = c.secs.map(n => {
      const s = SEC[n], on = CUR.kind === 's' && CUR.n === n;
      return '<li><a href="#/s/' + n + '"' + (on ? ' class="on" aria-current="page"' : '') + '><span class="st ' + secState(n) + '" role="img" aria-label="' + ({ done: 'completata', part: 'iniziata', new: 'da fare' })[secState(n)] + '"></span><span>' + n + '</span><span>' + secTitle(n)
        + (s.pr === 'fondamentale' ? '<i class="pr f" title="Fondamentale"></i>' : s.pr === 'frequente' ? '<i class="pr q" title="Frequente"></i>' : '') + '</span></a></li>';
    }).join('');
    return '<li class="nc' + (cur ? ' cur' : '') + (p.d === p.t ? ' full' : '') + '" data-ch="' + c.n + '"><a class="nch" href="#/c/' + c.n + '"><b>' + c.n + '</b><span>' + fx(c.short) + '</span><span class="cn2">' + p.d + '/' + p.t + '</span></a><ol>' + subs + '</ol></li>';
  }).join('');
  const rev = totals().rev;
  $('#navTools').innerHTML = [['aperte', 'Teoria aperta'], ['formulario', 'Formulario'], ['kit', 'Controesempi'], ['rivedi', 'Da rivedere']].map(([k, t]) =>
    '<li><a href="#/' + k + '"' + (CUR.kind === k ? ' class="cur" aria-current="page"' : '') + '>' + t + (k === 'rivedi' && rev ? '<span class="cnt">' + rev + '</span>' : '') + '</a></li>').join('');
  markOverflow($('#nav'));
}
function topBar() {
  const T = totals();
  $('#prog').style.width = T.pct + '%';
  let w = 'Manuale di Analisi 2';
  if (CUR.kind === 's') w = '<b>' + CUR.n + '</b>' + secTitle(CUR.n);
  else if (CUR.kind === 'c') w = '<b>' + CUR.n + '</b>' + fx(CHBY[CUR.n].short);
  else if (CUR.kind !== 'home') w = ({ esame: 'L’esame', aperte: 'Teoria aperta', formulario: 'Formulario', kit: 'Controesempi', rivedi: 'Da rivedere', cerca: 'Cerca' })[CUR.kind];
  $('#where').innerHTML = w;
  document.title = (CUR.kind === 's' ? CUR.n + ' ' + secPlain(CUR.n) + ' · ' : '') + 'Manuale di Analisi 2';
  const bar = $('#bar');
  document.documentElement.style.setProperty('--barh', (bar.offsetHeight || 0) + 'px');
}
function chrome() {
  navHTML(); topBar();
  if (CUR.kind === 's') { paintPills(); }
}

/* ---------------------------------------------------------------- bottoni di stato */
function stBtns(m, id, okLabel) {
  const v = stOf(m, id);
  return '<span class="st2" role="group" aria-label="Il tuo stato"><button type="button" data-m="' + m + '" data-id="' + esc(id) + '" data-v="ok" aria-pressed="' + (v === 'ok') + '">' + okLabel + '</button>'
    + '<button type="button" data-m="' + m + '" data-id="' + esc(id) + '" data-v="rev" aria-pressed="' + (v === 'rev') + '">Da rivedere</button></span>';
}
function setSt(m, id, v, silent) {
  const sec = secOf(m, id), before = sec ? prog(sec) : null, ch = sec ? SEC[sec].ch : 0;
  const cb = ch ? chProg(CHBY[ch]) : null;
  const cur = S[m][id] || 0;
  S[m][id] = silent ? v : (cur === v ? 0 : v);
  if (S[m][id] === 'ok') bump();
  save(); paint(m, id); chrome();
  if (sec) {
    const a = prog(sec);
    if (S[m][id] === 'ok' && a.d === a.t && before.d < before.t) {
      const ca = chProg(CHBY[ch]);
      const nxt = ORDER[ORDER.indexOf(sec) + 1];
      if (ca.d === ca.t && cb.d < cb.t) toast('Capitolo ' + ch + ' completato. Ottimo lavoro.' + (nxt ? ' <a href="#/s/' + nxt + '">Avanti: ' + nxt + '</a>' : ''), 7000);
      else toast('Sezione ' + sec + ' completata.' + (nxt ? ' <a href="#/s/' + nxt + '">Avanti: ' + nxt + '</a>' : ''), 6000);
    }
  }
  return S[m][id];
}
function paint(m, id) {
  const v = S[m][id] || 0;
  $$('.st2 button[data-m="' + m + '"]').filter(b => b.dataset.id === id).forEach(b => {
    b.setAttribute('aria-pressed', v === b.dataset.v);
    if (v === b.dataset.v && !reduce()) { b.classList.remove('pop'); void b.offsetWidth; b.classList.add('pop'); }
    const card = b.closest('.cs, .kc, .oq');
    if (card) { card.classList.toggle('ok', v === 'ok'); card.classList.toggle('rev', v === 'rev'); }
  });
  if (m === 'rd') { const c = $('[data-rd]'); if (c) c.checked = v === 'ok'; }
}

/* ---------------------------------------------------------------- casi d'esame e enunciati */
function solHTML(c) {
  let h = c.idea ? '<p class="idea"><b>Come si imposta.</b> ' + fx(c.idea) + '</p>' : '';
  h += '<ol class="cst">' + c.st.map((x, i) => '<li>' + fx(x) + (c.n[i] ? '<p class="why"><b>Perché.</b> ' + fx(c.n[i]) + '</p>' : '') + '</li>').join('') + '</ol>';
  h += '<p class="res">' + fx(c.res) + '</p>'
    + '<div class="remember"><b>Da ricordare</b><p>' + fx(c.r) + '</p></div>'
    + (c.trap ? '<p class="etrap"><b>Errore tipico.</b> ' + fx(c.trap) + '</p>' : '');
  if (c.tw.length) h += '<p class="twins"><b>Stesso tipo, altri dati:</b> uscito anche ' + c.tw.map(esc).join('; ') + '. Il metodo è identico.</p>';
  if (c.th.length) h += '<p class="ctheory"><span>Teoria usata:</span> ' + c.th.map((k, i) => '<button type="button" class="tc" data-t="' + esc(k) + '"><b>' + (i + 1) + '</b>' + esc(TH[k].n) + '</button>').join(' ') + '</p>';
  return h;
}
function ansHTML(c, rip) {
  const opts = c.k === 'vf' ? [['V', 'Vero', 'V'], ['F', 'Falso', 'F']] : c.o.map((o, i) => [String(i + 1), fx(o), String(i + 1)]);
  return '<div class="answers' + (c.k === 'vf' ? ' vf' : '') + (rip ? '' : ' done') + '" role="group" aria-label="Risposta">' + opts.map(([v, label, mark]) =>
    '<button type="button" class="opt' + (!rip && String(c.a) === v ? ' right' : '') + '" data-ans="' + v + '"' + (rip ? '' : ' disabled') + '><span class="on">' + mark + '</span><span>' + label + '</span></button>').join('') + '</div>';
}
function caseCard(c, i, rip, open) {
  const v = stOf('cd', c.i), nq = c.ti.length + 1;
  return '<details class="cs' + (v === 'ok' ? ' ok' : v === 'rev' ? ' rev' : '') + '" id="c-' + c.i + '" data-c="' + c.i + '"' + (open ? ' open' : '') + '>'
    + '<summary><span class="cn">' + i + '</span><span class="ct">' + fx(c.t) + '</span><span class="cm"><span class="lv lv' + c.l + '">' + LVL[c.l] + '</span><span>' + KIND[c.k] + '</span><span>' + plural(nq, 'quesito reale', 'quesiti reali') + '</span></span></summary>'
    + '<div class="cb"><p class="recog"><b>Come lo riconosci.</b> ' + fx(c.w) + '</p>'
    + '<p class="srcl">Quesito reale · ' + esc(cap(c.src)) + '</p><div class="qbox">' + fx(c.q) + '</div>' + ansHTML(c, rip)
    + '<div class="verdict" data-verdict hidden></div>'
    + '<div class="sol"' + (rip ? ' hidden' : '') + '>' + solHTML(c) + '</div>'
    + '<div class="cact">' + (rip ? '<button type="button" class="btn" data-show>Mostra la soluzione</button>' : '<span></span>') + stBtns('cd', c.i, 'Capito') + '</div></div></details>';
}
function kCard(k, rip) {
  const t = TH[k], v = stOf('kn', k);
  return '<div class="kc' + (v === 'ok' ? ' ok' : v === 'rev' ? ' rev' : '') + '" id="k-' + esc(k) + '"><div class="kh"><b>' + esc(t.n) + '</b><small>' + (t.u ? 'citato in ' + plural(t.u, 'quesito reale', 'quesiti reali') : 'mai citato nei quesiti dei fogli') + '</small></div>'
    + '<div class="kbody"' + (rip ? ' hidden' : '') + '>' + fx(t.h) + '</div>'
    + '<div class="kact">' + (rip ? '<button type="button" class="btn sm" data-showk>Mostra l’enunciato</button>' : '') + stBtns('kn', k, 'Lo so') + '</div></div>';
}

/* ---------------------------------------------------------------- pagina sezione */
function statLine(s) {
  const x = s.x;
  if (!x) return 'Nei 33 fogli questa sezione non è mai stata chiesta da sola.';
  const kinds = [x.vf ? x.vf + ' Vero/Falso' : '', x.mc ? x.mc + (x.mc === 1 ? ' multipla' : ' multiple') : ''].filter(Boolean).join(' e ');
  return 'Nei 33 fogli: ' + plural(x.n, 'quesito', 'quesiti') + ' (' + kinds + ') in ' + x.p + ' prove su ' + NDAYS + '. Ultima volta: ' + dateIt(x.u) + '.';
}
function pillState(n) {
  const s = SEC[n], rd = stOf('rd', n) === 'ok';
  const k = s.k.length > 0 && s.k.every(x => S.kn[x] === 'ok');
  const e = s.c.length ? s.c.every(c => S.cd[c.i] === 'ok') : rd;
  return { t: rd, k, e };
}
function pillsHTML(n) {
  const s = SEC[n], st = pillState(n);
  const list = [['t', 'Teoria']].concat(s.k.length ? [['k', 'Da sapere']] : [], [['e', 'All’esame']]);
  return list.map(([id, label], i) => '<button type="button" class="pill' + (st[id] ? ' done' : '') + '" data-step="' + id + '"><i>' + (i + 1) + '</i>' + label + '</button>').join('');
}
function paintPills() { const el = $('.pills'); if (!el) return; const on = $('.pill.on', el); const id = on ? on.dataset.step : 't'; el.innerHTML = pillsHTML(CUR.n); const b = $('.pill[data-step="' + id + '"]', el); if (b) b.classList.add('on'); }
function viewSection(n) {
  const s = SEC[n], c = CHBY[s.ch], rip = S.pm === 'ripasso', i = ORDER.indexOf(n);
  const prev = ORDER[i - 1], next = ORDER[i + 1];
  const firstTodo = s.c.findIndex(x => S.cd[x.i] !== 'ok');
  let h = '<article class="sp" data-s="' + n + '"><header><p class="crumb"><a href="#/c/' + c.n + '">Capitolo ' + c.n + ' · ' + fx(c.short) + '</a></p>'
    + '<h1><span class="sn">' + n + '</span>' + secTitle(n) + '</h1>'
    + '<p class="sstat"><span class="badge ' + PRC[s.pr] + '">' + PRL[s.pr] + '</span>' + esc(statLine(s)) + '</p></header>'
    + '<div class="stepbar"><div class="pills">' + pillsHTML(n) + '</div></div>';
  const modeSeg = '<div class="seg" role="group" aria-label="Modo di studio"><button type="button" data-pm="studio" aria-pressed="' + !rip + '">Studio</button><button type="button" data-pm="ripasso" aria-pressed="' + rip + '">Ripasso</button></div>';
  // 1. teoria
  h += '<section class="step" id="st-t" data-step="t"><h2>Teoria</h2>' + (s.b ? '<div class="brief"><b>In breve</b>' + fx(s.b) + '</div>' : '') + fx(s.h)
    + '<div class="stepend"><label class="chk"><input type="checkbox" data-rd="' + n + '"' + (stOf('rd', n) === 'ok' ? ' checked' : '') + '> Ho letto e capito la teoria</label>'
    + '<button type="button" class="btn pri" data-go="' + (s.k.length ? 'k' : 'e') + '">Avanti: ' + (s.k.length ? 'Da sapere' : 'All’esame') + '</button></div></section>';
  // 2. enunciati
  if (s.k.length) {
    h += '<section class="step" id="st-k" data-step="k"><div class="step-h"><h2>Da sapere</h2>' + modeSeg + '</div><p class="hint">' + (rip ? 'Prova a dire l’enunciato a voce, poi aprilo e controlla. ' : 'Gli enunciati esatti che i quesiti dei fogli richiamano. ') + 'In cima quelli più usati.</p>'
      + s.k.map(k => kCard(k, rip)).join('')
      + '<div class="stepend"><span></span><button type="button" class="btn pri" data-go="e">Avanti: All’esame</button></div></section>';
  }
  // 3. all'esame
  h += '<section class="step" id="st-e" data-step="e"><div class="step-h"><h2>All’esame</h2>' + (s.c.length ? modeSeg : '') + '</div>';
  if (s.c.length) {
    h += '<p class="hint">' + esc(statLine(s)) + ' Qui sotto, un caso per ogni tipo di quesito uscito: dal più semplice al più impegnativo. '
      + (rip ? 'Scegli tu la risposta: la soluzione si apre dopo, con il perché di ogni passo.' : 'Le soluzioni sono già aperte, con il perché di ogni passo: leggile una volta, poi passa a «Ripasso».') + '</p>'
      + '<div class="cases-h"><span class="blockp" style="margin:0">' + plural(s.c.length, 'caso', 'casi') + ' · ' + plural(s.x ? s.x.n : 0, 'quesito reale', 'quesiti reali') + '</span><span class="bulk"><button type="button" class="btn sm" data-all="open">Apri tutti</button><button type="button" class="btn sm" data-all="close">Chiudi tutti</button></span></div>'
      + s.c.map((x, j) => caseCard(x, j + 1, rip, !rip && j === Math.max(0, firstTodo))).join('');
  } else {
    h += '<p class="nofig">Nei 33 fogli nessun quesito chiede questa sezione da sola. Leggi la teoria e passa oltre: ha senso tornarci solo dopo aver sistemato le sezioni fondamentali.</p>';
  }
  if (s.use.length) {
    const seen = new Set(), links = [];
    s.use.forEach(id => { const cs = CASE[id]; if (cs && !seen.has(id) && links.length < 6) { seen.add(id); links.push('<a href="#/s/' + cs.s + '/' + id + '">' + cs.s + ' · ' + fx(cs.c.t) + '</a>'); } });
    h += '<p class="use"><b>La sua teoria serve anche qui:</b> ' + links.join(' ') + (s.use.length > links.length ? ' e altri ' + (s.use.length - links.length) : '') + '</p>';
  }
  h += '</section>';
  h += '<nav class="pn" aria-label="Sezioni vicine">' + (prev ? '<a href="#/s/' + prev + '"><small>Sezione precedente</small><b>' + prev + ' ' + secTitle(prev) + '</b></a>' : '<span></span>')
    + (next ? '<a class="next" href="#/s/' + next + '"><small>Sezione successiva</small><b>' + next + ' ' + secTitle(next) + '</b></a>' : '') + '</nav></article>';
  return h;
}
let spy = null;
function setupSpy() {
  if (spy) spy.disconnect();
  spy = null;
  if (!('IntersectionObserver' in window)) return;
  const steps = $$('.step[data-step]');
  const mark = id => $$('.pill').forEach(p => p.classList.toggle('on', p.dataset.step === id));
  spy = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) mark(e.target.dataset.step); }), { rootMargin: '-25% 0px -65% 0px' });
  steps.forEach(s => spy.observe(s));
  mark('t');
}
function goStep(id) {
  const el = document.getElementById('st-' + id); if (!el) return;
  const off = ($('.stepbar') ? $('.stepbar').offsetHeight : 0) + (parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--barh')) || 0) + 8;
  window.scrollTo({ top: el.getBoundingClientRect().top + scrollY - off, behavior: reduce() ? 'auto' : 'smooth' });
}
function openCase(id) {
  const el = document.getElementById('c-' + id); if (!el) return;
  el.open = true;
  const off = ($('.stepbar') ? $('.stepbar').offsetHeight : 0) + (parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--barh')) || 0) + 8;
  window.scrollTo({ top: el.getBoundingClientRect().top + scrollY - off, behavior: reduce() ? 'auto' : 'smooth' });
  markOverflow(el);
}

/* ---------------------------------------------------------------- capitolo e home */
function priBadge(s) { return '<span class="badge ' + PRC[s.pr] + '">' + PRL[s.pr] + '</span>'; }
function viewChapter(n) {
  const c = CHBY[n], w = String(c.w).replace('.', ',');
  const list = c.secs.map(m => {
    const s = SEC[m], p = prog(m), pct = Math.round(100 * p.d / p.t);
    return '<li><a href="#/s/' + m + '" class="' + (p.d === p.t ? 'done' : '') + '"><span class="sn">' + m + '</span><span class="stt">' + secTitle(m) + '</span>'
      + '<span class="sm">' + (s.x ? plural(s.x.n, 'quesito reale', 'quesiti reali') + ' nei fogli' : 'mai chiesta da sola') + ' · ' + plural(s.c.length, 'caso', 'casi') + '</span>'
      + '<span class="sb">' + priBadge(s) + '<span class="pbar" role="img" aria-label="' + p.d + ' passi su ' + p.t + '"><i style="--p:' + pct + '%"></i></span></span></a></li>';
  }).join('');
  return '<article class="chapter" id="cap-' + n + '"><header class="ch-head"><div class="ch-num" aria-hidden="true">' + n + '</div><div class="ch-ttl"><h2><span class="vh">Capitolo ' + n + '. </span>' + fx(c.t) + '</h2><p class="ch-lead">' + fx(c.lead) + '</p>'
    + (c.w ? '<p class="ch-meta">All’esame: in media ' + w + ' quesiti per prova su questo capitolo.</p>' : '') + '</div></header>'
    + (c.intro ? fx(c.intro) : '') + '<ol class="slist">' + list + '</ol></article>';
}
function sheetLabel(sh) {
  const mo = +sh.id.slice(5, 7), d = +sh.id.slice(8, 10), f = sh.id.slice(11).toUpperCase();
  if (/^Esempio/.test(sh.l)) return 'esempio ' + MON[mo - 1];
  return d + ' ' + MON[mo - 1] + (f ? ', fila ' + f : '');
}
function wallHTML() {
  const P = PTS[S.mode === 'nuovo' ? 'nuovo' : 'old'];
  let pass = 0, year = '', rows = '';
  D.sheets.forEach(sh => {
    let e = 0;
    const cells = sh.q.map(([k, ci, id], i) => {
      const p = P[k], v = S.cd[ci];
      if (v === 'ok') e += p;
      return { k, ci, p, v, n: i + 1 };
    });
    const ok = e >= 16; if (ok) pass++;
    const y = sh.id.slice(0, 4);
    if (y !== year) { year = y; rows += '<div class="wyear">' + y + '</div>'; }
    cells.sort((a, b) => ((b.v === 'ok') - (a.v === 'ok')) || (a.n - b.n));
    rows += '<div class="wrow' + (ok ? ' pass' : '') + '"><span class="lab">' + esc(sheetLabel(sh)) + '</span><div class="trk">'
      + cells.map(c => '<a class="cell ' + c.k + (c.v === 'ok' ? ' k' : c.v === 'rev' ? ' rv' : '') + '" style="width:' + (c.p / 33 * 100) + '%" href="#/s/' + CASE[c.ci].s + '/' + c.ci + '" title="n. ' + c.n + ': ' + esc(plain(CASE[c.ci].c.t)) + (c.v === 'ok' ? ' (capito)' : '') + '" aria-label="Quesito ' + c.n + ': ' + esc(plain(CASE[c.ci].c.t)) + '"></a>').join('')
      + '</div><span class="sc">' + e + '</span></div>';
  });
  return { pass, html: rows };
}
function viewHome() {
  const T = totals(), w = wallHTML();
  const chm = CHS.map(c => { const p = chProg(c); return '<i style="--p:' + Math.round(100 * p.d / p.t) + '%" title="Capitolo ' + c.n + '"></i>'; }).join('');
  // consigli: prima ciò che hai iniziato, poi cio' che rende di più all'esame
  const todo = ORDER.filter(n => { const p = prog(n); return p.d < p.t; });
  const score = n => { const s = SEC[n], p = prog(n); return (s.x ? s.x.per : 0.01) * (1 - p.d / p.t); };
  const ranked = todo.slice().sort((a, b) => score(b) - score(a));
  const picks = [];
  if (S.last && SEC[S.last] && todo.includes(S.last)) picks.push(S.last);
  ranked.forEach(n => { if (picks.length < 3 && !picks.includes(n)) picks.push(n); });
  const go = (n, i) => { const s = SEC[n], p = prog(n); return '<a class="go' + (i === 0 ? ' first' : '') + '" href="#/s/' + n + '"><small>' + (i === 0 && n === S.last ? 'Riprendi da qui' : i === 0 ? 'Da fare adesso' : 'Poi') + ' · ' + PRL[s.pr] + '</small><b>' + n + ' ' + secTitle(n) + '</b><em>' + (p.d ? 'Hai fatto ' + p.d + ' passi su ' + p.t + '.' : s.x ? plural(s.x.n, 'quesito reale', 'quesiti reali') + ' nei fogli, ' + plural(s.c.length, 'caso', 'casi') + '.' : 'Solo teoria: nei fogli non è mai uscita da sola.') + '</em><span class="arr">' + (p.d ? 'Continua' : 'Inizia') + '</span></a>'; };
  const sd = S.exam && /^\d{4}-\d{2}-\d{2}$/.test(S.exam) ? S.exam : '';
  let examTxt = '';
  if (sd) {
    const days = Math.round((new Date(sd + 'T00:00:00') - todayD()) / 864e5), rem = todo.length;
    examTxt = days < 0 ? 'La data è passata: aggiornala.' : days === 0 ? '<b>Lo scritto è oggi.</b> In bocca al lupo.'
      : '<b>Mancano ' + plural(days, 'giorno', 'giorni') + '.</b> ' + (rem ? 'Ti restano ' + plural(rem, 'sezione', 'sezioni') + ' da completare: a questo ritmo servono circa ' + fmt(rem / days) + ' sezioni al giorno. Parti da quelle fondamentali.' : 'Hai completato tutte le sezioni: ora Ripasso e fogli veri.');
  }
  const stk = streak();
  return '<div class="home"><header class="home-h"><p class="kick">Il tuo manuale</p>'
    + '<div class="big"><b>' + T.pct + '<small>%</small></b><span>del programma fatto: ' + plural(T.full, 'sezione completa', 'sezioni complete') + ' su ' + ORDER.length + '.</span></div>'
    + '<div class="meter" role="img" aria-label="Progresso per capitolo">' + chm + '</div>'
    + '<div class="today">' + (picks.length ? picks.map(go).join('') : '<p class="empty">Hai completato ogni sezione. Rifai i casi in modo «Ripasso» e controlla la pagina «Da rivedere».</p>') + '</div>'
    + '<div class="stats"><div class="stat"><b>' + T.cases + '<small>/' + Object.keys(CASE).length + '</small></b><span>casi d’esame capiti</span></div><div class="stat"><b>' + T.stm + '<small>/' + Object.keys(TH).length + '</small></b><span>enunciati che sai</span></div>'
    + '<div class="stat"><b>' + stk + '</b><span>' + (stk === 1 ? 'giorno di fila' : 'giorni di fila') + ' di studio</span></div><div class="stat"><b>' + T.rev + '</b><span><a href="#/rivedi">cose da rivedere</a></span></div></div>'
    + '<p class="blockp" style="margin-top:-1.4rem">Un passo è leggere la teoria di una sezione, sapere un enunciato o capire un caso d’esame. Sono ' + T.t + ' in tutto.</p></header>'
    + '<h2 class="blockh">Il programma</h2><p class="blockp">Dieci capitoli. Il numero grande è il capitolo; la barra dice quanto ne hai fatto.</p>'
    + '<div class="chg">' + CHS.map(c => { const p = chProg(c); return '<a class="chc' + (p.d === p.t ? ' full' : '') + '" href="#/c/' + c.n + '"><span class="n">' + c.n + '</span><b>' + fx(c.short) + '</b><small>' + p.d + ' passi su ' + p.t + '</small><span class="bar2"><i style="--p:' + Math.round(100 * p.d / p.t) + '%"></i></span></a>'; }).join('') + '</div>'
    + '<h2 class="blockh">La tua data</h2><div class="examc"><label for="exd">Data dello scritto</label><input type="date" id="exd" value="' + sd + '" min="' + isoOf(todayD()) + '"><p id="exn">' + (examTxt || 'Scrivila e ti dico il ritmo da tenere.') + '</p></div>'
    + '<div class="wide"><h2 class="blockh">I fogli veri</h2><p class="blockp">Ogni riga è un foglio dello scritto, ogni casella un suo quesito. Si colora quando hai capito il caso che lo spiega. La linea tratteggiata è la soglia dei 16 punti.</p>'
    + '<div class="wall"><div class="wall-top"><p class="wall-sum">Con quello che hai capito avresti superato <b>' + w.pass + '</b> fogli su ' + D.sheets.length + '.</p><div class="seg" role="group" aria-label="Punteggio dei Vero/Falso"><button type="button" data-mode="old" aria-pressed="' + (S.mode !== 'nuovo') + '">Vero/Falso +2</button><button type="button" data-mode="nuovo" aria-pressed="' + (S.mode === 'nuovo') + '">Vero/Falso +1</button></div></div>'
    + w.html + '<p class="legend"><span><i class="k"></i>quesito che sai fare</span><span><i class="v"></i>Vero/Falso (metà larghezza di una multipla)</span><span><i></i>non ancora</span></p></div></div></div>';
}

/* ---------------------------------------------------------------- l'esame */
function calcHTML() {
  return '<div class="calc"><h4>Quanto fai?</h4><div class="seg modes" role="group" aria-label="Regole"><button type="button" data-cm="old" aria-pressed="true">Vero/Falso +2</button><button type="button" data-cm="nuovo" aria-pressed="false">Vero/Falso +1</button></div>'
    + '<div class="grid"><label>Vero/Falso giusti (su 6)<input type="number" min="0" max="6" value="3" inputmode="numeric" data-ci="vg"></label><label>Vero/Falso sbagliati<input type="number" min="0" max="6" value="0" inputmode="numeric" data-ci="vs"></label>'
    + '<label>Multiple giuste (su 7)<input type="number" min="0" max="7" value="3" inputmode="numeric" data-ci="mg"></label><label>Multiple sbagliate<input type="number" min="0" max="7" value="0" inputmode="numeric" data-ci="ms"></label></div>'
    + '<p class="res2" id="calcOut" role="status"></p></div>';
}
function calcUpdate() {
  const box = $('.calc'); if (!box) return;
  const g = k => Math.max(0, parseInt($('[data-ci="' + k + '"]', box).value, 10) || 0);
  const nuovo = $('[data-cm="nuovo"]', box).getAttribute('aria-pressed') === 'true';
  const vg = Math.min(6, g('vg')), vs = Math.min(6 - vg, g('vs')), mg = Math.min(7, g('mg')), ms = Math.min(7 - mg, g('ms'));
  const vp = nuovo ? 1 : 2, tot = vg * vp - vs + mg * 3 - ms, out = $('#calcOut');
  out.className = 'res2' + (tot >= 16 ? ' pass' : '');
  out.innerHTML = '<b>' + tot.toString().replace('-', '−') + '</b>' + (tot >= 16 ? 'punti: sopra la soglia di 16.' : 'punti: ne mancano ' + (16 - tot) + ' per arrivare a 16.')
    + ' <small>(' + vg + '×' + vp + ' − ' + vs + ' + ' + mg + '×3 − ' + ms + ')</small>';
}
function answersHTML() {
  const A = D.esame.answers, pct = Math.round(A.fourNone / A.four * 100);
  return '<div class="facts"><div><b>' + A.vfTrue + ' su ' + A.vf + '</b><span>Vero/Falso con risposta «Vero». Vero e Falso si dividono quasi a metà: nessuno dei due è la risposta di default.</span></div>'
    + '<div><b>' + pct + '%</b><span>delle multiple da giugno 2024 in poi ha come risposta «Nessuna delle precedenti» (' + A.fourNone + ' su ' + A.four + ').</span></div>'
    + '<div><b>' + A.fiveNone + ' su ' + A.five + '</b><span>nei fogli 2023 e d’inizio 2024, con cinque opzioni: lì «Nessuna» non era quasi mai la risposta giusta.</span></div></div>';
}
function programHTML() {
  const mx = Math.max.apply(null, Object.values(D.esame.ch).map(c => c.per));
  const never = ORDER.filter(n => !SEC[n].x);
  return '<div class="prog">' + CHS.map(c => {
    const e = D.esame.ch[c.n];
    return '<div class="pch"><div class="pch-h"><span class="n">' + c.n + '</span><b>' + fx(c.short) + '</b><small>' + plural(e.n, 'quesito', 'quesiti') + ' · ' + e.prove + ' prove su ' + NDAYS + '</small></div>'
      + '<div class="wbar" title="quesiti per prova: ' + fmt(e.per) + '"><i style="width:' + Math.round(100 * e.per / mx) + '%"></i></div>'
      + '<p class="blockp" style="margin:-.2rem 0 .6rem">In media ' + fmt(e.per) + ' quesiti per prova.</p>'
      + '<div class="chips">' + c.secs.map(n => '<a class="chip ' + PRC[SEC[n].pr] + (secState(n) === 'done' ? ' d' : '') + '" href="#/s/' + n + '" title="' + esc(PRL[SEC[n].pr]) + '"><span class="sn">' + n + '</span>' + secTitle(n) + '</a>').join('') + '</div></div>';
  }).join('') + '</div><p class="legend2"><span><span class="chip f" style="min-height:0;padding:.05rem .4rem">rosso</span> fondamentale: quasi a ogni prova</span><span><span class="chip q" style="min-height:0;padding:.05rem .4rem">ambra</span> frequente</span><span><span class="chip" style="min-height:0;padding:.05rem .4rem">neutro</span> occasionale</span><span><span class="chip b" style="min-height:0;padding:.05rem .4rem">tratteggio</span> mai chiesta da sola (' + never.length + ' sezioni)</span></p>';
}
function viewExam() {
  const html = fx(D.esameHtml)
    .replace('<p>@@calc@@</p>', calcHTML()).replace('<p>@@risposte@@</p>', answersHTML()).replace('<p>@@programma@@</p>', programHTML());
  return '<article class="xp">' + html + '</article>';
}

/* ---------------------------------------------------------------- teoria aperta, formulario, controesempi, da rivedere */
function viewOpen() {
  const rip = S.pm === 'ripasso';
  let h = '<article class="pg"><h1>Teoria aperta</h1><p class="lead">Le ' + D.open.length + ' domande di teoria del corso. Rispondi a voce o per iscritto, poi apri la risposta modello e controlla i punti: ipotesi, tesi, un esempio.</p>', ch = 0;
  D.open.forEach(o => {
    if (o.ch !== ch) { ch = o.ch; h += '<h2 class="chh">Capitolo ' + ch + ' · ' + fx(CHBY[ch].short) + '</h2>'; }
    const v = stOf('op', o.i);
    h += '<div class="oq' + (v === 'ok' ? ' ok' : v === 'rev' ? ' rev' : '') + '" id="o-' + esc(o.i) + '"><div class="qt">' + fx(o.q) + '</div>'
      + '<div class="at" hidden>' + fx(o.a) + (o.kc && o.kc.length ? '<p class="kc-h">Punti di controllo</p><ul class="kcl">' + o.kc.map(x => '<li>' + fx(x) + '</li>').join('') + '</ul>' : '') + '<p class="src">Sezione: <a href="#/s/' + o.s + '">' + o.s + ' ' + secTitle(o.s) + '</a></p></div>'
      + '<div class="cact"><button type="button" class="btn" data-showo>Mostra la risposta modello</button>' + stBtns('op', o.i, 'So rispondere') + '</div></div>';
  });
  return h + '</article>';
}
function viewSheet() {
  let h = '<article class="pg wide"><h1>Formulario</h1><p class="lead">Una tabella per capitolo: l’argomento e quello che devi avere sotto mano. Serve per il ripasso veloce, non per studiare: la spiegazione è nelle sezioni.</p>';
  CHS.forEach(c => {
    const rows = D.sheet[c.n]; if (!rows || !rows.length) return;
    h += '<h2 class="chh"><a href="#/c/' + c.n + '" style="text-decoration:none;color:inherit">Capitolo ' + c.n + ' · ' + fx(c.short) + '</a></h2><div class="tw"><table class="two"><thead><tr><th>Argomento</th><th>Da ricordare</th></tr></thead><tbody>'
      + rows.map(r => '<tr><td>' + fx(r[0]) + '</td><td>' + fx(r[1]) + '</td></tr>').join('') + '</tbody></table></div>';
  });
  return h + '</article>';
}
function viewKit() {
  return '<article class="pg"><h1>Controesempi</h1><p class="lead">Un Vero/Falso falso si smonta con un esempio solo, e negli appelli tornano sempre gli stessi. Impara questi: valgono molti punti.</p>'
    + '<div class="tw"><table class="two"><thead><tr><th>Se leggi…</th><th>…ricorda</th></tr></thead><tbody>' + D.kit.map(r => '<tr><td>' + fx(r[0]) + '</td><td>' + fx(r[1]) + '</td></tr>').join('') + '</tbody></table></div></article>';
}
function viewReview() {
  const cs = [], ks = [], os = [];
  ORDER.forEach(n => { SEC[n].c.forEach(c => { if (S.cd[c.i] === 'rev') cs.push(c); }); SEC[n].k.forEach(k => { if (S.kn[k] === 'rev') ks.push(k); }); });
  D.open.forEach(o => { if (S.op[o.i] === 'rev') os.push(o); });
  let h = '<article class="pg"><h1>Da rivedere</h1><p class="lead">Qui finisce quello che hai segnato «Da rivedere» e i casi in cui hai sbagliato la risposta in «Ripasso».</p>';
  if (!cs.length && !ks.length && !os.length) return h + '<p class="empty">Niente da rivedere, per ora. Quando in «Ripasso» sbagli una risposta, o tocchi «Da rivedere» su un caso, un enunciato o una domanda, lo trovi qui.</p></article>';
  if (cs.length) h += '<h2 class="chh">Casi d’esame (' + cs.length + ')</h2><ul class="rlist">' + cs.map(c => '<li><a href="#/s/' + CASE[c.i].s + '/' + c.i + '"><span class="sn">' + CASE[c.i].s + '</span><span>' + fx(c.t) + '<small>' + KIND[c.k] + ' · ' + LVL[c.l] + '</small></span></a></li>').join('') + '</ul>';
  if (ks.length) h += '<h2 class="chh">Enunciati (' + ks.length + ')</h2><ul class="rlist">' + ks.map(k => '<li><a href="#/s/' + TH[k].s + '/k"><span class="sn">' + TH[k].s + '</span><span>' + esc(TH[k].n) + '</span></a></li>').join('') + '</ul>';
  if (os.length) h += '<h2 class="chh">Teoria aperta (' + os.length + ')</h2><ul class="rlist">' + os.map(o => '<li><a href="#/aperte"><span class="sn">' + o.s + '</span><span>' + fx(o.t) + '</span></a></li>').join('') + '</ul>';
  return h + '</article>';
}

/* ---------------------------------------------------------------- ricerca */
let IDX = null;
function buildIdx() {
  IDX = [];
  ORDER.forEach(n => {
    const s = SEC[n];
    IDX.push({ r: 0, h: '#/s/' + n, n, t: secTitle(n), tx: plain(s.t) + ' ' + plain(s.b) + ' ' + plain(s.h), kind: 'Teoria' });
    s.c.forEach(c => IDX.push({ r: 1, h: '#/s/' + n + '/' + c.i, n, t: fx(c.t), tx: plain(c.t) + ' ' + plain(c.w) + ' ' + plain(c.q), kind: 'Caso d’esame' }));
  });
  Object.keys(TH).forEach(k => IDX.push({ r: 1, h: '#/s/' + TH[k].s + '/k', n: TH[k].s, t: esc(TH[k].n), tx: TH[k].n + ' ' + plain(TH[k].h), kind: 'Enunciato' }));
  D.open.forEach(o => IDX.push({ r: 2, h: '#/aperte', n: o.s, t: fx(o.t), tx: plain(o.q) + ' ' + plain(o.a), kind: 'Teoria aperta' }));
  D.kit.forEach(r => IDX.push({ r: 2, h: '#/kit', n: '', t: fx(r[0]), tx: plain(r[0]) + ' ' + plain(r[1]), kind: 'Controesempio' }));
  IDX.forEach(e => { e.nt = norm(e.tx); e.nh = norm(plain(e.t)); });
}
function viewSearch(q) {
  if (!IDX) buildIdx();
  const terms = norm(q).split(/\s+/).filter(t => t.length > 1);
  let h = '<article class="pg"><h1>Cerca</h1>';
  if (!terms.length) return h + '<p class="empty">Scrivi almeno due lettere nel campo di ricerca: cerco nel testo della teoria, nei casi d’esame, negli enunciati e nelle domande di teoria.</p></article>';
  const res = IDX.filter(e => terms.every(t => e.nt.includes(t))).map(e => ({ e, sc: terms.reduce((a, t) => a + (e.nh.includes(t) ? 10 : 0), 0) - e.r })).sort((a, b) => b.sc - a.sc).slice(0, 40);
  h += '<p class="lead">' + (res.length ? plural(res.length, 'risultato', 'risultati') + (res.length === 40 ? ' (i primi 40)' : '') + ' per “' + esc(q) + '”.' : 'Nessun risultato per “' + esc(q) + '”. Prova con una parola sola.') + '</p><ul class="rlist">';
  const hl = (txt) => { let s = esc(txt); terms.forEach(t => { s = s.replace(new RegExp('(' + t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'i'), '<mark>$1</mark>'); }); return s; };
  res.forEach(({ e }) => {
    const i = Math.max(0, e.nt.indexOf(terms[0])), from = Math.max(0, i - 50);
    h += '<li><a href="' + e.h + '"><span class="sn">' + esc(e.n) + '</span><span>' + e.t + '<small>' + e.kind + ' · ' + (from ? '…' : '') + hl(e.tx.slice(from, i + 110)) + '…</small></span></a></li>';
  });
  return h + '</ul></article>';
}

/* ---------------------------------------------------------------- disegno della pagina */
const VIEWS = {
  home: () => viewHome(), c: r => viewChapter(r.n), s: r => viewSection(r.n), esame: () => viewExam(), aperte: () => viewOpen(),
  formulario: () => viewSheet(), kit: () => viewKit(), rivedi: () => viewReview(), cerca: r => viewSearch(r.q),
};
function render(keep) {
  const r = parseRoute(), same = CUR.kind === r.kind && CUR.n === r.n && CUR.kind === 's';
  CUR = r;
  const main = $('#main');
  if (same && !keep) { chrome(); afterSection(r); return; }
  const y = keep ? scrollY : 0;
  main.innerHTML = VIEWS[r.kind](r);
  if (r.kind === 's') { S.last = r.n; try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { /* ignora */ } }
  chrome();
  markOverflow(main);
  if (r.kind === 's') { setupSpy(); }
  if (r.kind === 'esame') calcUpdate();
  window.scrollTo(0, y);
  if (r.kind === 's') afterSection(r);
  if (!keep && r.kind !== 'cerca') main.focus({ preventScroll: true });
  if (r.kind !== 'cerca' && !keep) drawer(false);
  const bar = $('#bar'); document.documentElement.style.scrollPaddingTop = r.kind === 's' ? ((bar.offsetHeight || 0) + 100) + 'px' : ((bar.offsetHeight || 0) + 16) + 'px';
}
function afterSection(r) {
  if (!r.a) return;
  if (r.a === 't' || r.a === 'k' || r.a === 'e') { goStep(r.a); return; }
  if (CASE[r.a]) { openCase(r.a); return; }
}
window.addEventListener('hashchange', () => render(false));

/* ---------------------------------------------------------------- interazioni */
function openTh(k) {
  const t = TH[k]; if (!t) return;
  $('#dlgT').textContent = t.n; $('#dlgS').textContent = 'Sezione ' + t.s; $('#dlgB').innerHTML = fx(t.h);
  $('#dlgGo').setAttribute('href', '#/s/' + t.s + '/k');
  const d = $('#dlg'); if (typeof d.showModal === 'function') d.showModal(); else d.setAttribute('open', '');
  markOverflow(d);
}
$('#dlgX').addEventListener('click', () => $('#dlg').close ? $('#dlg').close() : $('#dlg').removeAttribute('open'));
$('#dlgGo').addEventListener('click', () => { const d = $('#dlg'); if (d.close) d.close(); else d.removeAttribute('open'); });
$('#dlg').addEventListener('click', e => { if (e.target === e.currentTarget && e.currentTarget.close) e.currentTarget.close(); });

document.addEventListener('click', e => {
  const t = e.target.closest('button, a, summary'); if (!t) return;
  if (t.matches('button.tc')) { openTh(t.dataset.t); return; }
  if (t.tagName === 'A' && t.getAttribute('href') && t.getAttribute('href').startsWith('#/')) {
    if (t.closest('#dlg')) { const d = $('#dlg'); if (d.close) d.close(); }
    if (t.closest('#toc')) { if (location.hash === t.getAttribute('href')) render(false); drawer(false); }
  }
  if (t.dataset && t.dataset.step) { goStep(t.dataset.step); return; }
  if (t.dataset && t.dataset.go) { goStep(t.dataset.go); return; }
  if (t.dataset && t.dataset.pm) { S.pm = t.dataset.pm; save(); render(true); return; }
  if (t.dataset && t.dataset.mode) { S.mode = t.dataset.mode; save(); if (CUR.kind === 'home') render(true); return; }
  if (t.dataset && t.dataset.cm) { $$('[data-cm]').forEach(b => b.setAttribute('aria-pressed', b === t)); calcUpdate(); return; }
  if (t.dataset && t.dataset.m && t.dataset.v) { setSt(t.dataset.m, t.dataset.id, t.dataset.v); return; }
  if (t.dataset && t.dataset.all) { const open = t.dataset.all === 'open'; $$('.cs').forEach(x => { x.open = open; }); markOverflow($('#st-e')); return; }
  if (t.dataset && t.dataset.showk !== undefined) { const kc = t.closest('.kc'); $('.kbody', kc).hidden = false; t.hidden = true; markOverflow(kc); return; }
  if (t.dataset && t.dataset.showo !== undefined) { const oq = t.closest('.oq'); $('.at', oq).hidden = false; t.hidden = true; markOverflow(oq); return; }
  const cs = t.closest('details.cs'); if (!cs) return;
  const c = CASE[cs.dataset.c].c;
  if (t.dataset.show !== undefined) { $('.sol', cs).hidden = false; t.hidden = true; markOverflow(cs); return; }
  if (t.dataset.ans !== undefined) {
    const box = $('.answers', cs); if (box.classList.contains('done')) return;
    box.classList.add('done');
    const ok = String(c.a) === t.dataset.ans;
    $$('.opt', box).forEach(b => { b.disabled = true; if (String(c.a) === b.dataset.ans) b.classList.add('right'); });
    t.classList.add('pick'); if (!ok) t.classList.add('wrong');
    const v = $('[data-verdict]', cs);
    v.hidden = false; v.className = 'verdict ' + (ok ? 'ok' : 'ko');
    v.textContent = ok ? 'Giusto. Rileggi la soluzione e controlla che i passi coincidano con i tuoi.' : 'Sbagliato. La risposta giusta è ' + (c.k === 'vf' ? (c.a === 'V' ? 'Vero' : 'Falso') : 'la ' + c.a) + ': guarda dove si è separato il tuo ragionamento. Il caso è finito in «Da rivedere».';
    $('.sol', cs).hidden = false;
    const sb = $('[data-show]', cs); if (sb) sb.hidden = true;
    if (!ok && S.cd[c.i] !== 'ok') { S.cd[c.i] = 'rev'; save(); paint('cd', c.i); chrome(); }
    markOverflow(cs);
  }
});
document.addEventListener('change', e => {
  const t = e.target;
  if (t.dataset && t.dataset.rd) {
    if (t.checked) setSt('rd', t.dataset.rd, 'ok', true);
    else { S.rd[t.dataset.rd] = 0; save(); paint('rd', t.dataset.rd); chrome(); }
    return;
  }
  if (t.id === 'exd') { S.exam = t.value; save(); render(true); return; }
  if (t.dataset && t.dataset.ci) calcUpdate();
});
document.addEventListener('input', e => { if (e.target.dataset && e.target.dataset.ci) calcUpdate(); });
document.addEventListener('toggle', e => { if (e.target.matches && e.target.matches('details.cs')) markOverflow(e.target); }, true);

let searchT = 0;
$('#q').addEventListener('input', e => {
  clearTimeout(searchT);
  const v = e.target.value.trim();
  searchT = setTimeout(() => { if (v.length > 1) location.replace('#/cerca/' + encodeURIComponent(v)); else if (CUR.kind === 'cerca') location.replace('#/'); }, 260);
});
$('#searchf').addEventListener('submit', e => { e.preventDefault(); const v = $('#q').value.trim(); if (v.length > 1) location.replace('#/cerca/' + encodeURIComponent(v)); drawer(false); });
$('#reset').addEventListener('click', () => {
  if (!confirm('Cancello tutti i progressi di questo manuale (passi fatti, giorni di studio, data dello scritto)? Non si può annullare.')) return;
  const pm = S.pm; S = blank(); S.pm = pm; S.rst = Date.now(); S.upd = Date.now(); save(); render(true); toast('Progressi azzerati.', 3500);
});
window.addEventListener('resize', () => { const bar = $('#bar'); document.documentElement.style.setProperty('--barh', (bar.offsetHeight || 0) + 'px'); });

render(false);
cloud();
