/* ============================================================
   Monte Analisi · core: utilità, stato, parser dei contenuti, markup, formule, suoni
   ============================================================ */
'use strict';
const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => Array.from(el.querySelectorAll(s));
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const icon = (n, cls = '') => `<svg class="ico ${cls}" aria-hidden="true"><use href="#i-${n}"></use></svg>`;
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const sample = (a, n) => shuffle(a).slice(0, n);
const DAY = 86400000;
const todayKey = (d = new Date()) => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
const dayNum = (d = new Date()) => Math.floor((d.getTime() - d.getTimezoneOffset() * 60000) / DAY);
/* accorcia un testo senza spezzare le formule $...$ */
function clip(s, n = 150) {
  s = String(s).split('\n')[0];
  if (s.length <= n) return s;
  let out = '', inMath = false, mathStart = 0;
  for (let i = 0; i < s.length; i++) {
    if (s[i] === '$') { if (!inMath) mathStart = out.length; inMath = !inMath; }
    out += s[i];
    if (out.length >= n && !inMath) break;
  }
  if (inMath) out = out.slice(0, mathStart);
  return out.trimEnd() + (out.length < s.length ? '…' : '');
}
const fmt = (x, d = 2) => (Math.abs(x) < 1e-9 ? 0 : x).toFixed(d).replace('-', '−');

/* ---------------- stato persistente ---------------- */
const STORE_KEY = 'monte-analisi-v1';
const DEFAULT_STATE = () => ({
  v: 1, xp: 0, lessons: {}, studied: {}, bosses: {}, srs: {}, log: [], sims: [], sprintBest: 0,
  streak: { last: null, n: 0, best: 0 }, stamps: {}, theory: {},
  settings: { theme: 'system', sound: true, unlockAll: false, timer: 45 }, updatedAt: 0
});
let S = DEFAULT_STATE();
function loadState() {
  try {
    const raw = localStorage.getItem(STORE_KEY);
    if (raw) S = Object.assign(DEFAULT_STATE(), JSON.parse(raw));
    S.settings = Object.assign(DEFAULT_STATE().settings, S.settings || {});
  } catch (e) { S = DEFAULT_STATE(); }
}
let saveTimer = null;
function persistLocal() { try { localStorage.setItem(STORE_KEY, JSON.stringify(S)); } catch (e) { } }
/* ogni modifica: copia nel browser subito, copia nell'account claude.ai dopo qualche secondo */
function save() {
  S.updatedAt = Date.now();
  clearTimeout(saveTimer);
  saveTimer = setTimeout(persistLocal, 120);
  cloudSchedule();
}
function resetState() { S = DEFAULT_STATE(); S.updatedAt = Date.now(); try { localStorage.removeItem(STORE_KEY); } catch (e) { } cloudSchedule(true); }

/* ---------------- salvataggio nel tuo account claude.ai (capability db) ----------------
   Due documenti privati per persona: data/users/<id>/stato (tutto tranne il registro) e
   data/users/<id>/risposte (registro delle risposte). Vince la copia aggiornata più di recente. */
