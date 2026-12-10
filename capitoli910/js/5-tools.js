/* ---------------------------------------------------------------- strumenti interattivi (calcolati nel browser, senza formule disegnate) */
const MINUS = '−';
function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a || 1; }
class Fr {
  constructor(n, d) { d = d === undefined ? 1 : d; if (d < 0) { n = -n; d = -d; } const g = gcd(n, d); this.n = n / g; this.d = d / g; }
  add(o) { return new Fr(this.n * o.d + o.n * this.d, this.d * o.d); }
  sub(o) { return new Fr(this.n * o.d - o.n * this.d, this.d * o.d); }
  mul(o) { return new Fr(this.n * o.n, this.d * o.d); }
  div(o) { return new Fr(this.n * o.d, this.d * o.n); }
  neg() { return new Fr(-this.n, this.d); }
  isZero() { return this.n === 0; }
  cmp(o) { const x = this.n * o.d - o.n * this.d; return x < 0 ? -1 : x > 0 ? 1 : 0; }
  val() { return this.n / this.d; }
}
const fs = f => (f.n < 0 ? MINUS : '') + Math.abs(f.n) + (f.d !== 1 ? '/' + f.d : '');
const fi = n => new Fr(n, 1);
function parseFr(s) {
  s = String(s).trim().replace(MINUS, '-').replace(',', '.');
  let m = s.match(/^(-?\d+)\s*\/\s*(\d+)$/);
  if (m) return +m[2] ? new Fr(+m[1], +m[2]) : null;
  m = s.match(/^(-?)(\d+)(?:\.(\d{1,4}))?$/);
  if (m) { const k = m[3] ? Math.pow(10, m[3].length) : 1; return new Fr((m[1] ? -1 : 1) * (+m[2] * k + (m[3] ? +m[3] : 0)), k); }
  return null;
}
const iv = x => { x = parseInt(x, 10); return isFinite(x) ? x : 0; };
const xp = j => j === 0 ? '' : j === 1 ? '<i>x</i>' : '<i>x</i><sup>' + j + '</sup>';
function polyHTML(co) {
  const js = Object.keys(co).map(Number).filter(j => !co[j].isZero()).sort((a, b) => b - a);
  if (!js.length) return '0';
  return js.map((j, i) => {
    const c = co[j], neg = c.n < 0, ab = new Fr(Math.abs(c.n), c.d);
    const body = j === 0 ? fs(ab) : (ab.n === 1 && ab.d === 1) ? xp(j) : (ab.d === 1 ? String(ab.n) : '(' + fs(ab) + ')') + xp(j);
    return (i === 0 ? (neg ? MINUS : '') : (neg ? ' ' + MINUS + ' ' : ' + ')) + body;
  }).join('');
}
const expo = c => c.isZero() ? '1' : 'e<sup>' + (c.n === 1 && c.d === 1 ? '' : c.n === -1 && c.d === 1 ? MINUS : c.d === 1 ? fs(c) : '(' + fs(c) + ')') + '<i>x</i></sup>';
const lam = v => fs(v);

/* ---------------------------------------------------------------- albero delle decisioni */
const TREES = {};
const TREEDEF = {
  serie: { start: 's-inizio', t: 'Quale criterio uso per questa serie?', lead: 'Rispondi a una domanda alla volta: l’albero ti porta al criterio e ti dice che cosa scrivere nel compito.' },
  eq: { start: 'e-inizio', t: 'Che equazione differenziale ho?', lead: 'Dal tipo di equazione al metodo, e che cosa non dimenticare.' },
};
function treeHTML(id) {
  const def = TREEDEF[id], st = TREES[id] || (TREES[id] = { path: [] });
  const cur = st.path.length ? st.path[st.path.length - 1].to : def.start, node = D.tree[cur];
  let h = '<div class="tree">';
  if (st.path.length) h += '<div class="trail" aria-label="Le tue risposte"><span><button type="button" data-act="tjump" data-tool="' + id + '" data-i="0">Inizio</button></span>' + st.path.map((p, i) => '<span>' + (i < st.path.length - 1 ? '<button type="button" data-act="tjump" data-tool="' + id + '" data-i="' + (i + 1) + '">' + fx(p.t) + '</button>' : fx(p.t)) + '</span>').join('') + '</div>';
  h += '<div class="tq' + (node.o.length ? '' : ' end') + '">' + fx(node.d);
  if (node.o.length) h += '<div class="topts">' + node.o.map((o, i) => '<button type="button" class="topt" data-act="tnode" data-tool="' + id + '" data-i="' + i + '">' + fx(o.t) + '</button>').join('') + '</div>';
  h += '</div><div class="row" style="margin-top:.8rem">' + (st.path.length ? '<button type="button" class="btn sm sec" data-act="tback" data-tool="' + id + '">← Indietro</button><button type="button" class="btn sm ghost" data-act="tjump" data-tool="' + id + '" data-i="0">Ricomincia</button>' : '') + '</div></div>';
  return h;
}
function treeStep(id, i) {
  const def = TREEDEF[id], st = TREES[id] || (TREES[id] = { path: [] });
  const cur = st.path.length ? st.path[st.path.length - 1].to : def.start, o = D.tree[cur].o[i];
  if (o) st.path.push({ from: cur, t: o.t, to: o.to });
}

