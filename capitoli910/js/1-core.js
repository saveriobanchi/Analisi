'use strict';
/* Capitoli 9 e 10 (equazioni differenziali e serie): studio approfondito. I dati arrivano già pronti da build.py. */
const D = /*@DATA@*/null;
const $ = (s, r) => (r || document).querySelector(s);
const $$ = (s, r) => [...(r || document).querySelectorAll(s)];
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
const plural = (n, one, many) => n + ' ' + (n === 1 ? one : many);
const cap = s => s ? s.charAt(0).toUpperCase() + s.slice(1) : s;
const pct = x => Math.round(100 * x);
const num = x => String(Math.round(x * 10) / 10).replace('.', ',');
const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const dayN = () => { const d = new Date(); return Math.floor((d.getTime() - d.getTimezoneOffset() * 6e4) / 864e5); };
const isoOf = d => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---------------------------------------------------------------- formule (già disegnate) */
const FM = D.fm, TOK = D.tok;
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
const EX = D.ex, CON = D.concepts, MET = D.methods, GD = D.guides, DER = D.der, TH = D.th, CID = D.cid, MOF = D.mof, SECS = D.secs;
const SECBY = {}, CONBY = {}, METBY = {};
SECS.forEach(s => { SECBY[s.n] = s; });
CON.forEach(c => { CONBY[c.id] = c; });
MET.forEach(m => { METBY[m.id] = m; });
const isReal = id => !!EX[id].src;
const srcLabel = id => cap(EX[id].src);
const secT = n => fx(D.sect[n] || '');
const chT = ch => fx((D.chap.find(x => x.n === ch) || {}).t);
const NREALVF = CON.reduce((s, c) => s + c.rules.reduce((t, r) => t + r.q.length, 0), 0);
const NREALMC = MET.reduce((s, m) => s + m.q.length, 0);
const NSH = D.nsheets;
CON.forEach(c => {
  c.real = c.rules.flatMap(r => r.q);
  c.all = c.real.concat(c.extra);
  c.wt = c.real.length / NREALVF;
});
MET.forEach(m => {
  m.wt = m.q.length / NREALMC;
  m.tocca = m.q.filter(i => !GD[i]);
  m.nuovi = Object.keys(MOF).filter(i => MOF[i] === m.id && !isReal(i)).sort();
});
SECS.forEach(s => {
  s.cons = CON.filter(c => c.sec === s.n);
  s.vfq = s.cons.flatMap(c => c.all);
  const mc = Object.keys(EX).filter(i => EX[i].k === 'mc' && EX[i].sec === s.n).sort();
  s.mcReal = mc.filter(isReal); s.mcNew = mc.filter(i => !isReal(i));
  s.gl = Object.keys(GD).filter(g => GD[g].sec === s.n);
  s.meth = MET.filter(m => m.secs.includes(s.n));
  s.tocca = s.mcReal.filter(i => !GD[i]);
});
const SECIDX = {}; SECS.forEach((s, i) => { SECIDX[s.n] = i; });
const THR = 16;
const STAGES = [['t', 'Teoria'], ['e', 'Enunciati'], ['v', 'Vero/Falso'], ['m', 'Multiple'], ['a', 'Domanda aperta']];
const STNAME = { t: 'Teoria', e: 'Enunciati', v: 'Vero/Falso', m: 'Multiple', a: 'Domanda aperta' };

/* ---------------------------------------------------------------- stato e salvataggio */
const KEY = 'capitoli910-v1';
const blank = () => ({ a: {}, g: {}, gp: {}, t: {}, k: {}, o: {}, sim: [], log: {}, last: null, pf: { mode: 'old', src: 'random', sheet: '', timer: false }, upd: 0, rst: 0 });
let S = blank();
try { const s = JSON.parse(localStorage.getItem(KEY) || 'null'); if (s && typeof s === 'object') S = Object.assign(blank(), s); } catch (e) { /* niente memoria locale */ }
const CLOUD = { db: null, path: '', timer: 0, tried: false };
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
/* Unisce due copie: nessuna risposta si perde; per lo stesso quesito vince la risposta più recente.
   Le spunte (teoria, enunciati, guide, domande aperte) non si cancellano mai: si mettono a 0, così lo sblocco arriva anche all'altra copia. */
