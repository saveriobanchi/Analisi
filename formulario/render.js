#!/usr/bin/env node
// Chromium + MathJax locale: formulario/dist/formulario.html -> formulario.pdf (A4, 2 facciate) e misura dei colmi.
const path = require('path');
const { chromium } = require('playwright');
const dist = path.join(__dirname, 'dist');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.join(dist, 'formulario.html'));
  await page.waitForFunction(() => window.MathJax && MathJax.startup && MathJax.startup.promise);
  await page.evaluate(() => MathJax.typesetPromise());
  const info = await page.evaluate(() => {
    const out = [];
    document.querySelectorAll('.page').forEach((pg, pi) => {
      pg.querySelectorAll('.col').forEach((col, ci) => {
        const kids = [...col.children];
        kids.forEach(k => out.push({ blk: (k.querySelector('h2')||{}).textContent, h: Math.round(k.getBoundingClientRect().height) }));
        const used = kids.reduce((s, k) => s + k.getBoundingClientRect().height, 0) + 4.5 * Math.max(0, kids.length - 1);
        out.push({ page: pi, col: ci, h: Math.round(col.clientHeight), used: Math.round(used), over: col.scrollHeight - col.clientHeight, blocks: kids.length });
      });
    });
    return { out, err: [...document.querySelectorAll('mjx-merror, .mjx-error')].map(e => e.textContent.slice(0, 80)) };
  });
  console.log(JSON.stringify(info.out));
  if (info.err.length) console.log('ERRORI TeX:', info.err);
  await page.pdf({ path: path.join(dist, 'formulario.pdf'), format: 'A4', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 }, preferCSSPageSize: true });
  await browser.close();
})();