/* ---------------------------------------------------------------- soluzione particolare (somiglianza) */
function rootsOf(a, b) {
  const dl = a * a - 4 * b, r = Math.sqrt(Math.abs(dl)), sq = Math.round(r), perfect = sq * sq === Math.abs(dl);
  if (dl > 0) {
    if (perfect) { const l1 = new Fr(-a + sq, 2), l2 = new Fr(-a - sq, 2); return { dl, kind: 'reali', l1, l2, txt: lam(l1) + ' e ' + lam(l2), gen: 'c<sub>1</sub>' + expo(l1) + ' + c<sub>2</sub>' + expo(l2) }; }
    return { dl, kind: 'reali', txt: '(' + (-a) + ' ± √' + dl + ')/2', gen: 'c<sub>1</sub>e<sup>λ<sub>1</sub><i>x</i></sup> + c<sub>2</sub>e<sup>λ<sub>2</sub><i>x</i></sup>' };
  }
  if (dl === 0) { const l = new Fr(-a, 2); return { dl, kind: 'doppia', l1: l, txt: lam(l) + ' (doppia)', gen: '(c<sub>1</sub> + c<sub>2</sub><i>x</i>)' + (l.isZero() ? '' : expo(l)) }; }
  const al = new Fr(-a, 2), be = perfect ? lam(new Fr(sq, 2)) : '√' + (-dl) + '/2';
  return { dl, kind: 'complesse', txt: lam(al) + ' ± i' + be, gen: (al.isZero() ? '' : expo(al)) + '(c<sub>1</sub> cos ' + (be === '1' ? '' : be) + '<i>x</i> + c<sub>2</sub> sin ' + (be === '1' ? '' : be) + '<i>x</i>)' };
}
const SOMI_DEF = { mode: 'esp', a: '-3', b: '2', mu: '1', p2: '0', p1: '1', p0: '0', om: '2', cc: '1', cs: '0' };
function somiForm(v) {
  const inp = (n, l, w) => '<label>' + l + '<input type="number" step="1" data-tv="' + n + '" value="' + esc(v[n]) + '" inputmode="numeric"' + (w ? ' ' + w : '') + '></label>';
  let h = '<div class="panel"><p style="margin:0 0 .5rem"><b>L’equazione</b> <i>y</i>″ + <i>a</i><i>y</i>′ + <i>b</i><i>y</i> = termine noto</p><div class="fgrid">' + inp('a', 'a') + inp('b', 'b') + '</div>'
    + '<div class="seg"><label class="choice" style="padding:.4rem .7rem"><input type="radio" name="somimode" data-tv="mode" value="esp"' + (v.mode === 'esp' ? ' checked' : '') + '><span><b>Polinomio · esponenziale</b></span></label><label class="choice" style="padding:.4rem .7rem"><input type="radio" name="somimode" data-tv="mode" value="trig"' + (v.mode === 'trig' ? ' checked' : '') + '><span><b>Coseno e seno</b></span></label></div>';
  if (v.mode === 'esp') h += '<p style="margin:0 0 .3rem">Termine noto <i>P</i>(<i>x</i>) e<sup>μ<i>x</i></sup> con <i>P</i> = <i>p</i><sub>2</sub><i>x</i><sup>2</sup> + <i>p</i><sub>1</sub><i>x</i> + <i>p</i><sub>0</sub></p><div class="fgrid">' + inp('mu', 'μ') + inp('p2', 'p₂') + inp('p1', 'p₁') + inp('p0', 'p₀') + '</div>';
  else h += '<p style="margin:0 0 .3rem">Termine noto <i>C</i><sub>c</sub> cos ω<i>x</i> + <i>C</i><sub>s</sub> sin ω<i>x</i></p><div class="fgrid">' + inp('om', 'ω (≥ 1)', 'min="1"') + inp('cc', 'C cos') + inp('cs', 'C sin') + '</div>';
  return h + '<p class="small" style="margin:0">Numeri interi. Per un termine come e<sup>μ<i>x</i></sup> cos ω<i>x</i> vale la stessa regola con la radice μ + iω.</p></div>';
}
function somiOut(v) {
  const a = iv(v.a), b = iv(v.b), r = rootsOf(a, b);
  const chr = '<i>λ</i><sup>2</sup> ' + (a < 0 ? MINUS : '+') + ' ' + (Math.abs(a) === 1 ? '' : Math.abs(a)) + '<i>λ</i> ' + (b < 0 ? MINUS : '+') + ' ' + Math.abs(b) + ' = 0';
  let h = '<ol class="steps"><li><b>Equazione caratteristica.</b> ' + chr + ', con Δ = <i>a</i><sup>2</sup> ' + MINUS + ' 4<i>b</i> = ' + (r.dl < 0 ? MINUS : '') + Math.abs(r.dl) + '. Radici: ' + r.txt + '.</li>'
    + '<li><b>Integrale generale dell’omogenea.</b> <i>y</i><sub>0</sub> = ' + r.gen + '.</li>';
  if (v.mode === 'trig') {
    const w = Math.max(1, iv(v.om)), cc = fi(iv(v.cc)), cs = fi(iv(v.cs)), rr = b - w * w, ss = a * w;
    if (cc.isZero() && cs.isZero()) return h + '</ol><div class="out warn">Il termine noto è nullo: l’equazione è omogenea e <i>y</i><sub>P</sub> = 0.</div>';
    const res = rr === 0 && ss === 0;
    h += '<li><b>Risonanza?</b> Si controlla se ±iω = ±i' + w + ' è radice: <i>p</i>(iω) = (<i>b</i> ' + MINUS + ' ω<sup>2</sup>) + i<i>a</i>ω = ' + (rr < 0 ? MINUS : '') + Math.abs(rr) + ' + i·' + (ss < 0 ? MINUS : '') + Math.abs(ss) + '. ' + (res ? 'È zero: <b>risonanza</b>, <i>k</i> = 1.' : 'Non è zero: nessuna risonanza, <i>k</i> = 0.') + '</li>';
    if (res) {
      const A = cs.neg().div(fi(2 * w)), B = cc.div(fi(2 * w));
      h += '<li><b>Forma da cercare.</b> <i>y</i><sub>P</sub> = <i>x</i>(<i>A</i> cos ' + w + '<i>x</i> + <i>B</i> sin ' + w + '<i>x</i>).</li>'
        + '<li><b>Sostituzione.</b> Derivando due volte si trova <i>y</i>″ + ' + w * w + '<i>y</i> = ' + 2 * w + '(<i>B</i> cos ' + w + '<i>x</i> ' + MINUS + ' <i>A</i> sin ' + w + '<i>x</i>). Uguagliando ai coefficienti del termine noto: ' + 2 * w + '<i>B</i> = ' + iv(v.cc) + ' e ' + MINUS + 2 * w + '<i>A</i> = ' + iv(v.cs) + ', quindi <i>B</i> = ' + fs(B) + ' e <i>A</i> = ' + fs(A) + '.</li></ol>'
        + '<div class="out"><b>y<sub>P</sub> = <i>x</i>(' + fs(A) + ' cos ' + w + '<i>x</i> + ' + fs(B) + ' sin ' + w + '<i>x</i>)</b><p style="margin:.4rem 0 0">Integrale generale: <i>y</i> = <i>y</i><sub>0</sub> + <i>y</i><sub>P</sub>.</p></div>';
    } else {
      const det = rr * rr + ss * ss, A = new Fr(rr * iv(v.cc) - ss * iv(v.cs), det), B = new Fr(ss * iv(v.cc) + rr * iv(v.cs), det);
      h += '<li><b>Forma da cercare.</b> <i>y</i><sub>P</sub> = <i>A</i> cos ' + w + '<i>x</i> + <i>B</i> sin ' + w + '<i>x</i>: servono <b>entrambi</b>, anche se il termine noto ha solo uno dei due.</li>'
        + '<li><b>Sostituzione.</b> I coefficienti di cos e di sin danno il sistema: ' + rr + '<i>A</i> + ' + ss + '<i>B</i> = ' + iv(v.cc) + ' e ' + MINUS + ss + '<i>A</i> + ' + rr + '<i>B</i> = ' + iv(v.cs) + ', con determinante ' + det + ' ≠ 0.</li></ol>'
        + '<div class="out"><b>y<sub>P</sub> = ' + fs(A) + ' cos ' + w + '<i>x</i> + ' + fs(B) + ' sin ' + w + '<i>x</i></b><p style="margin:.4rem 0 0">Integrale generale: <i>y</i> = <i>y</i><sub>0</sub> + <i>y</i><sub>P</sub>.</p></div>';
    }
    return h;
  }
  const mu = iv(v.mu), P = [fi(iv(v.p0)), fi(iv(v.p1)), fi(iv(v.p2))];
  while (P.length && P[P.length - 1].isZero()) P.pop();
  if (!P.length) return h + '</ol><div class="out warn">Il termine noto è nullo: l’equazione è omogenea e <i>y</i><sub>P</sub> = 0.</div>';
  const m = P.length - 1, c0 = mu * mu + a * mu + b, c1 = 2 * mu + a, k = c0 !== 0 ? 0 : c1 !== 0 ? 1 : 2;
  h += '<li><b>Risonanza?</b> Si calcola <i>p</i>(μ) = μ<sup>2</sup> + <i>a</i>μ + <i>b</i> = ' + (c0 < 0 ? MINUS : '') + Math.abs(c0) + (c0 !== 0 ? ': μ = ' + mu + ' non è radice, <i>k</i> = 0, nessuna risonanza.' : ': μ = ' + mu + ' è radice. ')
    + (c0 === 0 ? 'Poi <i>p</i>′(μ) = 2μ + <i>a</i> = ' + (c1 < 0 ? MINUS : '') + Math.abs(c1) + (c1 !== 0 ? ': radice semplice, <i>k</i> = 1.' : ': radice doppia, <i>k</i> = 2.') : '') + '</li>';
  const names = 'ABC'.split(''), form = []; for (let j = m; j >= 0; j--) form.push(names[m - j] + (j > 0 ? xp(j) : ''));
  h += '<li><b>Forma da cercare.</b> <i>y</i><sub>P</sub> = ' + (k ? (k === 1 ? '<i>x</i>' : '<i>x</i><sup>2</sup>') : '') + '(' + form.join(' + ') + ')' + (mu === 0 ? '' : expo(fi(mu))) + ': il polinomio ha lo <b>stesso grado</b> (' + m + ') del termine noto' + (k ? ', moltiplicato per <i>x</i>' + (k === 2 ? '<sup>2</sup>' : '') + ' per la risonanza' : '') + '.</li>';
  h += '<li><b>Si pone <i>y</i><sub>P</sub> = <i>u</i>(<i>x</i>)' + (mu === 0 ? '' : 'e<sup>' + (mu === 1 ? '' : mu < 0 ? MINUS + Math.abs(mu) : mu) + '<i>x</i></sup>') + '.</b> Allora l’equazione diventa <i>u</i>″' + [[c1, '<i>u</i>′'], [c0, '<i>u</i>']].filter(t => t[0] !== 0).map(t => ' ' + (t[0] < 0 ? MINUS : '+') + ' ' + (Math.abs(t[0]) === 1 ? '' : Math.abs(t[0])) + t[1]).join('') + ' = ' + polyHTML(Object.fromEntries(P.map((c, j) => [j, c]))) + ' (il fattore e<sup>μ<i>x</i></sup> si semplifica).</li>';
  const coef = (r, j) => r === 0 ? fi(c0) : r === 1 ? fi(c1 * (j + 1)) : fi((j + 2) * (j + 1));
  const q = {};
  for (let j = m; j >= 0; j--) { let rhs = P[j]; for (let r = k + 1; r <= 2; r++) if (q[j + r]) rhs = rhs.sub(coef(r, j).mul(q[j + r])); q[j + k] = rhs.div(coef(k, j)); }
  h += '<li><b>Coefficienti.</b> Si confrontano le potenze di <i>x</i> dalla più alta: ' + Object.keys(q).map(Number).sort((x, y) => y - x).map(j => 'coeff. di <i>x</i><sup>' + j + '</sup> in <i>u</i> = ' + fs(q[j])).join('; ') + '.</li></ol>';
  h += '<div class="out"><b>y<sub>P</sub> = (' + polyHTML(q) + ')' + (mu === 0 ? '' : expo(fi(mu))) + '</b><p style="margin:.4rem 0 0">Integrale generale: <i>y</i> = <i>y</i><sub>0</sub> + <i>y</i><sub>P</sub>. Le due costanti si fissano <b>dopo</b>, con i dati iniziali sulla soluzione completa.</p></div>';
  return h;
}

