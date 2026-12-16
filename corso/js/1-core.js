'use strict';
/* Verso il 13 gennaio. I dati arrivano già pronti da build.py. Qui si legge, si svolge la simulazione e si salva quello che hai fatto. */
const D = /*@DATA@*/null;
const $ = (s, r) => (r || document).querySelector(s);
const $$ = (s, r) => [...(r || document).querySelectorAll(s)];
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---------------------------------------------------------------- formule (già disegnate) */
const FM = D.fm, TOK = D.tok;
const expand = x => x.replace(/[~[\]{}|]/g, c => TOK[c]);
const mathSpan = m => m[0] === 'd' ? '<span class="mxd">' + expand(m[1]) + '</span>'
  : '<span class="mx" style="vertical-align:' + m[1] + '">' + expand(m[2]) + '</span>';
const FC = {};
const mx = i => FC[i] || (FC[i] = mathSpan(FM[i]));
/* una virgola o un punto subito dopo una formula restano attaccati a lei; i rimandi alla teoria del portale degli esercizi diventano una nota */
const fx = x => x ? String(x).replace(/<!--m(\d+)-->([,.;:!?)»]+)/g, (_, i, p) => '<span class="nb">' + mx(i) + p + '</span>').replace(/<!--m(\d+)-->/g, (_, i) => mx(i))
  .replace(/<button type="button" class="tc" data-t="[^"]*"><b>\d+<\/b>([^<]*)<\/button>/g, '<span class="tc">Teoria: $1</span>') : '';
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

/* ---------------------------------------------------------------- date: il giorno 1 è il 17 dicembre, lo scritto il 13 gennaio */
const DAY = 86400000;
const iso = s => { const [y, m, d] = s.split('-').map(Number); return Date.UTC(y, m - 1, d); };
const START = iso(D.start), EXAM = iso(D.exam);
const NDAYS = D.st.ndays, THR = D.st.thr;
const todayUTC = () => { const n = new Date(); return Date.UTC(n.getFullYear(), n.getMonth(), n.getDate()); };
const WD = ['domenica', 'lunedì', 'martedì', 'mercoledì', 'giovedì', 'venerdì', 'sabato'];
const MESI = ['gennaio', 'febbraio', 'marzo', 'aprile', 'maggio', 'giugno', 'luglio', 'agosto', 'settembre', 'ottobre', 'novembre', 'dicembre'];
const dayMs = n => START + (n - 1) * DAY;
const fmtDay = (ms, withWd) => { const d = new Date(ms); return (withWd ? WD[d.getUTCDay()] + ' ' : '') + d.getUTCDate() + ' ' + MESI[d.getUTCMonth()]; };
const todayN = () => Math.floor((todayUTC() - START) / DAY) + 1;
const plural = (n, one, many) => n + ' ' + (n === 1 ? one : many);
const num = x => String(x).replace('.', ',');
const pts = p => (p > 0 ? '+' : p < 0 ? '−' : '') + Math.abs(p);

/* ---------------------------------------------------------------- dati */
const PLAN = D.plan, ANA = D.ana, DAYS = D.days, BANK = D.bank;
const built = n => !!DAYS[n];
const plain = h => String(h).replace(/<!--m\d+-->/g, '').replace(/<[^>]*>/g, '').replace(/\s+/g, ' ').trim();

/* ---------------------------------------------------------------- stato e salvataggio */
/* sims[n]: la simulazione del giorno n. st: run | sum | done, ans: risposte, flag: contrassegnate, cur: domanda aperta, t0: partenza,
   lim: con il cronometro, res: risultato consegnato. th[n]: la lezione del giorno n (i = passo, done).
   Ogni voce ha il suo orario t: unendo due copie vince la più recente, e niente si perde. */
const KEY = 'corso-v1';
const blank = () => ({ sims: {}, th: {}, upd: 0 });
let S = blank();
try { const s = JSON.parse(localStorage.getItem(KEY) || 'null'); if (s && typeof s === 'object') S = Object.assign(blank(), s); } catch (e) { /* niente memoria locale */ }
const CLOUD = { db: null, path: '', timer: 0, tried: false };
let syncText = 'Salvato in questo browser';
const setSync = t => { syncText = t; const el = $('#sync'); if (el) el.textContent = t; };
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
const mergeMap = (a, b) => {
  const out = {};
  new Set([...Object.keys(a || {}), ...Object.keys(b || {})]).forEach(k => {
    const x = (a || {})[k], y = (b || {})[k];
    out[k] = !x ? y : !y ? x : ((x.t || 0) >= (y.t || 0) ? x : y);
  });
  return out;
};
function merge(a, b) {
  const out = Object.assign(blank(), a, b);
  ['sims', 'th'].forEach(k => { out[k] = mergeMap(a[k], b[k]); });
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
    CLOUD.db = db; CLOUD.path = 'data/users/' + uid + '/corso';
    setSync('Collegamento all’account…');
    const snap = await withTimeout(db.doc(CLOUD.path).get());
    const remote = snap.exists ? JSON.parse(snap.data().json || 'null') : null;
    if (remote) {
      const m = merge(S, remote);
      const changed = JSON.stringify(m) !== JSON.stringify(S);
      S = m;
      try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { /* ignora */ }
      if (changed && !EXAM_ON()) route();
      if (JSON.stringify(m) !== JSON.stringify(remote)) await push(); else setSync('Salvato nel tuo account');
    } else if (S.upd) await push(); else setSync('Salvato nel tuo account');
  } catch (e) { setSync('Salvato in questo browser'); }
}
let toastT = 0;
function toast(html, ms) {
  const t = $('#toast'); t.innerHTML = html; t.classList.add('on');
  clearTimeout(toastT); toastT = setTimeout(() => t.classList.remove('on'), ms || 2400);
}
const setSim = (n, patch) => { S.sims[n] = Object.assign({}, S.sims[n], patch, { t: Date.now() }); save(); };
const setTh = (n, patch) => { S.th[n] = Object.assign({}, S.th[n], patch, { t: Date.now() }); save(); };
const simOf = n => S.sims[n] || null;
const simDone = n => !!(S.sims[n] && S.sims[n].st === 'done');
const thDone = n => !!(S.th[n] && S.th[n].done);

/* ---------------------------------------------------------------- punteggio del compito: V/F +1 / −1 / 0, multiple +3 / −1 / 0 */
const PT = D.st.pts;
const maxOf = k => PT[k][0];
function scoreQ(b, a) {
  if (a == null || a === '') return { st: 'nd', p: 0 };
  return String(a) === String(b.a) ? { st: 'ok', p: PT[b.k][0] } : { st: 'ko', p: PT[b.k][1] };
}
function scoreSim(n) {
  const ids = DAYS[n].sim.ids, ans = (S.sims[n] && S.sims[n].ans) || {};
  const rows = ids.map((id, i) => Object.assign({ id, i }, scoreQ(BANK[id], ans[id])));
  const sum = f => rows.filter(f).reduce((s, r) => s + r.p, 0);
  return {
    rows, tot: sum(() => true), vf: sum(r => BANK[r.id].k === 'vf'), mc: sum(r => BANK[r.id].k === 'mc'),
    wrong: rows.filter(r => r.st === 'ko').length, wrongPts: -sum(r => r.st === 'ko'), blank: rows.filter(r => r.st === 'nd').length,
    blankPts: rows.filter(r => r.st === 'nd').reduce((s, r) => s + maxOf(BANK[r.id].k), 0),
    max: ids.reduce((s, id) => s + maxOf(BANK[id].k), 0)
  };
}
