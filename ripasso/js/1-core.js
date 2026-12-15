'use strict';
/* Ripasso sereno. I dati arrivano già pronti da build.py. Qui si legge, si prova e si salva quello che hai riletto, senza punteggi. */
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
/* una virgola o un punto subito dopo una formula restano attaccati a lei; i rimandi alla teoria del portale diventano una nota, non un falso pulsante */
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

/* ---------------------------------------------------------------- dati */
const TOP = D.top, TQ = D.tq, EXT = D.ext, MOD = D.mod, DER = D.der, VFW = D.vfw, VF = D.vf, EXQ = D.exq, CH = D.ch, ST = D.st;
const TM = {}, QM = {}, CHM = {};
TOP.forEach(t => { TM[t.id] = t; });
MOD.forEach(m => { QM[m.id] = m; });
CH.forEach(c => { CHM[c.n] = c; });
const TQIDS = Object.keys(TQ);
const plain = h => String(h).replace(/<!--m\d+-->/g, '').replace(/<[^>]*>/g, '').replace(/\s+/g, ' ').trim();
const plural = (n, one, many) => n + ' ' + (n === 1 ? one : many);

/* ---------------------------------------------------------------- stato e salvataggio */
/* seen: argomenti riletti; know: domande ed enunciati che so; mq: multipla del modello provata (opzione scelta).
   Ogni segno ha il suo orario ({v, t}): unendo due copie vince la più recente, e niente si perde. */
const KEY = 'ripasso-v1';
const blank = () => ({ seen: {}, know: {}, mq: {}, upd: 0 });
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
    out[k] = !x ? y : !y ? x : (x.t >= y.t ? x : y);
  });
  return out;
};
function merge(a, b) {
  const out = Object.assign(blank(), a, b);
  ['seen', 'know', 'mq'].forEach(k => { out[k] = mergeMap(a[k], b[k]); });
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
    CLOUD.db = db; CLOUD.path = 'data/users/' + uid + '/ripasso';
    setSync('Collegamento all’account…');
    const snap = await withTimeout(db.doc(CLOUD.path).get());
    const remote = snap.exists ? JSON.parse(snap.data().json || 'null') : null;
    if (remote) {
      const m = merge(S, remote);
      const changed = JSON.stringify(m) !== JSON.stringify(S);
      S = m;
      try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { /* ignora */ }
      if (changed) route();
      if (JSON.stringify(m) !== JSON.stringify(remote)) await push(); else setSync('Salvato nel tuo account');
    } else if (S.upd) await push(); else setSync('Salvato nel tuo account');
  } catch (e) { setSync('Salvato in questo browser'); }
}
const on = (k, id) => !!(S[k][id] && S[k][id].v);
const tick = (k, id, v) => { S[k][id] = { v, t: Date.now() }; save(); };
const seenN = () => TOP.filter(t => on('seen', t.id)).length;
let toastT = 0;
function toast(html, ms) {
  const t = $('#toast'); t.innerHTML = html; t.classList.add('on');
  clearTimeout(toastT); toastT = setTimeout(() => t.classList.remove('on'), ms || 2200);
}
