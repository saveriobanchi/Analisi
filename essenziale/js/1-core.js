'use strict';
/* L'essenziale di Analisi 2. I dati arrivano già pronti da build.py; qui si lavora un blocco alla volta e si salva. */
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
const fx = x => x ? String(x).replace(/<!--m(\d+)-->/g, (_, i) => FC[i] || (FC[i] = mathSpan(FM[i]))) : '';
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
const MET = D.met, GD = D.gd, EX = D.ex, DER = D.der, VF = D.vf, VW = D.vw, CON = D.con, ST = D.st, SLOTS = D.slots, BLOCKS = D.blocks;
const VFIDS = Object.keys(VF);
const CW = {};                                    // quanti Vero/Falso reali ha ogni concetto
VFIDS.forEach(i => { CW[VW[i].c] = (CW[VW[i].c] || 0) + 1; });
const CWMAX = Math.max(...Object.values(CW));
const NEED_SLOT = SLOTS.length;                   // sette argomenti
const slotCore = s => s.ms.filter(m => MET[m].tier === 1);
const blockOf = id => BLOCKS.find(b => b.id === id);
const dayKey = d => { d = d || new Date(); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };
const TODAY = () => dayKey();
const cap1 = s => s.charAt(0).toUpperCase() + s.slice(1);

/* ---------------------------------------------------------------- stato e salvataggio */
/* Ogni segno ha il suo orario ({v, t}): unendo due copie vince la più recente, e niente si perde. */
const KEY = 'essenziale-v1';
const blank = () => ({ f: {}, vq: {}, rd: {}, light: {}, exam: '', mt: 0, upd: 0 });
let S = blank();
try { const s = JSON.parse(localStorage.getItem(KEY) || 'null'); if (s && typeof s === 'object') S = Object.assign(blank(), s); } catch (e) { /* niente memoria locale */ }
const CLOUD = { db: null, path: '', timer: 0, tried: false };
let syncText = '';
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
const mergeMax = (a, b) => {
  const out = Object.assign({}, a || {});
  Object.keys(b || {}).forEach(k => { out[k] = Math.max(out[k] || 0, b[k] || 0); });
  return out;
};
function merge(a, b) {
  const nw = (a.upd || 0) >= (b.upd || 0) ? a : b, old = nw === a ? b : a;
  const out = Object.assign(blank(), old, nw);
  out.f = mergeMap(a.f, b.f); out.vq = mergeMap(a.vq, b.vq);
  out.rd = mergeMax(a.rd, b.rd); out.light = mergeMax(a.light, b.light);
  const ma = a.mt || 0, mb = b.mt || 0;
  out.exam = ma >= mb ? a.exam : b.exam; out.mt = Math.max(ma, mb);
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
    CLOUD.db = db; CLOUD.path = 'data/users/' + uid + '/essenziale';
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

/* ---------------------------------------------------------------- avanzamento */
const flag = id => (S.f[id] && S.f[id].v) || 0;          // 1 mi viene, 2 mi blocco
const setFlag = (id, v) => { S.f[id] = { v, t: Date.now() }; save(); };
const clearFlag = id => { delete S.f[id]; save(); };
const blockDone = b => b.ms.length ? b.ms.every(m => flag(m)) : !!flag('fr');
const blockAt = b => Math.max(0, ...(b.ms.length ? b.ms : ['fr']).map(m => (S.f[m] && S.f[m].t) || 0));
const doneToday = b => blockDone(b) && dayKey(new Date(blockAt(b))) === TODAY();
const slotSure = s => slotCore(s).every(m => flag(m) === 1);
const sureCount = () => SLOTS.filter(slotSure).length;
const lightToday = () => !!S.light[TODAY()];
const roundsToday = () => S.rd[TODAY()] || 0;
const daysLeft = () => {
  if (!S.exam) return null;
  const [y, m, d] = S.exam.split('-').map(Number);
  const t = new Date(y, m - 1, d), n = new Date(); n.setHours(0, 0, 0, 0);
  return Math.round((t - n) / 86400000);
};
const nextOf = mid => {                                  // la scheda dopo questa, nello stesso blocco
  const b = BLOCKS.find(x => x.ms.includes(mid));
  if (!b) return null;
  const i = b.ms.indexOf(mid);
  return b.ms[i + 1] || null;
};
const firstTodo = b => b.ms.find(m => !flag(m)) || b.ms[0];
let toastT = 0;
function toast(html, ms) {
  const t = $('#toast'); t.innerHTML = html; t.classList.add('on');
  clearTimeout(toastT); toastT = setTimeout(() => t.classList.remove('on'), ms || 2600);
}