/* ---------------------------------------------------------------- somme parziali */
const SERIES = {
  geom: { n: 'Geometrica Σ qⁿ (da n = 0)', p: [['q', 'q', -1.4, 1.4, 0.05, 0.6]], from: 0, term: (n, p) => Math.pow(p.q, n), lim: p => Math.abs(p.q) < 1 ? 1 / (1 - p.q) : null,
    say: p => Math.abs(p.q) < 1 ? 'Converge perché |q| < 1: la somma è 1/(1 − q) = ' + num(1 / (1 - p.q)) + '.' : 'Non converge: con |q| ≥ 1 il termine qⁿ non tende a 0 (condizione necessaria).' },
  arm: { n: 'Armonica generalizzata Σ 1/nᵖ', p: [['p', 'p', 0.3, 3, 0.1, 1]], from: 1, term: (n, p) => Math.pow(n, -p.p), lim: p => Math.abs(p.p - 2) < 1e-9 ? Math.PI * Math.PI / 6 : null,
    say: p => p.p > 1.0001 ? 'Converge perché p > 1 (confronto con l’integrale). La convergenza è lenta quando p è vicino a 1.' : 'Non converge: con p ≤ 1 le somme crescono senza limite, anche se il termine tende a 0.' },
  alt: { n: 'Alternata Σ (−1)ⁿ⁺¹/nᵖ', p: [['p', 'p', 0.3, 3, 0.1, 1]], from: 1, term: (n, p) => (n % 2 ? 1 : -1) * Math.pow(n, -p.p), lim: p => Math.abs(p.p - 1) < 1e-9 ? Math.LN2 : null,
    say: p => p.p > 1.0001 ? 'Converge anche assolutamente (p > 1).' : 'Converge per il criterio di Leibniz (termini decrescenti a 0), ma non assolutamente: Σ 1/nᵖ con p ≤ 1 diverge. Le somme oscillano attorno al limite.' },
  exp: { n: 'Esponenziale Σ xⁿ/n! (da n = 0)', p: [['x', 'x', -6, 6, 0.1, 2]], from: 0, term: (n, p) => Math.pow(p.x, n) / fact(n), lim: p => Math.exp(p.x),
    say: p => 'Converge per ogni x (criterio del rapporto): la somma è eˣ = ' + num(Math.exp(p.x)) + '.' },
  tele: { n: 'Telescopica Σ 1/(n(n+1))', p: [], from: 1, term: n => 1 / (n * (n + 1)), lim: () => 1, say: () => 'Converge: 1/(n(n+1)) = 1/n − 1/(n+1), la somma parziale vale 1 − 1/(N+1), quindi la somma è 1.' },
};
const fact = n => { let r = 1; for (let i = 2; i <= n; i++) r *= i; return r; };
const SUMS_DEF = { s: 'geom', N: '25', q: '0.6', p: '1', x: '2' };
function sumsForm(v) {
  const sr = SERIES[v.s];
  let h = '<div class="panel"><label class="small" for="sumsel" style="display:block;margin-bottom:.3rem">Serie</label><select id="sumsel" data-tv="s" class="inp">' + Object.keys(SERIES).map(k => '<option value="' + k + '"' + (k === v.s ? ' selected' : '') + '>' + SERIES[k].n + '</option>').join('') + '</select>';
  sr.p.forEach(([name, label, lo, hi, st]) => { h += '<label class="small" style="display:block;margin:.8rem 0 .2rem">' + label + ' = <b id="v_' + name + '">' + esc(v[name]) + '</b></label><input class="rng" type="range" data-tv="' + name + '" min="' + lo + '" max="' + hi + '" step="' + st + '" value="' + esc(v[name]) + '">'; });
  return h + '<label class="small" style="display:block;margin:.8rem 0 .2rem">Termini sommati <i>N</i> = <b id="v_N">' + esc(v.N) + '</b></label><input class="rng" type="range" data-tv="N" min="2" max="80" step="1" value="' + esc(v.N) + '"></div>';
}
function sumsOut(v) {
  const sr = SERIES[v.s], p = {}; sr.p.forEach(([name]) => { p[name] = parseFloat(v[name]); });
  const N = Math.max(2, Math.min(80, parseInt(v.N, 10) || 25)), vals = []; let sum = 0;
  for (let i = 0; i < N; i++) { sum += sr.term(sr.from + i, p); vals.push(sum); }
  const lim = sr.lim(p), W = 480, H = 230, L = 46, Rr = 12, T = 14, B = 28, cap = 40;
  const fin = vals.filter(x => isFinite(x) && Math.abs(x) < cap);
  let lo = Math.min(0, ...fin, lim == null ? 0 : lim), hi = Math.max(...fin, lim == null ? 0 : lim, 0.5);
  lo = Math.max(lo, -cap); hi = Math.min(hi, cap); if (hi - lo < 1e-9) hi = lo + 1;
  const pad = (hi - lo) * 0.08; lo -= pad; hi += pad;
  const X = i => L + (W - L - Rr) * i / Math.max(1, N - 1), Y = y => T + (H - T - B) * (hi - y) / (hi - lo);
  let s = '<svg class="plot" viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="Somme parziali della serie">';
  const step = Math.pow(10, Math.floor(Math.log10((hi - lo) / 4))), st2 = (hi - lo) / step > 14 ? step * 2 : step;
  for (let y = Math.ceil(lo / st2) * st2; y <= hi; y += st2) s += '<line class="gr" x1="' + L + '" x2="' + (W - Rr) + '" y1="' + Y(y) + '" y2="' + Y(y) + '"/><text x="' + (L - 5) + '" y="' + (Y(y) + 4) + '" text-anchor="end">' + (Math.round(y * 100) / 100) + '</text>';
  s += '<line class="ax" x1="' + L + '" x2="' + (W - Rr) + '" y1="' + Y(0) + '" y2="' + Y(0) + '"/>';
  if (lim != null && lim >= lo && lim <= hi) s += '<line class="lim" x1="' + L + '" x2="' + (W - Rr) + '" y1="' + Y(lim) + '" y2="' + Y(lim) + '"/><text class="t" x="' + (W - Rr) + '" y="' + (Y(lim) - 5) + '" text-anchor="end">limite ' + num(lim) + '</text>';
  let d = '', pen = false;
  vals.forEach((y, i) => { if (isFinite(y) && y >= lo && y <= hi) { d += (pen ? 'L' : 'M') + X(i).toFixed(1) + ' ' + Y(y).toFixed(1); pen = true; } else pen = false; });
  s += '<path class="cv" d="' + d + '"/>';
  if (N <= 45) vals.forEach((y, i) => { if (isFinite(y) && y >= lo && y <= hi) s += '<circle class="pt" cx="' + X(i).toFixed(1) + '" cy="' + Y(y).toFixed(1) + '" r="2.6"/>'; });
  s += '<text x="' + L + '" y="' + (H - 8) + '">N = 1</text><text x="' + (W - Rr) + '" y="' + (H - 8) + '" text-anchor="end">N = ' + N + '</text></svg>';
  const out = vals.some(y => !isFinite(y) || y < lo || y > hi);
  return s + '<p style="margin:.7rem 0 .2rem"><b>S<sub>' + N + '</sub> = ' + (Math.abs(sum) < 1e9 ? String(Math.round(sum * 1e4) / 1e4).replace('.', ',') : sum.toExponential(2)) + '</b>' + (out ? ' · parte delle somme è fuori scala' : '') + '</p><div class="out' + (lim == null && sr.say(p).startsWith('Non') ? ' warn' : '') + '">' + esc(sr.say(p)) + '</div>';
}