const CLOUD = { db: null, base: null, status: 'connecting', lastSync: null, busy: false, again: false, timer: null, logSig: '' };
const withTimeout = (p, ms = 10000) => Promise.race([p, new Promise((_, rej) => setTimeout(() => rej({ code: 'timeout' }), ms))]);
async function cloudInit(onRemoteNewer) {
  if (!window.claude || typeof window.claude.use !== 'function') { CLOUD.status = 'local'; refreshSync(); return; }
  try {
    const [db, user] = await Promise.all([claude.use('db'), claude.use('user')]);
    const uid = user && db ? await user.id() : null;
    if (!db || !uid) { CLOUD.status = 'local'; refreshSync(); return; }
    CLOUD.db = db; CLOUD.base = 'data/users/' + uid;
    const [s1, s2] = await withTimeout(Promise.all([db.doc(CLOUD.base + '/stato').get(), db.doc(CLOUD.base + '/risposte').get()]));
    const remote = s1.exists ? JSON.parse(s1.data().json || 'null') : null;
    if (remote && (remote.updatedAt || 0) > (S.updatedAt || 0)) {
      const log = s2.exists ? JSON.parse(s2.data().json || '[]') : [];
      S = Object.assign(DEFAULT_STATE(), remote, { log });
      S.settings = Object.assign(DEFAULT_STATE().settings, S.settings || {});
      CLOUD.logSig = log.length + ':' + (log[log.length - 1]?.t || 0);
      persistLocal(); CLOUD.status = 'cloud'; CLOUD.lastSync = Date.now();
      onRemoteNewer && onRemoteNewer();
    } else { CLOUD.status = 'cloud'; await cloudPush(); }
  } catch (e) { CLOUD.status = 'error'; CLOUD.error = e && (e.code || e.message); }
  refreshSync();
}
function cloudSchedule(now = false) {
  if (!CLOUD.db) return;
  clearTimeout(CLOUD.timer);
  CLOUD.timer = setTimeout(cloudPush, now ? 50 : 2500);
}
async function cloudPush() {
  if (!CLOUD.db) return;
  if (CLOUD.busy) { CLOUD.again = true; return; }
  CLOUD.busy = true; CLOUD.status = 'saving'; refreshSync();
  try {
    if (S.log.length > 2500) S.log.splice(0, S.log.length - 2500);
    const { log, ...rest } = S;
    await withTimeout(CLOUD.db.doc(CLOUD.base + '/stato').set({ json: JSON.stringify(rest), updatedAt: S.updatedAt || Date.now(), v: 1 }));
    const sig = log.length + ':' + (log[log.length - 1]?.t || 0);
    if (sig !== CLOUD.logSig) { await withTimeout(CLOUD.db.doc(CLOUD.base + '/risposte').set({ json: JSON.stringify(log), n: log.length, updatedAt: S.updatedAt || Date.now() })); CLOUD.logSig = sig; }
    CLOUD.status = 'cloud'; CLOUD.lastSync = Date.now();
  } catch (e) { CLOUD.status = 'error'; CLOUD.error = e && (e.code || e.message); }
  CLOUD.busy = false; refreshSync();
  if (CLOUD.again) { CLOUD.again = false; cloudSchedule(); }
}
function syncLabel() {
  const t = CLOUD.lastSync ? new Date(CLOUD.lastSync).toLocaleTimeString('it-IT', { hour: '2-digit', minute: '2-digit' }) : '';
  return {
    cloud: ['cloud-check', 'Salvato nel tuo account', t ? 'ultimo salvataggio ' + t : ''],
    saving: ['cloud-arrow-up', 'Salvataggio…', ''],
    connecting: ['cloud-arrow-up', 'Collegamento all’account…', ''],
    local: ['cloud-slash', 'Solo in questo browser', 'apri l’app da claude.ai per salvarla nell’account'],
    error: ['cloud-slash', 'Salvataggio nell’account non riuscito', 'i progressi restano in questo browser e riprovo alla prossima risposta']
  }[CLOUD.status];
}
function refreshSync() { if (typeof syncBadge !== 'function') return; document.querySelectorAll('[data-sync]').forEach(el => { el.innerHTML = syncBadge(el.dataset.sync); }); }

