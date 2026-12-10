/* ---------------------------------------------------------------- simulazione: solo quesiti dei capitoli 9 e 10 */
let SIM = null, SIMT = 0;
const REALVF = CON.flatMap(c => c.real), REALMC = MET.flatMap(m => m.q);
const SHEETS = D.sheets.filter(s => s.q.length).sort((a, b) => a.id.localeCompare(b.id));
const MIN_PER_Q = 3.5;      // stima mia: 45 minuti per un foglio di 13 quesiti
function scoreMode(src, sheet, mode) {
  if (src === 'sheet' && sheet) {
    const r = D.rules[sheet.era].modi, m = r.length > 1 && mode === 'new' ? r[1] : r[0];
    return { vf: m.vf, mc: m.mc, printed: true };
  }
  return mode === 'new' ? { vf: [1, -1], mc: [3, -1] } : { vf: [2, -1], mc: [3, -1] };
}
const maxOf = (ids, sm) => ids.reduce((t, i) => t + sm[EX[i].k][0], 0);
function viewSimSetup() {
  const p = S.pf, sheet = SHEETS.find(s => s.id === p.sheet) || SHEETS[SHEETS.length - 1];
  const sec = SECBY[p.sec] || SECS[SECS.length - 2];
  const opt = (v, t, d) => '<label class="choice"><input type="radio" name="src" data-pf="src" value="' + v + '"' + (p.src === v ? ' checked' : '') + '><span><b>' + t + '</b><small>' + d + '</small></span></label>';
  const era = D.rules[sheet.era];
  let h = '<div class="col"><p class="crumb">Simula</p><h1 class="h1">Simulazione sui capitoli 9 e 10</h1>'
    + '<p class="lead">Rispondi senza aiuti, poi vedi il punteggio con le regole vere e la correzione. Le risposte contano anche per il ripasso e per la stima. I quesiti sono solo quelli veri dei fogli.</p>'
    + '<div class="setup">'
    + opt('random', 'Una prova mista', 'Quattro Vero/Falso e tre multiple veri, dando la precedenza a quelli che non hai ancora fatto.')
    + opt('sheet', 'La parte di un foglio vero', 'Esattamente i quesiti dei capitoli 9 e 10 di un appello passato, con le sue regole di punteggio.')
    + (p.src === 'sheet' ? '<div style="padding:0 0 0 2.1rem"><select data-pf="sheet" aria-label="Foglio">' + SHEETS.map(s => '<option value="' + s.id + '"' + (s.id === sheet.id ? ' selected' : '') + '>' + esc(s.l) + ' (' + s.q.length + ' quesiti)</option>').join('') + '</select><p class="small" style="margin:.4rem 0 0">' + era.righe.map(esc).join('<br>') + '</p></div>' : '')
    + opt('sec', 'Una sezione sola', 'Fino a otto quesiti di una sezione, veri e, se mancano, nuovi.')
    + (p.src === 'sec' ? '<div style="padding:0 0 0 2.1rem"><select data-pf="sec" aria-label="Sezione">' + SECS.map(s => '<option value="' + s.n + '"' + (s.n === sec.n ? ' selected' : '') + '>' + s.n + ' · ' + esc(plain(D.sect[s.n])) + '</option>').join('') + '</select></div>' : '')
    + opt('vf', 'Solo Vero/Falso', 'Otto Vero/Falso veri di seguito, per allenare la rapidità.')
    + opt('mc', 'Solo multiple', 'Cinque multiple vere di seguito.')
    + '</div>';
  const printed = p.src === 'sheet' && D.rules[sheet.era].modi.length < 2;
  h += '<h2 class="h3">Punteggio</h2>' + (printed ? '<p class="small">Questo foglio stampa una sola regola: la uso così com’è.</p>' : '<div class="setup"><label class="choice"><input type="radio" name="mode" data-pf="mode" value="old"' + (p.mode !== 'new' ? ' checked' : '') + '><span><b>Vecchia modalità</b><small>Vero/Falso +2 / −1, multiple +3 / −1.</small></span></label>'
    + '<label class="choice"><input type="radio" name="mode" data-pf="mode" value="new"' + (p.mode === 'new' ? ' checked' : '') + '><span><b>Nuova modalità</b><small>Vero/Falso +1 / −1, multiple +3 / −1. Qui sbagliare un Vero/Falso a caso non conviene: lascia in bianco se non sai.</small></span></label></div>');
  h += '<label class="choice" style="margin:.8rem 0"><input type="checkbox" data-pf="timer"' + (p.timer ? ' checked' : '') + '><span><b>Con il cronometro</b><small>La durata dell’esame non è stampata sui fogli. Uso circa ' + String(MIN_PER_Q).replace('.', ',') + ' minuti a quesito: è una mia stima, serve solo per sentire il ritmo.</small></span></label>';
  h += '<p class="small">La soglia dei fogli (' + THR + ' su 33) vale per il foglio intero: qui vedi la percentuale dei punti che hai preso, da confrontare con il ' + pct(THR / 33) + '% che serve in media.</p>';
  h += '<div class="row"><button type="button" class="btn" data-act="simstart">Comincia la simulazione</button></div></div>';
  return h;
}
function simStart() {
  const p = S.pf; let ids, label, sheet = null;
  if (p.src === 'sheet') { sheet = SHEETS.find(s => s.id === p.sheet) || SHEETS[SHEETS.length - 1]; ids = sheet.q.map(q => q[1]); label = sheet.l; }
  else if (p.src === 'sec') { const s = SECBY[p.sec] || SECS[SECS.length - 2]; const real = s.vfq.filter(isReal).concat(s.mcReal); ids = order(real.length >= 4 ? real : real.concat(s.vfq.filter(i => !isReal(i)), s.mcNew)).slice(0, 8); label = 'Sezione ' + s.n; }
  else if (p.src === 'vf') { ids = order(REALVF).slice(0, 8); label = 'Otto Vero/Falso'; }
  else if (p.src === 'mc') { ids = order(REALMC).slice(0, 5); label = 'Cinque multiple'; }
  else { ids = order(REALVF).slice(0, 4).concat(order(REALMC).slice(0, 3)); label = 'Prova mista'; }
  const sm = scoreMode(p.src, sheet, p.mode);
  SIM = { ids, label, sm, max: maxOf(ids, sm), ans: {}, t0: Date.now(), limit: p.timer ? Math.round(ids.length * MIN_PER_Q * 60 * 1000) : 0, res: null };
  location.hash = '#/sim/run';
}
function fmtT(ms) { const s = Math.abs(Math.round(ms / 1000)); return (ms < 0 ? '−' : '') + String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0'); }
function simCard(id, i) {
  const e = EX[id];
  return '<div class="sq-q" id="sq-' + id + '"><p class="small" style="margin:0 0 .3rem"><b>Domanda ' + (i + 1) + '</b> · ' + (e.k === 'vf' ? 'Vero/Falso, +' + SIM.sm.vf[0] + ' / ' + String(SIM.sm.vf[1]).replace('-', '−') : 'Multipla, +' + SIM.sm.mc[0] + ' / ' + String(SIM.sm.mc[1]).replace('-', '−')) + '</p>'
    + qcard(id, null, { sim: true, sel: SIM.ans[id], nohead: true }) + '</div>';
}
function viewSimRun() {
  if (!SIM || SIM.res) { location.hash = '#/sim'; return ''; }
  const done = SIM.ids.filter(i => SIM.ans[i] && SIM.ans[i] !== '-').length;
  return '<div class="col"><div class="simbar"><span id="simcount">' + done + ' risposte su ' + SIM.ids.length + '</span>' + (SIM.limit ? '<span class="timer" id="timer">' + fmtT(SIM.limit) + '</span>' : '') + '<button type="button" class="btn sm" data-act="simfin">Consegna</button></div>'
    + '<p class="small">Tocca la risposta per sceglierla, tocca di nuovo per toglierla. Quello che lasci in bianco vale 0.</p>' + SIM.ids.map(simCard).join('')
    + '<div class="row" style="margin:1rem 0"><button type="button" class="btn" data-act="simfin">Consegna</button></div></div>';
}
function simTick() {
  const el = $('#timer'); if (!el || !SIM || !SIM.limit) return;
  const left = SIM.t0 + SIM.limit - Date.now();
  el.textContent = fmtT(left);
  el.classList.toggle('low', left < Math.min(5 * 60 * 1000, SIM.limit / 5));
}
function simAns(id, v) {
  SIM.ans[id] = SIM.ans[id] === v ? '-' : v;
  const el = $('#qc-' + id); if (el) { el.outerHTML = qcard(id, null, { sim: true, sel: SIM.ans[id], nohead: true }); markOverflow($('#sq-' + id)); }
  const done = SIM.ids.filter(i => SIM.ans[i] && SIM.ans[i] !== '-').length;
  const c = $('#simcount'); if (c) c.textContent = done + ' risposte su ' + SIM.ids.length;
}
function simFinish() {
  if (!SIM || SIM.res) return;
  const sm = SIM.sm; let pts = 0, ok = 0, bad = 0, blank = 0;
  SIM.ids.forEach(id => {
    const v = SIM.ans[id], e = EX[id];
    if (!v || v === '-') { blank++; return; }
    const good = v === rightOf(id);
    pts += good ? sm[e.k][0] : sm[e.k][1];
    if (good) ok++; else bad++;
    record(id, good);
  });
  SIM.res = { pts, ok, bad, blank, secs: Math.round((Date.now() - SIM.t0) / 1000) };
  S.sim.unshift({ t: Date.now(), label: SIM.label, pts, max: SIM.max });
  S.sim = S.sim.slice(0, 30); save();
  location.hash = '#/sim/res';
}
function viewSimRes() {
  if (!SIM || !SIM.res) { location.hash = '#/sim'; return ''; }
  const r = SIM.res, sm = SIM.sm, fr = SIM.max ? Math.max(0, r.pts) / SIM.max : 0;
  let h = '<div class="col"><p class="crumb"><a href="#/sim">← Simula</a> · ' + esc(SIM.label) + '</p>'
    + '<div class="score ' + (fr >= THR / 33 ? 'pass' : 'fail') + '"><span class="small">Il tuo punteggio</span><b>' + String(r.pts).replace('-', '−') + '</b>'
    + '<span class="small">su ' + SIM.max + ' · ' + pct(fr) + '% dei punti possibili (per la soglia ' + THR + ' su 33 serve in media il ' + pct(THR / 33) + '%)</span>'
    + '<div class="brk" style="margin-top:.8rem"><span>' + plural(r.ok, 'giusta', 'giuste') + '</span><span>' + plural(r.bad, 'sbagliata', 'sbagliate') + '</span><span>' + r.blank + ' in bianco</span><span>' + Math.floor(r.secs / 60) + ' min ' + (r.secs % 60) + ' s</span></div></div>';
  if (r.bad && sm.vf[0] === 1) h += '<p class="small">Con il Vero/Falso a +1 / −1, rispondere a caso vale in media 0: i Vero/Falso sbagliati ti costano quanto quelli giusti ti danno.</p>';
  const ex = SIM.ids.filter(i => SIM.ans[i] && SIM.ans[i] !== '-' && SIM.ans[i] !== rightOf(i)).length;
  h += '<div class="row" style="margin:1rem 0"><a class="btn" href="#/sim">Un’altra simulazione</a>' + (ex || r.blank ? '<button type="button" class="btn sec" data-act="simwrong">Rifai quelle che non hai preso</button>' : '') + '</div>';
  h += '<h2 class="h2">Correzione</h2>';
  SIM.ids.forEach((id, i) => {
    const v = SIM.ans[id] || '-', st = { v, ok: v !== '-' && v === rightOf(id) };
    h += '<div class="sq-q"><p class="small" style="margin:0 0 .3rem"><b>Domanda ' + (i + 1) + '</b> · ' + (isReal(id) ? esc(srcLabel(id)) : 'nuovo') + '</p>' + qcard(id, st, { simres: true, fold: true, nohead: true }) + '</div>';
  });
  return h + '</div>';
}
