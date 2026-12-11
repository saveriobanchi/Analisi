'use strict';
/* Il libro di Analisi 2: una lettura globale. I dati arrivano già pronti da build.py; qui si legge, si ricorda e si salva. */
const D = /*@DATA@*/null;
const $ = (s, r) => (r || document).querySelector(s);
const $$ = (s, r) => [...(r || document).querySelectorAll(s)];
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
const plural = (n, one, many) => n + ' ' + (n === 1 ? one : many);
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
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
const CH = D.chap, SEC = D.sec, CON = D.con, GD = D.gd, MET = D.met, DER = D.der, VF = D.vf, EXQ = D.ex, CS = D.cs, OP = D.op, CARDS = D.cards;
const ORDER = CH.flatMap(c => c.secs);
const SECIDX = {}; ORDER.forEach((n, i) => { SECIDX[n] = i; });
const chOf = n => CH[n - 1];
const secTitle = n => fx(SEC[n].t);
const PRN = { fondamentale: 4, frequente: 3, occasionale: 2, base: 1 };
const PRL = { fondamentale: 'Fondamentale', frequente: 'Frequente', occasionale: 'Occasionale', base: 'Base' };
const LOW = p => p === 'occasionale' || p === 'base';
const NSHEETS = 33;
const fmtMin = m => m >= 60 ? Math.floor(m / 60) + ' h' + (m % 60 ? ' ' + String(m % 60).padStart(2, '0') : '') : m + ' min';
const dots = pr => '<span class="dots" aria-hidden="true">' + [1, 2, 3, 4].map(k => '<i' + (k <= PRN[pr] ? ' class="on"' : '') + '></i>').join('') + '</span>';
const examLine = n => {
  const x = SEC[n].x;
  return x ? 'In ' + x.p + ' prove su ' + D.ndays + ' · ' + x.vf + ' Vero/Falso e ' + x.mc + (x.mc === 1 ? ' multipla' : ' multiple') + ' nei ' + NSHEETS + ' fogli'
    : 'Mai uscita da sola nei fogli: serve a capire le altre sezioni';
};
/* le sezioni rare restano chiuse nel percorso essenziale, finché non le apri */
const OPENED = new Set();
const collapsed = n => S.mode === 'ess' && LOW(SEC[n].pr) && !OPENED.has(n);
const secMin = n => collapsed(n) ? SEC[n].ms : SEC[n].m;

/* ---------------------------------------------------------------- preferenze di questo dispositivo */
const PF_KEY = 'libro-pf-v1';
let PF = { fs: 1.0625, w: 36, th: 'auto', think: false };
try { Object.assign(PF, JSON.parse(localStorage.getItem(PF_KEY) || '{}')); } catch (e) { /* ignora */ }
function savePF() { try { localStorage.setItem(PF_KEY, JSON.stringify(PF)); } catch (e) { /* ignora */ } }
function applyPF() {
  const r = document.documentElement;
  r.style.setProperty('--fs', PF.fs);
  r.style.setProperty('--w', PF.w + 'rem');
  if (PF.th === 'auto') delete r.dataset.theme; else r.dataset.theme = PF.th;
  $$('details.sol').forEach(d => { d.open = !PF.think; });
}
applyPF();
let toastT = 0;
function toast(html, ms) {
  const t = $('#toast'); t.innerHTML = html; t.classList.add('on');
  clearTimeout(toastT); toastT = setTimeout(() => t.classList.remove('on'), ms || 3200);
}

/* ---------------------------------------------------------------- stato e salvataggio */
/* Ogni spunta ha il suo orario ({v, t}): unendo due copie vince la più recente, e nessuna spunta si perde. */
const KEY = 'libro-v1';
const blank = () => ({ r: {}, rr: {}, cd: {}, last: null, mode: 'full', exam: '', mt: 0, upd: 0 });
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
const mergeMap = (a, b) => {
  const out = {};
  new Set([...Object.keys(a || {}), ...Object.keys(b || {})]).forEach(k => {
    const x = (a || {})[k], y = (b || {})[k];
    out[k] = !x ? y : !y ? x : (x.t >= y.t ? x : y);
  });
  return out;
};
function merge(a, b) {
  const nw = (a.upd || 0) >= (b.upd || 0) ? a : b, old = nw === a ? b : a;
  const out = Object.assign(blank(), old, nw);
  ['r', 'rr', 'cd'].forEach(m => { out[m] = mergeMap(a[m], b[m]); });
  const ma = a.mt || 0, mb = b.mt || 0;
  out.mode = ma >= mb ? a.mode : b.mode; out.exam = ma >= mb ? a.exam : b.exam; out.mt = Math.max(ma, mb);
  const la = a.last, lb = b.last;
  out.last = !la ? lb : !lb ? la : (la.t >= lb.t ? la : lb);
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
    CLOUD.db = db; CLOUD.path = 'data/users/' + uid + '/libro';
    setSync('Collegamento all’account…');
    const snap = await withTimeout(db.doc(CLOUD.path).get());
    const remote = snap.exists ? JSON.parse(snap.data().json || 'null') : null;
    if (remote) {
      const m = merge(S, remote);
      const changed = JSON.stringify(m) !== JSON.stringify(S);
      S = m;
      try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { /* ignora */ }
      if (changed) refresh();
      if (JSON.stringify(m) !== JSON.stringify(remote)) await push(); else setSync('Salvato nel tuo account');
    } else if (S.upd) await push(); else setSync('Salvato nel tuo account');
  } catch (e) { setSync('Salvato in questo browser'); }
}

/* ---------------------------------------------------------------- avanzamento */
const isRead = k => !!(S.r[k] && S.r[k].v);
const isRe = k => !!(S.rr[k] && S.rr[k].v);
const setFlag = (m, k, v) => { S[m][k] = { v: v ? 1 : 0, t: Date.now() }; save(); };
const cardState = id => (S.cd[id] && S.cd[id].v) || 0;   // 1 lo sapevo, 2 da rivedere
const chRead = c => c.secs.filter(isRead).length;
const nRead = () => ORDER.filter(isRead).length;
const minLeft = () => ORDER.reduce((t, n) => t + (isRead(n) ? 0 : secMin(n)), 0)
  + CH.reduce((t, c) => t + (chRead(c) === c.secs.length ? 0 : c.m), 0) + (isRead('apertura') ? 0 : D.am) + (isRead('fine') ? 0 : D.fim);
const minTotal = mode => {
  const m = n => mode === 'ess' && LOW(SEC[n].pr) ? SEC[n].ms : SEC[n].m;
  return ORDER.reduce((t, n) => t + m(n), 0) + CH.reduce((t, c) => t + c.m, 0) + D.am + D.fim;
};
