'use strict';
/* Percorsi e gesti. L'indirizzo è un nome semplice (#oggi, #multiple, #m-superfici, #vf, #giro, #frecce, #esame). */
const main = $('#main');
function revealStep(all) {
  const art = $('.stp');
  if (!art) return;
  const gid = art.dataset.gd, g = GD[gid], walk = $('#walk');
  const upto = all ? g.s.length : Math.min(g.s.length, STEPPER.i + 1);
  while (STEPPER.i < upto) { walk.insertAdjacentHTML('beforeend', fx(stepHTML(g.s[STEPPER.i]))); STEPPER.i++; }
  markOverflow(walk);
  const act = $('#stpAct');
  if (STEPPER.i >= g.s.length) {
    if (act) act.remove();
    $('#stpEnd').innerHTML = fx(stepEnd(gid)); markOverflow($('#stpEnd'));
  } else if (act) {
    $('[data-act="next"]', act).textContent = 'Mostra il passo ' + (STEPPER.i + 1) + ' di ' + g.s.length;
    $('.what', act).textContent = 'Prima prova a dire qual è, poi tocca.';
  }
  const last = walk.lastElementChild;
  if (last) last.scrollIntoView({ block: 'nearest', behavior: reduce() ? 'auto' : 'smooth' });
}
function show(html, tab, top) {
  main.innerHTML = fx(html);
  $$('#tabs a').forEach(a => { const on = a.dataset.tab === tab; a.classList.toggle('on', on); if (on) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
  if (top !== false) window.scrollTo(0, 0);
  markOverflow(main);
  const c = $('#calc'); if (c) c.innerHTML = calcHTML();
}
function route() {
  const h = (location.hash || '#oggi').slice(1);
  if (/^m-/.test(h)) { STEPPER.i = 0; return show(viewMet(h.slice(2)), 'multiple'); }
  switch (h) {
    case 'multiple': return show(viewMultiple(), 'multiple');
    case 'vf': return show(viewVF(), 'vf');
    case 'giro': return show(viewGiro(), 'vf', false);
    case 'frecce': return show(viewFrecce(), 'vf');
    case 'esame': return show(viewEsame(), 'esame');
    default: return show(viewOggi(), 'oggi');
  }
}
function go(h) { if (location.hash === h) route(); else location.hash = h; }

document.addEventListener('click', ev => {
  const el = ev.target.closest('[data-act]');
  if (!el) return;
  const act = el.dataset.act;
  if (act === 'light') { S.light[TODAY()] = lightToday() ? 0 : 1; save(); return route(); }
  if (act === 'flag') {
    const id = el.dataset.id, v = Number(el.dataset.v);
    if (flag(id) === v) { clearFlag(id); return route(); }
    setFlag(id, v);
    const nx = id === 'fr' ? null : nextOf(id);
    if (nx) { toast('Segnata. Ecco la scheda dopo.'); return go('#m-' + nx); }
    toast(v === 1 ? 'Segnata: mi viene.' : 'Segnata: la trovi in «Da rivedere».');
    return go('#oggi');
  }
  if (act === 'next') return revealStep(false);
  if (act === 'all') return revealStep(true);
  if (act === 'newround') { ev.preventDefault(); ROUND.ids = []; return go('#giro'); }
  if (act === 'ans') {
    const id = ROUND.ids[ROUND.i], a = el.dataset.a, ok = a !== '' && a === VF[id].a, q = S.vq[id] || { n: 0 };
    ROUND.res[ROUND.i] = { a }; ROUND.answered = true;
    S.vq[id] = { v: ok ? 1 : 2, n: ok ? (q.n || 0) + 1 : 0, t: Date.now() }; save();
    show(viewGiro(), 'vf', false);
    const fb = $('.fb'); if (fb) fb.scrollIntoView({ block: 'nearest', behavior: reduce() ? 'auto' : 'smooth' });
    return;
  }
  if (act === 'nextq') {
    ROUND.i++; ROUND.answered = false;
    if (ROUND.i >= ROUND.ids.length) { S.rd[TODAY()] = (S.rd[TODAY()] || 0) + 1; save(); }
    return show(viewGiro(), 'vf');
  }
  if (act === 'calc') {
    const k = el.dataset.k; CALC[k] = Math.max(0, CALC[k] + Number(el.dataset.d));
    if (CALC.mg + CALC.ms > 7) CALC[k] = 7 - (k === 'mg' ? CALC.ms : CALC.mg);
    if (CALC.vg + CALC.vs > 6) CALC[k] = 6 - (k === 'vg' ? CALC.vs : CALC.vg);
    $('#calc').innerHTML = calcHTML();
  }
});
document.addEventListener('change', ev => {
  if (ev.target.id === 'examDate') { S.exam = ev.target.value; S.mt = Date.now(); save(); route(); }
});
window.addEventListener('hashchange', route);
route();
cloud();
