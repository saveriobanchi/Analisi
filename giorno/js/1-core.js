'use strict';
/* L'ultimo giorno. I dati arrivano già pronti da build.py; qui si segue la giornata passo per passo e si salva. */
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
/* I rimandi alla teoria arrivano dai dati come bottoni del portale degli esercizi; qui non c'e' un pannello da aprire: restano una nota, non un falso pulsante. */
const mx = i => FC[i] || (FC[i] = mathSpan(FM[i]));
/* una virgola o un punto subito dopo una formula restano attaccati a lei: mai soli a inizio riga */
const fx = x => x ? String(x).replace(/<!--m(\d+)-->([,.;:!?)\u00bb]+)/g, (_, i, p) => '<span class="nb">' + mx(i) + p + '</span>').replace(/<!--m(\d+)-->/g, (_, i) => mx(i))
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

/* ---------------------------------------------------------------- dati derivati */
const MET = D.met, GD = D.gd, EX = D.ex, DER = D.der, VF = D.vf, VW = D.vw, CON = D.con, ST = D.st, SLOTS = D.slots;
const MCX = D.mcx, MM = D.mm, TRAIN = D.train, DIAG = D.diag.slice().sort((a, b) => D.mm[a].ch - D.mm[b].ch), DIAGVF = D.diagvf;
const VFIDS = Object.keys(VF), MCIDS = Object.keys(MCX);
const CORE = Object.keys(MET).filter(m => MET[m].tier === 1);
const CHAPS = [2, 3, 5, 7, 8, 9, 10];
const CW = {};                                    // quanti Vero/Falso reali ha ogni concetto
VFIDS.forEach(i => { CW[VW[i].c] = (CW[VW[i].c] || 0) + 1; });
const CWMAX = Math.max(...Object.values(CW));
const dayKey = d => { d = d || new Date(); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };
const TODAY = () => dayKey();
const cap1 = s => s.charAt(0).toUpperCase() + s.slice(1);
const plural = (n, one, many) => n + ' ' + (n === 1 ? one : many);

/* ---------------------------------------------------------------- stato e salvataggio */
/* Ogni segno ha il suo orario ({v, t}): unendo due copie vince la più recente, e niente si perde. */
const KEY = 'giorno-v1';
/* f: schede dei tipi (1 mi viene, 2 mi blocco); vq: Vero/Falso; mq: multiple; dq: risposte della diagnosi; ss, rv, ck: segni a mano */
const blank = () => ({ f: {}, vq: {}, mq: {}, dq: {}, ss: {}, rv: {}, ck: {}, sims: [], rd: {}, start: '09:00', exam: '', mt: 0, upd: 0 });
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
  ['f', 'vq', 'mq', 'dq', 'ss', 'rv', 'ck'].forEach(k => { out[k] = mergeMap(a[k], b[k]); });
  out.rd = mergeMax(a.rd, b.rd);
  const bt = {};
  (a.sims || []).concat(b.sims || []).forEach(x => { bt[x.t] = x; });
  out.sims = Object.keys(bt).sort().map(k => bt[k]).slice(-20);
  const ma = a.mt || 0, mb = b.mt || 0;
  out.exam = ma >= mb ? a.exam : b.exam; out.start = ma >= mb ? a.start : b.start; out.mt = Math.max(ma, mb);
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
    CLOUD.db = db; CLOUD.path = 'data/users/' + uid + '/giorno';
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
const tick = (k, id, v) => { S[k][id] = { v, t: Date.now() }; save(); };
const on = (k, id) => !!(S[k][id] && S[k][id].v);
const roundsToday = () => S.rd[TODAY()] || 0;
const daysLeft = () => {
  if (!S.exam) return null;
  const [y, m, d] = S.exam.split('-').map(Number);
  const t = new Date(y, m - 1, d), n = new Date(); n.setHours(0, 0, 0, 0);
  return Math.round((t - n) / 86400000);
};
/* Lo stato di un tipo: «da riparare» se la diagnosi o gli esercizi sono andati male, «solido» se bene, «da controllare» se non ci sono prove. */
function mStatus(m) {
  if (flag(m) === 1) return 'ok';
  const ev = DIAG.filter(i => MM[i].m === m).map(i => S.dq[i]).concat((TRAIN[m] || []).map(i => S.mq[i])).filter(Boolean);
  if (flag(m) === 2 || ev.some(e => e.ok === 0)) return 'weak';
  return ev.length ? 'ok' : 'new';
}
const MIN = { weak: 15, new: 12, ok: 8 };
const ORD = { weak: 0, new: 1, ok: 2 };
const orderCore = () => CORE.map((m, i) => [m, i]).sort((a, b) => ORD[mStatus(a[0])] - ORD[mStatus(b[0])] || a[1] - b[1]).map(x => x[0]);
const multMin = () => CORE.reduce((t, m) => t + MIN[mStatus(m)], 0);
const diagDone = () => DIAG.concat(DIAGVF).every(i => S.dq[i]);
const simsToday = () => S.sims.filter(x => dayKey(new Date(x.t)) === TODAY());
/* Gli errori da rivedere: multiple e Vero/Falso sbagliati o lasciati, non ancora segnati «capito» dopo l'ultimo tentativo. */
function errors() {
  const out = [], seen = (id, t) => S.rv[id] && S.rv[id].v && S.rv[id].t >= t;
  Object.keys(S.mq).forEach(id => { const q = S.mq[id]; if (q && q.ok === 0 && MCX[id] && !seen(id, q.t)) out.push({ k: 'mc', id, t: q.t }); });
  Object.keys(S.vq).forEach(id => { const q = S.vq[id]; if (q && q.v === 2 && VF[id] && !seen(id, q.t)) out.push({ k: 'vf', id, t: q.t }); });
  return out.sort((a, b) => b.t - a.t);
}
let toastT = 0;
function toast(html, ms) {
  const t = $('#toast'); t.innerHTML = html; t.classList.add('on');
  clearTimeout(toastT); toastT = setTimeout(() => t.classList.remove('on'), ms || 2600);
}
