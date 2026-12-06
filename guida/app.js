/* Teoria di Analisi 2: indice, posizione di lettura, tema, capitoli letti. Funziona anche senza localStorage. */
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var store = {
    get: function (k) { try { return window.localStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { window.localStorage.setItem(k, v); } catch (e) { /* niente memoria: va bene lo stesso */ } }
  };

  /* ---------- tema: automatico, chiaro, scuro */
  var root = document.documentElement;
  var MODES = ['auto', 'light', 'dark'];
  var NAMES = { auto: 'automatico', light: 'chiaro', dark: 'scuro' };
  var mode = store.get('a2-theme');
  if (MODES.indexOf(mode) < 0) mode = 'auto';
  function applyTheme() {
    if (mode === 'auto') root.removeAttribute('data-theme'); else root.setAttribute('data-theme', mode);
    $$('[data-theme-label]').forEach(function (e) { e.textContent = 'Tema: ' + NAMES[mode]; });
    $$('[data-theme-toggle]').forEach(function (b) { b.setAttribute('aria-label', 'Tema ' + NAMES[mode] + ': tocca per cambiarlo'); });
  }
  $$('[data-theme-toggle]').forEach(function (b) {
    b.addEventListener('click', function () {
      mode = MODES[(MODES.indexOf(mode) + 1) % MODES.length];
      store.set('a2-theme', mode);
      applyTheme();
    });
  });
  applyTheme();

  /* ---------- indice a scomparsa (schermi stretti) */
  var side = $('#toc'), scrim = $('#scrim'), openBtn = $('#tocOpen'), closeBtn = $('#tocClose');
  var narrow = window.matchMedia('(max-width: 1039.98px)');
  function setDrawer(open) {
    if (!narrow.matches) open = false;
    side.classList.toggle('open', open);
    scrim.hidden = !open;
    openBtn.setAttribute('aria-expanded', String(open));
    if (open) {
      var cur = $('.toc a.on') || $('.nc.cur > .nch') || $('.nch');
      if (cur) { var box = side.querySelector('.side-in'); box.scrollTop = Math.max(0, cur.offsetTop - box.clientHeight / 3); }
      closeBtn.focus();
    }
  }
  openBtn.addEventListener('click', function () { setDrawer(true); });
  closeBtn.addEventListener('click', function () { setDrawer(false); openBtn.focus(); });
  scrim.addEventListener('click', function () { setDrawer(false); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && side.classList.contains('open')) { setDrawer(false); openBtn.focus(); }
  });
  side.addEventListener('click', function (e) {
    if (e.target.closest('a')) setDrawer(false);
  });
  if (narrow.addEventListener) narrow.addEventListener('change', function () { setDrawer(false); });

  /* ---------- posizione di lettura: sezione corrente nell'indice e nella barra */
  var secs = $$('.sec');
  var chapters = $$('.chapter');
  var links = {};
  $$('.toc .nc > ol a').forEach(function (a) { links[a.getAttribute('href').slice(1)] = a; });
  var navCh = {};
  $$('.toc > .nc').forEach(function (li) { navCh[li.getAttribute('data-ch')] = li; });
  var where = $('#where'), prog = $('#prog');
  var lastSec = null, lastCh = null, ticking = false;
  function update() {
    ticking = false;
    var y = 110, cur = null, ch = null, i;
    for (i = 0; i < secs.length; i++) { if (secs[i].getBoundingClientRect().top <= y) cur = secs[i]; else break; }
    for (i = 0; i < chapters.length; i++) { if (chapters[i].getBoundingClientRect().top <= y) ch = chapters[i]; else break; }
    var chId = ch ? ch.getAttribute('data-ch') : null;
    if (cur && ch && !ch.contains(cur)) cur = null;
    if (chId !== lastCh) {
      lastCh = chId;
      $$('.toc > .nc.cur').forEach(function (li) { li.classList.remove('cur'); });
      if (chId && navCh[chId]) navCh[chId].classList.add('cur');
      if (chId && navCh[chId]) {
        var a = $('.nch', navCh[chId]);
        where.innerHTML = '<b>' + $('b', a).innerHTML + '</b>' + $('span', a).innerHTML;
        where.setAttribute('href', a.getAttribute('href'));
      } else {
        where.textContent = 'Analisi 2, il manuale';
        where.setAttribute('href', '#top');
      }
    }
    var id = cur ? cur.id : null;
    if (id !== lastSec) {
      if (lastSec && links[lastSec]) links[lastSec].classList.remove('on');
      if (id && links[id]) {
        links[id].classList.add('on');
        if (!narrow.matches) {
          var box = side.querySelector('.side-in'), r = links[id].getBoundingClientRect(), b = box.getBoundingClientRect();
          if (r.top < b.top + 40 || r.bottom > b.bottom - 60) box.scrollTop += r.top - b.top - b.height / 3;
        }
      }
      lastSec = id;
    }
    var h = document.documentElement.scrollHeight - window.innerHeight;
    if (prog) prog.style.width = (h > 0 ? Math.min(100, 100 * window.scrollY / h) : 0) + '%';
  }
  function onScroll() { if (!ticking) { ticking = true; window.requestAnimationFrame(update); } }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  update();

  /* ---------- capitoli letti */
  var done = {};
  try { done = JSON.parse(store.get('a2-done') || '{}') || {}; } catch (e) { done = {}; }
  function paintDone() {
    $$('[data-done]').forEach(function (b) {
      var n = b.getAttribute('data-done'), on = !!done[n];
      b.setAttribute('aria-pressed', String(on));
      b.textContent = on ? 'Capitolo letto ✓' : 'Segna il capitolo come letto';
      if (navCh[n]) navCh[n].classList.toggle('done', on);
    });
  }
  $$('[data-done]').forEach(function (b) {
    b.addEventListener('click', function () {
      var n = b.getAttribute('data-done');
      if (done[n]) delete done[n]; else done[n] = 1;
      store.set('a2-done', JSON.stringify(done));
      paintDone();
    });
  });
  paintDone();

  /* ---------- formule piu' larghe della colonna: sfumatura sul bordo finche' non si scorre */
  function markOverflow() {
    $$('.mx, .mxd').forEach(function (el) {
      var over = el.scrollWidth > el.clientWidth + 1;
      el.classList.toggle('more', over && el.scrollLeft + el.clientWidth < el.scrollWidth - 2);
      if (over && !el.hasAttribute('tabindex')) {
        el.setAttribute('tabindex', '0');
        el.addEventListener('scroll', function () {
          el.classList.toggle('more', el.scrollLeft + el.clientWidth < el.scrollWidth - 2);
        }, { passive: true });
      }
    });
  }
  var rT;
  window.addEventListener('resize', function () { clearTimeout(rT); rT = setTimeout(markOverflow, 150); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(markOverflow);
  markOverflow();
})();