/* ---------------------------------------------------------------- esistenza e unicità: soluzioni del problema di Cauchy */
const ODES = {
  quad: { n: 'y′ = y²', eq: [0], sol: (y0, t) => y0 / (1 - y0 * t), dom: y0 => y0 > 0 ? [-Infinity, 1 / y0] : y0 < 0 ? [1 / y0, Infinity] : [-Infinity, Infinity],
    info: y0 => '<p><i>f</i> = <i>y</i>² e ∂<i>f</i>/∂<i>y</i> = 2<i>y</i> sono continue su tutto ℝ²: esiste una sola soluzione per ogni dato iniziale. L’unico equilibrio è <i>y</i> ≡ 0.</p>' + (y0 > 0 ? '<p>Con <i>y</i>(0) = ' + num(y0) + ' la soluzione è <i>y</i> = ' + num(y0) + '/(1 − ' + num(y0) + '<i>t</i>) e <b>esplode a +∞ in <i>t</i> = ' + num(1 / y0) + '</b>: è definita solo per <i>t</i> &lt; ' + num(1 / y0) + '. Il teorema è locale.</p>' : y0 < 0 ? '<p>Con <i>y</i>(0) = ' + num(y0) + ' la soluzione esplode a −∞ andando <b>indietro</b>, in <i>t</i> = ' + num(1 / y0) + ': è definita per <i>t</i> &gt; ' + num(1 / y0) + ', quindi in avanti per ogni <i>t</i>.</p>' : '<p>Con <i>y</i>(0) = 0 la soluzione è l’equilibrio <i>y</i> ≡ 0, definita su ℝ.</p>') },
  lin: { n: 'y′ = y', eq: [0], sol: (y0, t) => y0 * Math.exp(t), dom: () => [-Infinity, Infinity],
    info: y0 => '<p>Equazione lineare con coefficienti continui: <b>ogni</b> soluzione è definita su tutto ℝ, nessuna esplosione. <i>y</i> = ' + num(y0) + ' e<sup><i>t</i></sup>.</p><p>Due soluzioni diverse non si toccano mai: l’unicità lo impedisce.</p>' },
  tan: { n: 'y′ = 1 + y²', eq: [], sol: (y0, t) => Math.tan(t + Math.atan(y0)), dom: y0 => [-Math.PI / 2 - Math.atan(y0), Math.PI / 2 - Math.atan(y0)],
    info: y0 => '<p><i>f</i> = 1 + <i>y</i>² è sempre positiva: nessun equilibrio, soluzione strettamente crescente. Si separa: <i>y</i> = tan(<i>t</i> + arctan ' + num(y0) + ').</p><p><b>Esplode in avanti e indietro:</b> l’intervallo massimo è (' + num(-Math.PI / 2 - Math.atan(y0)) + ' ; ' + num(Math.PI / 2 - Math.atan(y0)) + '), di lunghezza π qualunque sia il dato.</p>' },
  logi: { n: 'y′ = y(1 − y)', eq: [0, 1], sol: (y0, t) => y0 === 0 ? 0 : y0 * Math.exp(t) / (1 - y0 + y0 * Math.exp(t)),
    dom: y0 => y0 > 1 ? [Math.log((y0 - 1) / y0), Infinity] : y0 < 0 ? [-Infinity, Math.log((1 - y0) / (-y0))] : [-Infinity, Infinity],
    info: y0 => '<p>Equazione autonoma con equilibri <i>y</i> ≡ 0 e <i>y</i> ≡ 1 (zeri di <i>y</i>(1 − <i>y</i>)). Per l’unicità le altre soluzioni <b>non attraversano</b> gli equilibri.</p>' + (y0 > 0 && y0 < 1 ? '<p>Con 0 &lt; <i>y</i>(0) &lt; 1 la soluzione resta tra i due equilibri: è limitata, crescente, definita su ℝ, con limite 1 per <i>t</i> → +∞ e 0 per <i>t</i> → −∞.</p>' : y0 > 1 ? '<p>Con <i>y</i>(0) &gt; 1 la soluzione decresce verso 1 per <i>t</i> → +∞ ed <b>esplode all’indietro</b> in <i>t</i> = ' + num(Math.log((y0 - 1) / y0)) + '.</p>' : y0 < 0 ? '<p>Con <i>y</i>(0) &lt; 0 la soluzione decresce e <b>esplode a −∞</b> in avanti in <i>t</i> = ' + num(Math.log((1 - y0) / (-y0))) + '.</p>' : '<p>Con questo dato la soluzione è l’equilibrio, costante.</p>') },
  rad: { n: 'y′ = √|y|', eq: [0], sol: (y0, t) => y0 > 0 ? Math.pow(t / 2 + Math.sqrt(y0), 2) : y0 < 0 ? -Math.pow(Math.sqrt(-y0) - t / 2, 2) : NaN,
    dom: y0 => y0 > 0 ? [-2 * Math.sqrt(y0), Infinity] : y0 < 0 ? [-Infinity, 2 * Math.sqrt(-y0)] : [0, 0],
    info: y0 => '<p><i>f</i> = √|<i>y</i>| è continua, ma ∂<i>f</i>/∂<i>y</i> = ±1/(2√|<i>y</i>|) <b>non è limitata vicino a <i>y</i> = 0</b>: il teorema di unicità non si applica in <i>y</i> = 0.</p>' + (y0 === 0 ? '<p>Con <i>y</i>(0) = 0 le soluzioni sono <b>infinite</b>: <i>y</i> ≡ 0, e per ogni τ ≥ 0 la funzione che vale 0 fino a τ e (<i>t</i> − τ)²/4 dopo. Sono disegnate in rosso: τ = 0, 1, 2.</p>' : '<p>Con <i>y</i>(0) ≠ 0 vale l’unicità finché <i>y</i> ≠ 0. La soluzione disegnata raggiunge 0 in tempo finito; da lì in poi l’unicità può cadere.</p>') },
};
const CAU_DEF = { e: 'quad', y0: '1' };
function cauForm(v) {
  return '<div class="panel"><label class="small" for="cause" style="display:block;margin-bottom:.3rem">Equazione</label><select id="cause" data-tv="e" class="inp">' + Object.keys(ODES).map(k => '<option value="' + k + '"' + (k === v.e ? ' selected' : '') + '>' + ODES[k].n + '</option>').join('') + '</select>'
    + '<label class="small" style="display:block;margin:.8rem 0 .2rem">Dato iniziale <i>y</i>(0) = <b id="v_y0">' + esc(v.y0) + '</b></label><input class="rng" type="range" data-tv="y0" min="-3" max="3" step="0.25" value="' + esc(v.y0) + '"></div>';
}
function cauOut(v) {
  const od = ODES[v.e], y0 = parseFloat(v.y0), W = 480, H = 300, L = 30, Rr = 10, T = 10, B = 24, t0 = -3, t1 = 3, ym = 4;
  const X = t => L + (W - L - Rr) * (t - t0) / (t1 - t0), Y = y => T + (H - T - B) * (ym - y) / (2 * ym);
  const path = (f, dom) => {
    let d = '', pen = false;
    for (let i = 0; i <= 360; i++) {
      const t = t0 + (t1 - t0) * i / 360;
      const y = t > dom[0] && t < dom[1] ? f(t) : NaN;
      if (isFinite(y) && Math.abs(y) <= ym + 0.4) { d += (pen ? 'L' : 'M') + X(t).toFixed(1) + ' ' + Y(Math.max(-ym - .4, Math.min(ym + .4, y))).toFixed(1); pen = true; } else pen = false;
    }
    return d;
  };
  let s = '<svg class="plot" viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="Soluzioni del problema di Cauchy">';
  for (let y = -4; y <= 4; y += 2) s += '<line class="gr" x1="' + L + '" x2="' + (W - Rr) + '" y1="' + Y(y) + '" y2="' + Y(y) + '"/><text x="' + (L - 4) + '" y="' + (Y(y) + 4) + '" text-anchor="end">' + y + '</text>';
  for (let t = -3; t <= 3; t += 1) s += '<line class="gr" y1="' + T + '" y2="' + (H - B) + '" x1="' + X(t) + '" x2="' + X(t) + '"/><text x="' + X(t) + '" y="' + (H - 8) + '" text-anchor="middle">' + t + '</text>';
  s += '<line class="ax" x1="' + L + '" x2="' + (W - Rr) + '" y1="' + Y(0) + '" y2="' + Y(0) + '"/><line class="ax" y1="' + T + '" y2="' + (H - B) + '" x1="' + X(0) + '" x2="' + X(0) + '"/>';
  od.eq.forEach(c => { s += '<line class="eq0" x1="' + L + '" x2="' + (W - Rr) + '" y1="' + Y(c) + '" y2="' + Y(c) + '"/>'; });
  if (v.e === 'rad' && y0 === 0) {
    s += '<path class="cv" d="M' + X(t0) + ' ' + Y(0) + 'L' + X(t1) + ' ' + Y(0) + '"/>';
    [0, 1, 2].forEach(tau => { let d = ''; for (let i = 0; i <= 120; i++) { const t = tau + (t1 - tau) * i / 120, y = Math.pow(t - tau, 2) / 4; if (y <= ym) d += (d ? 'L' : 'M') + X(t).toFixed(1) + ' ' + Y(y).toFixed(1); } s += '<path class="cv2" d="' + d + '"/>'; });
  } else {
    [-2, -1, -0.5, 0.5, 1, 2].forEach(c => { if (Math.abs(c - y0) > 1e-9) s += '<path d="' + path(t => od.sol(c, t), od.dom(c)) + '" fill="none" stroke="var(--muted)" stroke-width="1.2" stroke-opacity=".45"/>'; });
    s += '<path class="cv" d="' + path(t => od.sol(y0, t), od.dom(y0)) + '"/>';
    const dm = od.dom(y0); [dm[0], dm[1]].forEach(b => { if (v.e !== 'rad' && isFinite(b) && b > t0 && b < t1) s += '<line class="lim" x1="' + X(b) + '" x2="' + X(b) + '" y1="' + T + '" y2="' + (H - B) + '"/>'; });
    if (y0 !== 0 || v.e !== 'rad') s += '<circle class="pt" cx="' + X(0) + '" cy="' + Y(y0) + '" r="3.6"/>';
  }
  s += '</svg><p class="small" style="margin:.4rem 0 0">Linea piena: la soluzione con il dato scelto. Linee grigie: altre soluzioni. Tratteggio nero: equilibri. Tratteggio rosso: dove la soluzione esplode.</p>';
  return s + '<div class="out">' + od.info(y0) + '</div>';
}

