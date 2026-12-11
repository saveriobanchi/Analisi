'use strict';
/* Percorsi (#/, #/c/N, #/s/N.M, #/apertura, #/fine, #/rivedi), segnalibro, eventi. */
const main = $('#main');
const view = { kind: '', ch: 0 };
let pendingY = 0, barH = 0;
const barHeight = () => barH || (barH = $('#bar').offsetHeight);
const secEl = n => document.getElementById('sec-' + n);

function setTitle(text, small) {
  $('#barTitle').innerHTML = text + (small ? '<small>' + small + '</small>' : '');
  document.title = plain(text) + ' · Il libro di Analisi 2';
}
function paint(html) {
  main.innerHTML = fx(html);
  markOverflow(main);
}
function curSec() {
  if (view.kind !== 'chapter') return null;
  let best = null;
  $$('.sec[data-sec]').forEach(el => { if (el.getBoundingClientRect().top <= barHeight() + 40) best = el.dataset.sec; });
  return best;
}
function scrollToSec(n, extra) {
  const el = secEl(n);
  if (!el) return;
  window.scrollTo({ top: el.getBoundingClientRect().top + scrollY - barHeight() - 6 + (extra || 0), behavior: 'auto' });
}
function show(kind, ch, secs) {
  view.kind = kind; view.ch = ch || 0;
  if (kind === 'cover') { paint(viewCover()); setTitle('Il libro di Analisi 2'); }
  else if (kind === 'chapter') { paint(viewChapter(ch)); setTitle(ch + ' · ' + fx(chOf(ch).short)); }
  else if (kind === 'rivedi') { paint(viewRivedi()); setTitle('Rivedi'); }
  else if (kind === 'carte') { paint(viewDeck()); setTitle('Ripasso a carte'); }
  else { paint(viewPage(kind)); setTitle(kind === 'apertura' ? 'Come leggere · l’esame' : 'L’ultimo giorno'); }
}
function route() {
  closeOverlays();
  const h = location.hash || '#/';
  let m;
  if ((m = h.match(/^#\/s\/(\d+)\.(\d+)$/)) && SEC[m[1] + '.' + m[2]]) {
    const n = m[1] + '.' + m[2], ch = +m[1];
    if (view.kind !== 'chapter' || view.ch !== ch) show('chapter', ch);
    scrollToSec(n, pendingY); pendingY = 0;
  } else if ((m = h.match(/^#\/c\/(\d+)$/)) && chOf(+m[1])) {
    if (view.kind !== 'chapter' || view.ch !== +m[1]) show('chapter', +m[1]);
    window.scrollTo(0, 0);
  } else if (h === '#/apertura') { show('apertura'); window.scrollTo(0, 0); }
  else if (h === '#/fine') { show('fine'); window.scrollTo(0, 0); }
  else if (h === '#/rivedi') { show('rivedi'); window.scrollTo(0, 0); }
  else if (h === '#/carte') { newDeck(); show('carte'); window.scrollTo(0, 0); }
  else { show('cover'); window.scrollTo(0, 0); }
  onScroll();
}
/* ridisegna la pagina senza perdere il punto in cui sei */
function refresh() {
  const sec = curSec(), el = sec && secEl(sec), top = el ? el.getBoundingClientRect().top : 0, y = scrollY;
  show(view.kind, view.ch);
  if (sec) { const e2 = secEl(sec); if (e2) window.scrollBy(0, e2.getBoundingClientRect().top - top); } else window.scrollTo(0, y);
}

/* ---------------------------------------------------------------- scorrimento, segnalibro, barra */
let bmT = 0, bmLast = 0;
function onScroll() {
  const de = document.documentElement, max = de.scrollHeight - innerHeight;
  $('#progBar').style.transform = 'scaleX(' + (max > 0 ? clamp(scrollY / max, 0, 1) : 0) + ')';
  if (view.kind !== 'chapter') return;
  const s = curSec();
  if (s) {
    setTitle(s + ' ' + secTitle(s), '');
    if (Date.now() - bmLast > 1500) {
      bmLast = Date.now();
      clearTimeout(bmT);
      bmT = setTimeout(() => {
        const e = secEl(s);
        if (!e) return;
        S.last = { s, y: Math.max(0, Math.round(-(e.getBoundingClientRect().top - barHeight() - 6))), t: Date.now() };
        save();
      }, 600);
    }
  } else setTitle(view.ch + ' · ' + fx(chOf(view.ch).short));
}
addEventListener('scroll', onScroll, { passive: true });
addEventListener('hashchange', route);

/* ---------------------------------------------------------------- indice e impostazioni */
function closeOverlays() {
  $('#toc').classList.remove('on'); $('#panel').classList.remove('on'); $('#scrim').classList.remove('on');
  $('#tocBtn').setAttribute('aria-expanded', 'false'); $('#setBtn').setAttribute('aria-expanded', 'false');
}
function openToc() {
  const cur = view.kind === 'chapter' ? view.ch : view.kind;
  $('#toc').innerHTML = fx(tocHTML(cur));
  $('#toc').classList.add('on'); $('#scrim').classList.add('on'); $('#tocBtn').setAttribute('aria-expanded', 'true');
  const c = $('#toc a.cur'); if (c) c.scrollIntoView({ block: 'center' });
}
function openPanel() {
  $('#panel').innerHTML = panelHTML();
  $('#panel').classList.add('on'); $('#scrim').classList.add('on'); $('#setBtn').setAttribute('aria-expanded', 'true');
}
$('#tocBtn').addEventListener('click', () => $('#toc').classList.contains('on') ? closeOverlays() : (closeOverlays(), openToc()));
$('#setBtn').addEventListener('click', () => $('#panel').classList.contains('on') ? closeOverlays() : (closeOverlays(), openPanel()));
$('#scrim').addEventListener('click', closeOverlays);
addEventListener('keydown', e => { if (e.key === 'Escape') closeOverlays(); });
$('#toc').addEventListener('click', e => { if (e.target.closest('a')) closeOverlays(); });

/* ---------------------------------------------------------------- spunte e azioni */
function paintMarks() {
  $$('[data-act="read"]').forEach(b => { const on = isRead(b.dataset.sec); b.setAttribute('aria-pressed', on); b.textContent = on ? '✓ Letta' : 'Segna come letta'; });
  $$('[data-act="readp"]').forEach(b => { const on = isRead(b.dataset.sec); b.setAttribute('aria-pressed', on); b.textContent = on ? '✓ Letto' : 'Segna come letto'; });
  $$('[data-act="reread"]').forEach(b => b.setAttribute('aria-pressed', isRe(b.dataset.sec)));
  $$('.cidx a[data-idx]').forEach(a => a.classList.toggle('done', isRead(a.dataset.idx)));
}
function setCard(id, v) {
  S.cd[id] = { v, t: Date.now() }; save();
  const el = $('.cd[data-id="' + id + '"]');
  if (el) {
    const chip = $('.fine-print', el);
    if (chip) chip.innerHTML = 'Vero o falso? ' + (v ? '<span class="cd-st ' + (v === 1 ? 'ok' : 'no') + '">' + (v === 1 ? 'Lo sapevo' : 'Da rivedere') + '</span>' : '');
  }
}
document.addEventListener('click', e => {
  const b = e.target.closest('[data-act]');
  if (!b) return;
  const act = b.dataset.act, sec = b.dataset.sec;
  if (act === 'read' || act === 'readp') {
    const on = !isRead(sec); setFlag('r', sec, on); paintMarks();
    if (on && act === 'read') {
      const c = chOf(+sec.split('.')[0]);
      toast(chRead(c) === c.secs.length ? 'Capitolo ' + c.n + ' letto. Restano ≈ ' + fmtMin(minLeft()) + ' di lettura.' : 'Sezione ' + sec + ' letta ✓');
    }
  } else if (act === 'reread') { setFlag('rr', sec, !isRe(sec)); paintMarks(); toast(isRe(sec) ? 'Messa in «Rivedi»' : 'Tolta da «Rivedi»'); }
  else if (act === 'open') { OPENED.add(sec); refresh(); }
  else if (act === 'show') {
    const card = b.closest('.cd'); $('.cd-a', card).hidden = false; b.hidden = true;
  } else if (act === 'know' || act === 'again') {
    const item = b.closest('[data-id]'), id = item.dataset.id;
    setCard(id, act === 'know' ? 1 : 2);
    if (item.classList.contains('rev-item')) { item.remove(); if (!$('.rev-item')) refresh(); }
    else toast(act === 'know' ? 'Bene: lo sapevi' : 'Messa in «Rivedi»', 1800);
  } else if (act === 'mode') {
    S.mode = b.dataset.mode || b.dataset.v; S.mt = Date.now(); save();
    if (b.closest('#panel')) { openPanel(); if (view.kind === 'chapter') refresh(); else show(view.kind, view.ch); } else show('cover');
  } else if (act === 'fs') {
    const fi = FSIZES.reduce((bi, v, i) => Math.abs(v - PF.fs) < Math.abs(FSIZES[bi] - PF.fs) ? i : bi, 0);
    PF.fs = FSIZES[clamp(fi + (+b.dataset.v), 0, FSIZES.length - 1)]; savePF(); applyPF(); openPanel(); markOverflow(main);
  } else if (act === 'wd') { PF.w = +b.dataset.v; savePF(); applyPF(); openPanel(); markOverflow(main); }
  else if (act === 'th') { PF.th = b.dataset.v; savePF(); applyPF(); openPanel(); }
  else if (act === 'think') { PF.think = !PF.think; savePF(); applyPF(); openPanel(); }
  else if (act === 'deck') { newDeck(); show('carte'); window.scrollTo(0, 0); }
  else if (act === 'dkshow') { DK.show = true; show('carte'); }
  else if (act === 'dknow' || act === 'dkagain') {
    const id = DK.list[DK.i]; setCard(id, act === 'dknow' ? 1 : 2);
    if (act === 'dknow') DK.ok++; else DK.ko++;
    DK.i++; DK.show = false; show('carte'); window.scrollTo(0, 0);
  }
  else if (act === 'resume') { pendingY = S.last ? S.last.y : 0; }
});
document.addEventListener('change', e => {
  if (e.target.id === 'examDate') { S.exam = e.target.value; S.mt = Date.now(); save(); show('cover'); }
});
document.addEventListener('keydown', e => {
  if (e.key !== 'Enter' && e.key !== ' ') return;
  const t = e.target.closest('.mx[tabindex],.mxd[tabindex]');
  if (t) e.preventDefault();
});

/* ---------------------------------------------------------------- avvio */
route();
cloud();
