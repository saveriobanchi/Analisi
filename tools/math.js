#!/usr/bin/env node
/*
  Pre-render every formula of Monte Analisi to SVG at build time, so the page needs no math library at runtime.

  Input (stdin):  JSON array of keys, each "I:<tex>" (inline) or "D:<tex>" (display)
  Output (stdout): JSON { glyphs: {id: pathData}, tokens: {char: text}, items: {key: svg}, errors: [{key, message}] }

  Glyph outlines are shared: every <path> MathJax emits goes into one global table, and each formula
  references them with <use href="#id">. The most frequent fragments of the markup are replaced by one
  character each (see TOKENS), which halves the size; the page expands them before inserting a formula.
  Requires the "mathjax" npm package (npm install).
*/
const fs = require('fs');

const keys = JSON.parse(fs.readFileSync(0, 'utf8'));

require('mathjax').init({
  loader: { load: ['input/tex-full', 'output/svg', 'adaptors/liteDOM'] },
  tex: { packages: { '[+]': [] } },
  svg: { fontCache: 'local', internalSpeechTitles: false },
  startup: { typeset: false }
}).then(MathJax => {
  const A = MathJax.startup.adaptor;
  const glyphs = {}; const byPath = new Map(); let gid = 0;
  const items = {}; const errors = [];

  // token characters never occur in the serialised markup: text and attribute values escape them
  const TOKENS = {
    '~': "<g stroke='currentColor' fill='currentColor' stroke-width='0' transform='scale(1,-1)'>",
    '[': "<use href='#",
    ']': "'></use>",
    '{': "<g transform='translate(",
    '}': ")'>",
    '|': '</g>'
  };
  const tokenize = s => {
    for (const [c, t] of Object.entries(TOKENS)) s = s.split(t).join(c);
    return s;
  };
  const escText = s => s.replace(/[&<>"'~\[\]{}|]/g, c => '&#x' + c.charCodeAt(0).toString(16) + ';')
    .replace(/[^\x20-\x7e]/g, c => '&#x' + c.codePointAt(0).toString(16) + ';');
  const DROP = /^(data-|role$|focusable$|xmlns|aria-)/;

  const expand = s => s.replace(/[~[\]{}|]/g, c => TOKENS[c]);

  function glyphId(d) {
    if (!byPath.has(d)) { const id = 'mj' + (gid++).toString(36); byPath.set(d, id); glyphs[id] = d; }
    return byPath.get(d);
  }

  // first pass: collect the formula's local <defs> (id -> d), then serialise with global ids
  function serialise(node, local, isRoot) {
    const kind = A.kind(node);
    if (kind === '#text') return escText(A.value(node));
    if (kind === 'defs') return '';
    const attrs = A.allAttributes(node).filter(a => !DROP.test(a.name));
    let out = [];
    for (const a of attrs) {
      if (a.name === 'xlink:href' || a.name === 'href') {
        const id = String(a.value).replace(/^#/, '');
        if (!(id in local)) throw new Error('missing glyph ' + id);
        out.push(`href='#${glyphId(local[id])}'`);
      } else {
        out.push(`${a.name}='${escText(String(a.value))}'`);
      }
    }
    const kids = A.childNodes(node).map(k => serialise(k, local, false)).join('');
    if (kind === 'g' && (!out.length || !kids)) return kids; // a bare or empty group adds nothing
    if (kind === 'svg' && isRoot) out = out.filter(s => !/^(xmlns|style)/.test(s));
    return `<${kind}${out.length ? ' ' + out.join(' ') : ''}>${kids}</${kind}>`;
  }

  function collectDefs(node, local) {
    if (A.kind(node) === 'defs') {
      for (const p of A.childNodes(node)) local[A.getAttribute(p, 'id')] = A.getAttribute(p, 'd');
      return;
    }
    if (A.kind(node) !== '#text') A.childNodes(node).forEach(k => collectDefs(k, local));
  }

  function hasError(node) {
    if (A.kind(node) === '#text') return false;
    if (A.getAttribute(node, 'data-mml-node') === 'merror') return true;
    return A.childNodes(node).some(hasError);
  }

  for (const key of keys) {
    const display = key[0] === 'D'; const tex = key.slice(2);
    try {
      MathJax.texReset();
      const box = MathJax.tex2svg(tex, { display });
      const svg = A.firstChild(box);
      if (hasError(svg) || /fill="red"/.test(A.outerHTML(svg))) {
        const msg = A.textContent(svg) || 'TeX error';
        errors.push({ key, message: msg });
      }
      const local = {}; collectDefs(svg, local);
      const valign = (A.getAttribute(svg, 'style') || '').match(/vertical-align:\s*([-\d.]+ex)/);
      let s = serialise(svg, local, true);
      s = s.replace(/^<svg/, `<svg style='vertical-align:${valign ? valign[1] : '0'}'`);
      const t = tokenize(s);
      if (expand(t) !== s) throw new Error('token round trip failed');
      items[key] = t;
    } catch (e) {
      errors.push({ key, message: String(e && e.message || e) });
    }
  }
  process.stdout.write(JSON.stringify({ glyphs, tokens: TOKENS, items, errors }));
}).catch(e => { console.error(e); process.exit(1); });