/* ---------------- contenuti: parser del formato .txt ---------------- */
const CH = [];          // capitoli
const Q = {};           // indice di tutte le domande per id
function parseChapter(txt) {
  const ch = { lessons: [], bank: [], theory: [], sheet: [], n: 0 };
  let mode = 'chapter', lesson = null, block = null, list = null, q = null, lastKey = null, metaKey = null;
  const lines = txt.replace(/\r/g, '').split('\n');
  for (const raw of lines) {
    const line = raw.replace(/\s+$/, '');
    if (/^#chapter\b/.test(line)) { ch.n = parseInt(line.split(/\s+/)[1], 10); mode = 'chapter'; continue; }
    if (/^#lesson\b/.test(line)) {
      const m = line.match(/^#lesson\s+(\S+)\s+(.*)$/);
      lesson = { id: m[1], title: m[2].trim(), goal: '', blocks: [], quiz: [] };
      ch.lessons.push(lesson); mode = 'lesson'; block = null; continue;
    }
    if (/^#quiz\b/.test(line)) { mode = 'q'; list = lesson.quiz; q = null; continue; }
    if (/^#bank\b/.test(line)) { mode = 'q'; list = ch.bank; q = null; continue; }
    if (/^#theory\b/.test(line)) { mode = 'q'; list = ch.theory; q = null; continue; }
    if (/^#sheet\b/.test(line)) { mode = 'sheet'; continue; }
    if (mode === 'chapter') {
      const m = line.match(/^([a-z]+):\s?(.*)$/);
      if (m) { metaKey = m[1]; ch[metaKey] = m[2]; } else if (metaKey && line.trim()) ch[metaKey] += '\n' + line;
      continue;
    }
    if (mode === 'lesson') {
      if (!block && /^goal:/.test(line)) { lesson.goal = line.slice(5).trim(); continue; }
      if (line.startsWith('::')) {
        const m = line.slice(2).match(/^(\w+)\s*(.*)$/);
        block = { t: m[1], head: m[2] || '', lines: [] };
        if (block.t === 'example') {
          const mm = block.head.match(/^(base|medio|esame)\b\s*(.*)$/);
          if (mm) { block.lvl = mm[1]; block.head = mm[2]; }
        }
        lesson.blocks.push(block); continue;
      }
      if (block) block.lines.push(line);
      continue;
    }
    if (mode === 'q') {
      if (/^\?\w+/.test(line)) {
        q = { k: line.slice(1).trim(), Q: '', O: [], A: '', W: '', S: '', K: [] };
        list.push(q); lastKey = null; continue;
      }
      if (!q) continue;
      const m = line.match(/^([QOAWSK]):\s?(.*)$/);
      if (m) {
        lastKey = m[1];
        if (lastKey === 'O' || lastKey === 'K') q[lastKey].push(m[2]); else q[lastKey] = m[2];
      } else if (lastKey) {
        if (lastKey === 'O' || lastKey === 'K') { const arr = q[lastKey]; arr[arr.length - 1] += '\n' + line; }
        else q[lastKey] += '\n' + line;
      }
      continue;
    }
    if (mode === 'sheet' && line.trim()) ch.sheet.push(line.split(' ¦ ').map(s => s.trim()));
  }
  return ch;
}
function loadContent() {
  // la build scrive i caratteri non ASCII come &#xHH; (pagina indipendente dalla codifica)
  const unescape = t => t.replace(/&#x([0-9a-f]+);/g, (_, h) => String.fromCodePoint(parseInt(h, 16)));
  $$('script.chapter-src').forEach(s => CH.push(parseChapter(unescape(s.textContent))));
  CH.sort((a, b) => a.n - b.n);
  for (const ch of CH) {
    ch.alt = parseInt(ch.alt || '0', 10);
    ch.weight = parseFloat(ch.weight || '1');
    ch.lessons.forEach((l, i) => {
      l.ch = ch.n; l.idx = i + 1; l.key = ch.n + '.' + (i + 1);
      l.quiz.forEach((q, j) => reg(q, 'L' + l.key + '#' + (j + 1), ch.n, 'lesson', l.key));
    });
    ch.bank.forEach((q, j) => reg(q, 'B' + ch.n + '#' + (j + 1), ch.n, 'bank'));
    ch.theory.forEach((q, j) => reg(q, 'T' + ch.n + '#' + (j + 1), ch.n, 'theory'));
  }
}
function reg(q, id, ch, origin, lesson) {
  q.id = id; q.ch = ch; q.origin = origin; q.lesson = lesson || null;
  if (q.k === 'vf') q.ans = /^v/i.test(q.A.trim());
  if (q.k === 'mc') q.ans = parseInt(q.A, 10) - 1;
  q.real = !!q.S;
  Q[id] = q;
}
const chapter = n => CH.find(c => c.n === +n);
const allQuestions = (filter = () => true) => Object.values(Q).filter(q => q.k !== 'th' && filter(q));

/* ---------------- markup: markdown minimale + matematica ---------------- */
const MATH_SPLIT = /(\$\$[\s\S]+?\$\$|\$[^$\n]+?\$)/;
function inline(s) {
  const parts = String(s).split(MATH_SPLIT);
  return parts.map((p, i) => {
    if (i % 2) return mathSeg(p);
    let h = esc(p);
    h = h.replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>').replace(/(^|[\s(])\*([^*\s][^*]*?)\*(?=[\s).,;:!?]|$)/g, '$1<i>$2</i>')
      .replace(/`([^`]+)`/g, '<code>$1</code>');
    return h;
  }).join('');
}
function md(text) {
  if (!text) return '';
  const chunks = String(text).trim().split(/\n\s*\n/);
  return chunks.map(ch => {
    const lines = ch.split('\n');
    if (lines.every(l => /^\s*-\s/.test(l) || /^\s{2,}\S/.test(l))) {
      const items = []; lines.forEach(l => { if (/^\s*-\s/.test(l)) items.push(l.replace(/^\s*-\s/, '')); else items[items.length - 1] += ' ' + l.trim(); });
      return '<ul>' + items.map(i => '<li>' + inline(i) + '</li>').join('') + '</ul>';
    }
    if (lines.every(l => /^\s*\d+\.\s/.test(l) || /^\s{2,}\S/.test(l))) {
      const items = []; lines.forEach(l => { if (/^\s*\d+\.\s/.test(l)) items.push(l.replace(/^\s*\d+\.\s/, '')); else items[items.length - 1] += ' ' + l.trim(); });
      return '<ol>' + items.map(i => '<li>' + inline(i) + '</li>').join('') + '</ol>';
    }
    return '<p>' + inline(lines.join('\n')) + '</p>';
  }).join('');
}

/* ---------------- formule ----------------
   Tutte le formule sono già disegnate in SVG dalla build (tools/math.js): nessuna libreria esterna,
   nessuna attesa, funziona offline. I glifi stanno una volta sola in #mj-glyphs; ogni formula li richiama. */
const MATHDB = (() => {
  try { return JSON.parse(document.getElementById('math-db').textContent); } catch (e) { return { t: {}, f: {} }; }
})();
const MATH_CACHE = new Map();
const mathMiss = window.__mathMiss = [];
const mathKey = (tex, display) => (display ? 'D:' : 'I:') + String(tex).replace(/\s+/g, ' ').trim();
function mathHTML(tex, display) {
  const k = mathKey(tex, display);
  if (MATH_CACHE.has(k)) return MATH_CACHE.get(k);
  const raw = MATHDB.f[k]; let h;
  if (raw) {
    const svg = raw.replace(/[~[\]{}|]/g, c => MATHDB.t[c]);
    // in linea: il contenitore porta l'allineamento sulla riga e scorre se la formula è più larga del testo
    const va = (raw.match(/^<svg style='vertical-align:([-\d.]+ex)'/) || [])[1] || '0';
    h = display ? `<span class="mxd">${svg}</span>` : `<span class="mx" style="vertical-align:${va}">${svg}</span>`;
  }
  else { mathMiss.push(k); h = `<span class="${display ? 'mxd' : 'mx'} mx-alt">${texFallback(tex)}</span>`; }
  MATH_CACHE.set(k, h);
  return h;
}
const mathSeg = p => p.startsWith('$$') ? mathHTML(p.slice(2, -2), true) : mathHTML(p.slice(1, -1), false);

/* rete di sicurezza: una formula non pre-renderizzata diventa testo leggibile, mai codice TeX */
const TEX_SYM = {
  alpha: 'α', beta: 'β', gamma: 'γ', delta: 'δ', epsilon: 'ε', varepsilon: 'ε', theta: 'θ', vartheta: 'ϑ', lambda: 'λ', mu: 'μ',
  pi: 'π', rho: 'ρ', sigma: 'σ', tau: 'τ', phi: 'φ', varphi: 'φ', omega: 'ω', Gamma: 'Γ', Delta: 'Δ', Theta: 'Θ', Phi: 'Φ', Omega: 'Ω',
  Sigma: 'Σ', partial: '∂', nabla: '∇', infty: '∞', le: '≤', leq: '≤', ge: '≥', geq: '≥', ne: '≠', neq: '≠', to: '→', rightarrow: '→',
  Rightarrow: '⇒', implies: '⇒', Leftarrow: '⇐', Leftrightarrow: '⇔', iff: '⇔', mapsto: '↦', in: '∈', notin: '∉', subset: '⊂',
  subseteq: '⊆', cup: '∪', cap: '∩', emptyset: '∅', forall: '∀', exists: '∃', cdot: '·', cdots: '⋯', ldots: '…', dots: '…', times: '×',
  pm: '±', approx: '≈', sim: '∼', equiv: '≡', int: '∫', iint: '∬', iiint: '∭', oint: '∮', sum: '∑', prod: '∏', circ: '∘', neg: '¬',
  langle: '⟨', rangle: '⟩', lVert: '‖', rVert: '‖', Vert: '‖', vert: '|', mid: '|', quad: ' ', qquad: '  ', setminus: '∖'
};
function texFallback(tex) {
  const arg = (s, i) => {                                   // legge {…} o un singolo carattere da s[i]
    while (s[i] === ' ') i++;
    if (s[i] !== '{') return [s[i] || '', i + 1];
    let d = 0, j = i;
    for (; j < s.length; j++) { if (s[j] === '{') d++; else if (s[j] === '}' && --d === 0) break; }
    return [s.slice(i + 1, j), j + 1];
  };
  const conv = s => {
    let out = '', i = 0;
    while (i < s.length) {
      const c = s[i];
      if (c === '\\') {
        const m = s.slice(i + 1).match(/^([a-zA-Z]+|.)/); const name = m ? m[1] : ''; i += 1 + name.length;
        if (name === 'frac' || name === 'dfrac' || name === 'tfrac') {
          const [a, i1] = arg(s, i); const [b, i2] = arg(s, i1); i = i2; out += `(${conv(a)})/(${conv(b)})`;
        } else if (name === 'sqrt') { const [a, i1] = arg(s, i); i = i1; out += `√(${conv(a)})`; }
        else if (/^(text|mathrm|mathbf|mathit|operatorname|textbf|boldsymbol|vec|overline|bar|hat|tilde)$/.test(name)) {
          const [a, i1] = arg(s, i); i = i1; out += conv(a);
        } else if (name === 'mathbb') { const [a, i1] = arg(s, i); i = i1; out += ({ R: 'ℝ', N: 'ℕ', Z: 'ℤ', Q: 'ℚ', C: 'ℂ' })[a] || a; }
        else if (/^(left|right|big|Big|bigg|Bigg|displaystyle|limits|nolimits)$/.test(name)) { /* solo spaziatura */ }
        else if (name === ',' || name === ';' || name === ':' || name === ' ') out += ' ';
        else if (name === '!') { /* nulla */ }
        else if (name === '{' || name === '}') out += name;
        else if (name === '|') out += '‖';
        else if (name === '\\') out += '; ';
        else out += TEX_SYM[name] || name;
      } else if (c === '^' || c === '_') {
        const [a, i1] = arg(s, i + 1); i = i1; const t = c === '^' ? 'sup' : 'sub'; out += `<${t}>${conv(a)}</${t}>`;
      } else if (c === '{' || c === '}') { i++; }
      else if (c === '&') { out += ' '; i++; }
      else { out += esc(c); i++; }
    }
    return out;
  };
  try { return conv(String(tex)); } catch (e) { return esc(tex); }
}

/* compatibilità: converte le formule rimaste come testo $…$ dentro un elemento */
function typeset(el) {
  if (!el) return Promise.resolve();
  const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, {
    acceptNode: n => n.nodeValue.includes('$') && !(n.parentElement && n.parentElement.closest('script,style,textarea,code,svg'))
      ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT
  });
  const nodes = []; while (w.nextNode()) nodes.push(w.currentNode);
  for (const n of nodes) {
    const parts = n.nodeValue.split(MATH_SPLIT); if (parts.length < 2) continue;
    const box = document.createElement('span');
    box.innerHTML = parts.map((p, i) => i % 2 ? mathSeg(p) : esc(p)).join('');
    n.replaceWith(...box.childNodes);
  }
  requestAnimationFrame(() => markOverflow(el));
  return Promise.resolve();
}
/* una formula più larga della colonna sfuma a destra: segnala che si può scorrere */
const fadeMath = e => e.classList.toggle('more', e.scrollLeft + e.clientWidth < e.scrollWidth - 2);
function markOverflow(root) { (root || document).querySelectorAll('.mx,.mxd').forEach(fadeMath); }
document.addEventListener('scroll', e => { const t = e.target; if (t.classList && (t.classList.contains('mx') || t.classList.contains('mxd'))) fadeMath(t); }, true);
window.addEventListener('resize', () => markOverflow());

/* ---------------- suoni sintetizzati (nessun file esterno) ---------------- */
let AC = null;
function tone(seq) {
  if (!S.settings.sound) return;
  try {
    AC = AC || new (window.AudioContext || window.webkitAudioContext)();
    const t0 = AC.currentTime + 0.01;
    seq.forEach(([f, d, at = 0, type = 'sine', vol = 0.07]) => {
      const o = AC.createOscillator(), g = AC.createGain();
      o.type = type; o.frequency.value = f; o.connect(g); g.connect(AC.destination);
      g.gain.setValueAtTime(0.0001, t0 + at); g.gain.exponentialRampToValueAtTime(vol, t0 + at + 0.012);
      g.gain.exponentialRampToValueAtTime(0.0001, t0 + at + d);
      o.start(t0 + at); o.stop(t0 + at + d + 0.02);
    });
  } catch (e) { }
}
const SFX = {
  ok: () => tone([[660, .12], [990, .18, .08]]),
  ko: () => tone([[180, .22, 0, 'triangle', .09], [140, .25, .06, 'triangle', .07]]),
  stamp: () => tone([[90, .25, 0, 'square', .05], [60, .3, .02, 'sine', .12]]),
  tick: () => tone([[1200, .03, 0, 'square', .02]]),
  fanfare: () => tone([[523, .14], [659, .14, .12], [784, .16, .24], [1046, .4, .38]])
};

/* ---------------- toast, sheet ---------------- */
function toast(msg, opts = {}) {
  const box = $('#toasts'); const t = document.createElement('div');
  t.className = 'toast'; t.innerHTML = icon(opts.icon || 'info') + '<span>' + msg + '</span>' + (opts.action ? `<button type="button">${esc(opts.action)}</button>` : '');
  box.appendChild(t);
  if (opts.action) t.querySelector('button').onclick = () => { opts.onAction && opts.onAction(); t.remove(); };
  setTimeout(() => t.remove(), opts.ms || 3200);
  typeset(t);
}
function openSheet(html, onMount) {
  const sh = $('#sheet');
  sh.innerHTML = `<div class="sheet-card" role="dialog" aria-modal="true">${html}</div>`;
  sh.hidden = false;
  const close = () => { sh.hidden = true; sh.innerHTML = ''; document.removeEventListener('keydown', onKey); };
  const onKey = e => { if (e.key === 'Escape') close(); };
  document.addEventListener('keydown', onKey);
  sh.onclick = e => { if (e.target === sh || e.target.closest('[data-close]')) close(); };
  onMount && onMount(sh.firstElementChild, close);
  typeset(sh);
  const f = sh.querySelector('button,a,[tabindex]'); f && f.focus();
  return close;
}

/* ---------------- tema ---------------- */
function applyTheme() {
  const t = S.settings.theme;
  if (t === 'light' || t === 'dark') document.documentElement.setAttribute('data-theme', t);
  else document.documentElement.removeAttribute('data-theme');
}
const isDark = () => {
  const t = document.documentElement.getAttribute('data-theme');
  if (t) return t === 'dark';
  return window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches;
};
const cssVar = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