/* ---------------------------------------------------------------- variabile composta: da t a x */
const COMP_DEF = { al: '3', be: '0', ga: '1', de: '1', R: '1', im: true, ip: false };
const COMP_PRE = [['3x + 2', { al: '3', be: '2', ga: '0', de: '1', R: '1', im: true, ip: false }], ['1/(x − 3)', { al: '0', be: '1', ga: '1', de: '-3', R: '1', im: true, ip: true }],
  ['3x/(x + 1)', { al: '3', be: '0', ga: '1', de: '1', R: '1', im: true, ip: false }], ['(x − 1)/(x + 2)', { al: '1', be: '-1', ga: '1', de: '2', R: '1', im: true, ip: true }]];
function compForm(v) {
  const inp = (n, l) => '<label>' + l + '<input type="number" step="1" data-tv="' + n + '" value="' + esc(v[n]) + '" inputmode="numeric"></label>';
  return '<div class="panel"><p style="margin:0 0 .5rem">Serie <b>Σ c<sub>n</sub> t<sup>n</sup></b> con <i>t</i> = <i>g</i>(<i>x</i>) = (α<i>x</i> + β)/(γ<i>x</i> + δ)</p><div class="fgrid">' + inp('al', 'α') + inp('be', 'β') + inp('ga', 'γ') + inp('de', 'δ') + '</div>'
    + '<p style="margin:.2rem 0 .3rem">Come converge la serie in <i>t</i>? Raggio <i>R</i><sub>t</sub> e che cosa succede agli estremi.</p><div class="fgrid"><label>Raggio R<sub>t</sub><input type="text" data-tv="R" value="' + esc(v.R) + '" inputmode="decimal"></label></div>'
    + '<div class="seg"><label class="choice" style="padding:.4rem .7rem"><input type="checkbox" data-tv="im"' + (v.im ? ' checked' : '') + '><span><b>Converge in <i>t</i> = −R<sub>t</sub></b></span></label><label class="choice" style="padding:.4rem .7rem"><input type="checkbox" data-tv="ip"' + (v.ip ? ' checked' : '') + '><span><b>Converge in <i>t</i> = +R<sub>t</sub></b></span></label></div>'
    + '<p class="small" style="margin:.2rem 0 .4rem">Esempi dai quesiti veri:</p><div class="seg">' + COMP_PRE.map(([t, p], i) => '<button type="button" class="chip" data-act="comppre" data-i="' + i + '">' + t + '</button>').join('') + '</div></div>';
}
function compOut(v) {
  const al = iv(v.al), be = iv(v.be), ga = iv(v.ga), de = iv(v.de), R = parseFr(v.R);
  if (!R || R.n <= 0) return '<div class="out warn">Il raggio deve essere un numero positivo (anche una frazione come 1/2).</div>';
  if (al * de - be * ga === 0) return '<div class="out warn">Con questi numeri <i>g</i> è costante: non è una vera sostituzione.</div>';
  if (ga === 0 && de === 0) return '<div class="out warn">Il denominatore non può essere sempre zero.</div>';
  const incM = !!v.im, incP = !!v.ip;
  const g = x => { const den = fi(ga).mul(x).add(fi(de)); return den.isZero() ? null : fi(al).mul(x).add(fi(be)).div(den); };
  const xpole = ga !== 0 ? new Fr(-de, ga) : null, Lv = ga !== 0 ? new Fr(al, ga) : null;
  const inv = t => { const den = fi(al).sub(fi(ga).mul(t)); return den.isZero() ? null : fi(de).mul(t).sub(fi(be)).div(den); };
  const inT = x => { const val = g(x); if (!val) return false; const a = val.cmp(R.neg()), b = val.cmp(R); return (a > 0 || (a === 0 && incM)) && (b < 0 || (b === 0 && incP)); };
  const bp = [];
  [R.neg(), R].forEach(t => { if (!(Lv && Lv.cmp(t) === 0)) { const x = inv(t); if (x) bp.push(x); } });
  if (xpole) bp.push(xpole);
  bp.sort((p, q) => p.cmp(q)); const B = bp.filter((p, i) => i === 0 || p.cmp(bp[i - 1]) !== 0);
  const items = [];
  if (!B.length) items.push({ lo: null, hi: null, seg: true, in: inT(fi(0)) });
  else {
    items.push({ lo: null, hi: B[0], seg: true, in: inT(B[0].sub(fi(1))) });
    B.forEach((b, i) => {
      items.push({ lo: b, hi: b, seg: false, in: inT(b) });
      items.push({ lo: b, hi: B[i + 1] || null, seg: true, in: inT(B[i + 1] ? b.add(B[i + 1]).div(fi(2)) : b.add(fi(1))) });
    });
  }
  const runs = []; let cur = null;
  items.forEach(it => { if (it.in) { if (!cur) cur = { a: it, b: it }; else cur.b = it; } else if (cur) { runs.push(cur); cur = null; } });
  if (cur) runs.push(cur);
  const ft = x => fs(x);
  const txt = runs.map(r => {
    const left = r.a.seg ? (r.a.lo ? '(' + ft(r.a.lo) : '(−∞') : '[' + ft(r.a.lo);
    const right = r.b.seg ? (r.b.hi ? ft(r.b.hi) + ')' : '+∞)') : ft(r.b.hi) + ']';
    return left + ', ' + right;
  }).join(' ∪ ') || '∅ (insieme vuoto)';
  const nm = x => (x.n < 0 ? '(' + fs(x) + ')' : fs(x));
  let h = '<div class="out"><b>Insieme di convergenza in <i>x</i>:</b> ' + esc(txt) + '</div><ol class="steps">';
  h += '<li>Insieme in <i>t</i>: ' + (incM ? '[' : '(') + MINUS + fs(R) + ', ' + fs(R) + (incP ? ']' : ')') + '.</li>';
  [[R.neg(), 'm'], [R, 'p']].forEach(([t]) => { const x = Lv && Lv.cmp(t) === 0 ? null : inv(t); h += '<li><i>g</i>(<i>x</i>) = ' + fs(t) + (x ? ' dà <i>x</i> = ' + fs(x) + '.' : ': nessun <i>x</i> finito (si raggiunge solo per |<i>x</i>| → ∞).') + '</li>'; });
  if (xpole) h += '<li>In <i>x</i> = ' + fs(xpole) + ' il denominatore si annulla: <i>g</i> non è definita e il punto è <b>escluso</b>.</li>';
  if (ga === 0 && al !== 0) { const x0 = new Fr(-be, al), rad = R.mul(new Fr(Math.abs(de), Math.abs(al))); h += '<li>Qui <i>g</i> è lineare: (α<i>x</i> + β)<sup>n</sup> = α<sup>n</sup>(<i>x</i> − <i>x</i><sub>0</sub>)<sup>n</sup>: centro <i>x</i><sub>0</sub> = ' + fs(x0) + ' e raggio ' + fs(rad) + ' rispetto a <i>x</i>.</li>'; }
  h += '<li>Si è controllato ogni tratto con un punto di prova (e i punti di rottura uno per uno), senza mai moltiplicare per un denominatore di segno ignoto.</li></ol>';
  return h;
}