function merge(a, b) {
  if ((a.rst || 0) > (b.upd || 0)) return a;
  if ((b.rst || 0) > (a.upd || 0)) return b;
  const nw = (a.upd || 0) >= (b.upd || 0) ? a : b, old = nw === a ? b : a;
  const out = Object.assign(blank(), old, nw);
  out.a = {};
  new Set([...Object.keys(a.a || {}), ...Object.keys(b.a || {})]).forEach(id => {
    const x = (a.a || {})[id], y = (b.a || {})[id];
    out.a[id] = !x ? y : !y ? x : (x.t >= y.t ? x : y);
  });
  ['g', 't', 'k', 'o'].forEach(m => { out[m] = Object.assign({}, old[m], nw[m]); });
  out.gp = {};
  new Set([...Object.keys(a.gp || {}), ...Object.keys(b.gp || {})]).forEach(k => { out.gp[k] = Math.max((a.gp || {})[k] || 0, (b.gp || {})[k] || 0); });
  const seen = {};
  out.sim = [...(a.sim || []), ...(b.sim || [])].filter(s => !seen[s.t] && (seen[s.t] = 1)).sort((x, y) => y.t - x.t).slice(0, 30);
  out.log = {};
  new Set([...Object.keys(a.log || {}), ...Object.keys(b.log || {})]).forEach(d => { out.log[d] = Math.max((a.log || {})[d] || 0, (b.log || {})[d] || 0); });
  out.pf = Object.assign({}, old.pf, nw.pf);
  out.last = nw.last || old.last || null;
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
    CLOUD.db = db; CLOUD.path = 'data/users/' + uid + '/capitoli910';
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

/* ---------------------------------------------------------------- risposte e ripasso a intervalli */
const LEIT = [0, 1, 3, 7, 14, 30];       // giorni di attesa dopo n risposte giuste di fila
const bump = () => { const k = isoOf(new Date()); S.log[k] = (S.log[k] || 0) + 1; };
function record(id, ok) {
  const r = S.a[id] || { n: 0, c: 0, l: 0, t: 0, b: 0, d: 0 };
  r.n++; if (ok) r.c++;
  r.l = ok ? 1 : 0; r.t = Date.now();
  r.b = ok ? Math.min(5, r.b + 1) : 0;
  r.d = dayN() + (ok ? LEIT[r.b] : 1);
  S.a[id] = r; bump(); save();
}
const stq = id => { const r = S.a[id]; return !r ? 'new' : r.l ? 'ok' : 'bad'; };
const isDue = id => { const r = S.a[id]; return !!r && r.d <= dayN(); };
const dueIds = () => Object.keys(S.a).filter(id => EX[id] && isDue(id)).sort((x, y) => S.a[x].d - S.a[y].d);
const wrongIds = () => Object.keys(S.a).filter(id => EX[id] && !S.a[id].l).sort((x, y) => S.a[y].t - S.a[x].t);
const sqHTML = id => '<i class="sq ' + stq(id) + (EX[id].k === 'vf' ? '' : ' round') + '"></i>';
/* ordine di studio: prima i mai fatti (mescolati), poi gli sbagliati, poi quelli giusti da più tempo */
function order(ids) {
  const g = { new: [], bad: [], ok: [] };
  ids.forEach(i => g[stq(i)].push(i));
  g.ok.sort((x, y) => S.a[x].t - S.a[y].t); g.bad.sort((x, y) => S.a[x].t - S.a[y].t);
  return shuffle(g.new).concat(g.bad, g.ok);
}

/* ---------------------------------------------------------------- avanzamento per sezione e tappa */
const mcOk = i => stq(i) === 'ok' || S.g[i] === 'ok';
function stageProg(s, g) {
  let tot = 0, done = 0, att = 0;
  if (g === 't') { tot = 1; done = S.t[s.n] ? 1 : 0; att = done; }
  else if (g === 'e') { tot = s.ths.length; done = s.ths.filter(k => S.k[k] === 'ok').length; att = s.ths.filter(k => S.k[k]).length; }
  else if (g === 'v') { tot = s.vfq.length; done = s.vfq.filter(i => stq(i) === 'ok').length; att = s.vfq.filter(i => S.a[i]).length; }
  else if (g === 'm') { const l = s.mcReal.concat(s.mcNew); tot = l.length; done = l.filter(mcOk).length; att = l.filter(i => S.a[i] || S.g[i]).length; }
  else { tot = s.open ? 1 : 0; done = s.open && S.o[s.open] === 'ok' ? 1 : 0; att = s.open && S.o[s.open] ? 1 : 0; }
  const state = !tot ? 'none' : done >= tot ? 'done' : (att || done) ? 'part' : 'todo';
  return { tot, done, att, state, f: tot ? done / tot : 0 };
}
function secProg(s) {
  const l = STAGES.map(([g]) => stageProg(s, g)).filter(x => x.tot);
  return { f: l.length ? l.reduce((t, x) => t + x.f, 0) / l.length : 0, stages: l.length, done: l.filter(x => x.state === 'done').length };
}
function totalProg() {
  const l = SECS.map(secProg);
  return { f: l.reduce((t, x) => t + x.f, 0) / l.length, stages: l.reduce((t, x) => t + x.stages, 0), done: l.reduce((t, x) => t + x.done, 0), secs: l.filter(x => x.done === x.stages).length };
}
function nextStep() {
  for (const s of SECS) for (const [g, name] of STAGES) {
    const p = stageProg(s, g);
    if (p.tot && p.state !== 'done') return { h: '#/s/' + s.n + '/' + g, sec: s, g, name, p };
  }
  return null;
}

/* ---------------------------------------------------------------- stima dei punti su questa parte del foglio */
/* Una domanda a caso dai fogli veri cade in un concetto/metodo con la frequenza reale; si risponde solo dove conviene
   (punti attesi positivi), il resto resta in bianco. Gli argomenti non provati valgono il 40%. */
const PRIOR_P = 0.4, PRIOR_N = 2;
function pOf(ids) {
  let m = 0, s = 0;
  ids.forEach(i => { const r = S.a[i]; if (r) { m++; s += r.l; } });
  return { m, p: (s + PRIOR_P * PRIOR_N) / (m + PRIOR_N) };
}
const cst = c => { const x = pOf(c.all); x.tot = c.all.length; return x; };
const mst = m => { const x = pOf(m.q.concat(m.nuovi)); x.tot = m.q.length + m.nuovi.length; return x; };
function readiness(mode) {
  const vp = mode === 'new' ? 1 : 2, mp = 3;
  const ev = (items, pts) => items.reduce((t, [w, p]) => t + w * Math.max(0, p * pts - (1 - p)), 0);
  const avgV = NREALVF / NSH, avgM = NREALMC / NSH;
  const exp = avgV * ev(CON.map(c => [c.wt, cst(c).p]), vp) + avgM * ev(MET.map(m => [m.wt, mst(m).p]), mp);
  const max = avgV * vp + avgM * mp;
  const nv = CON.reduce((t, c) => t + c.all.filter(i => S.a[i]).length, 0), nm = MET.reduce((t, m) => t + m.q.concat(m.nuovi).filter(i => S.a[i]).length, 0);
  const needV = 6, needM = 4;
  return { exp, max, frac: exp / max, nv, nm, needV, needM, enough: nv >= needV && nm >= needM, avgV, avgM };
}
const nextConcept = () => CON.filter(c => c.wt > 0).sort((a, b) => b.wt * (0.85 - cst(b).p) - a.wt * (0.85 - cst(a).p))[0];
const nextMethod = () => MET.slice().sort((a, b) => b.wt * (0.85 - mst(b).p) - a.wt * (0.85 - mst(a).p))[0];

/* ---------------------------------------------------------------- tema e avvisi */
const THEME_KEY = 'cap910-theme';
let theme = 'auto';
try { theme = localStorage.getItem(THEME_KEY) || 'auto'; } catch (e) { /* ignora */ }
function applyTheme(t) { if (t === 'light' || t === 'dark') document.documentElement.dataset.theme = t; else delete document.documentElement.dataset.theme; }
applyTheme(theme);
$('#themeBtn').addEventListener('click', () => {
  theme = theme === 'auto' ? 'dark' : theme === 'dark' ? 'light' : 'auto';
  try { localStorage.setItem(THEME_KEY, theme); } catch (e) { /* ignora */ }
  applyTheme(theme);
  toast('Tema: ' + (theme === 'light' ? 'chiaro' : theme === 'dark' ? 'scuro' : 'automatico'), 1800);
});
let toastT = 0;
function toast(html, ms) {
  const t = $('#toast'); t.innerHTML = html; t.classList.add('on');
  clearTimeout(toastT); toastT = setTimeout(() => t.classList.remove('on'), ms || 4200);
}
