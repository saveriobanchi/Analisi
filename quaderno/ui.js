'use strict';
/* Il disegno condiviso: la giornata in scala (grande e in piccolo), il passo in corso e il prossimo.
   Usa PLAN/DONE/planRows/dateLong/hm/daysLeft/esc dei file della pagina che lo include. */
const nextStep = rows => rows.find(r => r.id && !DONE[r.id]());

/* La giornata: l'altezza di ogni blocco e' la sua durata, le pause sono blocchi veri. */
function dayScale(rows, next) {
  return '<ol class="day" aria-label="La giornata in scala: l’altezza di ogni blocco è la sua durata">' + rows.map(r => {
    if (r.br) {
      return '<li class="rest" style="--m:' + r.min + '"><span class="tm">' + r.from + '</span><div class="rb"><b>' + esc(r.t) + '</b><span class="mn">' + r.min + ' min</span> <p>' + esc(r.d) + '</p></div></li>';
    }
    const d = DONE[r.id](), now = !!next && next.id === r.id;
    return '<li class="work' + (d ? ' done' : now ? ' now' : '') + '" style="--m:' + r.min + '"><span class="tm">' + r.from + '</span>'
      + '<a class="wb" href="' + r.href + '"><b>' + esc(r.t) + '</b><span class="mn">' + r.min + ' min, fino alle ' + r.to + '</span><p>' + esc(r.d) + '</p>'
      + '<span class="wk" aria-hidden="true">' + TICK + '</span>' + (d ? '<span class="sr">fatto</span>' : now ? '<span class="sr">prossimo passo</span>' : '') + '</a></li>';
  }).join('') + '</ol>';
}

/* In cima: il titolo del passo, il pulsante, e il piano in scala con l'ora di inizio. */
function todayHTML(rows, dl) {
  const sess = rows.filter(r => r.id), work = sess.reduce((t, r) => t + r.min, 0), end = rows[rows.length - 1].to;
  const next = nextStep(rows), nd = sess.filter(r => DONE[r.id]()).length, pauses = rows.filter(r => r.br && r.t === 'Pausa').length;
  const nump = pauses === 1 ? 'una pausa' : pauses === 2 ? 'due pause' : pauses + ' pause';
  let h = '<section class="hero today"><p class="when">' + esc(dateLong(new Date())) + '</p>';
  if (dl === 0) {
    h += '<h1><span class="mk">Oggi è il giorno.</span></h1><p class="sub">Questa guida è per i giorni prima. Oggi non si studia: leggi «La mattina» nella pagina Esame e vai. Hai già fatto il lavoro.</p><a class="btn big" href="#esame">Apri la pagina Esame</a></section>';
    return { html: h, next, end };
  }
  h += '<h1><span class="mk">' + esc(next ? next.t : 'Giornata finita.') + '</span></h1><p class="sub">' + (next ? esc(next.d) : 'Hai fatto tutto. Adesso basta: niente studio stasera. Quello che hai rifatto oggi si fissa dormendo.') + '</p>'
    + (next ? '<a class="btn big" href="' + next.href + '">' + (nd ? 'Continua' : 'Comincia') + ': ' + esc(next.t) + '</a>' : '<a class="btn big" href="#esame">Rileggi «La sera prima»</a>')
    + '<p class="what">' + (nd === 1 ? '1 passo su ' + sess.length + ' fatto.' : nd + ' passi su ' + sess.length + ' fatti.') + '</p></section>';
  if (dl === 1) h += '<section class="card"><p class="fine" style="margin:0">Domani c’è lo scritto: se oggi fai la giornata, non allungarla e finisci entro le ' + end + '. Dopo, niente.</p></section>';
  h += '<section class="plan"><h2>La giornata in scala</h2><div class="dtr"><label class="dt" for="startAt" style="margin:0">Inizi alle</label><input type="time" id="startAt" value="' + esc(S.start || '09:00') + '"><span class="dl">Fine alle ' + end + '</span></div>'
    + '<p class="what">Studio vero: circa ' + hm(work) + ', con ' + nump + ' e il pranzo. L’altezza di ogni blocco è la sua durata: le pause fanno parte del piano. Gli orari sono una guida: se un passo finisce prima, passa al successivo.</p>'
    + dayScale(rows, next) + '</section>';
  return { html: h, next, end };
}

/* La barra del passo: la stessa giornata, in piccolo, sempre in alto mentre lavori. */
function stepBar(id) {
  const rows = planRows(), r = rows.find(x => x.id === id);
  if (!r) return '';
  const sess = rows.filter(x => x.id), n = sess.findIndex(x => x.id === id) + 1;
  return '<a class="sbar" href="#giorno" aria-label="Torna al piano della giornata"><span class="sb-t"><span class="sb-go">‹ Piano</span><b>' + esc(r.t) + '</b><span class="sb-n">passo ' + n + ' di ' + sess.length + '</span></span>'
    + '<span class="sb-s" aria-hidden="true">' + rows.map(x => '<i class="' + (x.br ? 'br' : x.id === id ? 'here' : DONE[x.id]() ? 'done' : 'todo') + '" style="flex:' + x.min + '"></i>').join('') + '</span></a>';
}

/* Quando un passo e' fatto: cosa viene dopo. Se viene una pausa, lo dice prima. */
function nextUp(id) {
  const rows = planRows(), k = rows.findIndex(r => r.id === id);
  if (k < 0) return '';
  const a = rows[k + 1], b = rows[k + 2];
  if (!a) return '<section class="nextup"><p class="nu-l">Questo era l’ultimo passo</p><p class="nu-t">La giornata finisce qui.</p><a class="btn ghost" href="#giorno">Torna al piano</a></section>';
  if (a.br) {
    return '<section class="nextup"><p class="nu-l">Passo fatto</p><p class="nu-t">Adesso ' + (a.t === 'Pranzo' ? 'il pranzo' : 'una pausa') + ' di ' + a.min + ' minuti. ' + esc(a.d) + '</p>'
      + (b && b.id ? '<p class="what" style="margin-top:0">Poi: ' + esc(b.t) + '.</p><a class="btn ghost" href="' + b.href + '">Vai a ' + esc(b.t) + '</a>' : '<a class="btn ghost" href="#giorno">Torna al piano</a>') + '</section>';
  }
  return '<section class="nextup"><p class="nu-l">Passo fatto</p><p class="nu-t">Il prossimo: ' + esc(a.t) + '.</p><a class="btn" href="' + a.href + '">Vai a ' + esc(a.t) + '</a></section>';
}