/* ---------------------------------------------------------------- formulario */
let REFSEL = 0;
function refHTML() {
  return '<div class="reftabs">' + D.refs.map((r, i) => '<button type="button" class="chip" data-act="refsel" data-i="' + i + '" aria-pressed="' + (REFSEL === i) + '">' + plain(r.t) + '</button>').join('') + '</div>'
    + '<div class="sheet mt"><h2 class="h3" style="margin-top:0">' + fx(D.refs[REFSEL].t) + '</h2>' + fx(D.refs[REFSEL].h) + '</div>';
}

/* ---------------------------------------------------------------- pagine degli strumenti */
const TV = {};
const TOOLS = {
  serie: { n: 'Quale criterio uso per questa serie?', k: 'ALBERO', d: 'Rispondi a poche domande: dal tipo di serie al criterio giusto, con che cosa scrivere.', tree: 'serie' },
  eq: { n: 'Che equazione differenziale ho?', k: 'ALBERO', d: 'Primo o secondo ordine, tipo di equazione, metodo e trappole.', tree: 'eq' },
  somiglianza: { n: 'La soluzione particolare', k: 'GENERATORE', d: 'Scegli a, b e il termine noto: vedi equazione caratteristica, risonanza, forma e coefficienti.', def: SOMI_DEF, form: somiForm, out: somiOut },
  somme: { n: 'Somme parziali', k: 'GRAFICO', d: 'Guarda le somme parziali di una serie: dove si fermano, dove crescono, come oscillano.', def: SUMS_DEF, form: sumsForm, out: sumsOut },
  cauchy: { n: 'Esistenza, unicità ed esplosione', k: 'GRAFICO', d: 'Le soluzioni di cinque problemi di Cauchy, con il dominio massimo e i controesempi.', def: CAU_DEF, form: cauForm, out: cauOut },
  composta: { n: 'Variabile composta', k: 'CALCOLATORE', d: 'Da dove converge la serie in t a dove converge la serie in x, senza errori sui segni.', def: COMP_DEF, form: compForm, out: compOut },
  rif: { n: 'Formulario', k: 'TABELLE', d: 'Sviluppi, serie di riferimento, limiti, somiglianza, radici caratteristiche.', ref: true },
};
function viewTools() {
  return '<div class="col"><p class="crumb">Strumenti</p><h1 class="h1">Gli strumenti per i dubbi</h1><p class="lead">Si usano quando sei bloccato su un quesito, o per vedere con i tuoi occhi perché una regola funziona. Non sostituiscono i passaggi: li mostrano.</p>'
    + '<div class="tgrid">' + Object.keys(TOOLS).map(k => '<a class="tcard" href="#/t/' + k + '"><span class="k">' + TOOLS[k].k + '</span><h3>' + TOOLS[k].n + '</h3><p>' + TOOLS[k].d + '</p></a>').join('') + '</div></div>';
}
function viewTool(id) {
  const t = TOOLS[id]; if (!t) return viewTools();
  let h = '<div class="col"><p class="crumb"><a href="#/tools">Strumenti</a> · ' + t.k.toLowerCase() + '</p><h1 class="h1">' + t.n + '</h1><p class="lead">' + t.d + '</p>';
  if (t.tree) h += '<div id="toolbody">' + treeHTML(t.tree) + '</div>';
  else if (t.ref) h += '<div id="toolbody">' + refHTML() + '</div>';
  else { const v = TV[id] || (TV[id] = Object.assign({}, t.def)); h += '<div id="toolform">' + t.form(v) + '</div><div id="toolout" aria-live="polite">' + t.out(v) + '</div>'; }
  return h + '</div>';
}
function toolInput(el) {
  const root = el.closest('#toolform'); if (!root) return;
  const id = CUR.id, t = TOOLS[id], v = TV[id]; if (!t || !v) return;
  const name = el.dataset.tv;
  v[name] = el.type === 'checkbox' ? el.checked : el.value;
  const lab = $('#v_' + name); if (lab) lab.textContent = el.value;
  if (name === 's' || name === 'mode' || name === 'e') { root.innerHTML = t.form(v); }
  if (name === 's') { const sr = SERIES[v.s]; sr.p.forEach(([n, , lo, hi, , df]) => { if (v[n] === undefined || isNaN(parseFloat(v[n]))) v[n] = String(df); }); root.innerHTML = t.form(v); }
  $('#toolout').innerHTML = t.out(v);
  markOverflow($('#toolout'));
}
