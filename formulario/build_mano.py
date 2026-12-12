#!/usr/bin/env python3
"""Formulario da ricopiare a mano (A4 fronte-retro, due colonne per facciata).

Legge mano-fronte.txt e mano-retro.txt (stessa sintassi di build.py, più:
  ~ testo     riga facoltativa: nel PDF ha un cerchietto grigio in margine, si taglia per prima se manca spazio
  {7}         numeretto grigio: quante volte la regola è uscita nei Vero/Falso reali (non si ricopia)
e scrive dist/a-mano.html. Il PDF si ottiene con `node formulario/render.js a-mano`.
"""
import pathlib

import build as B

HERE = B.HERE
DIST = B.DIST

# Scala 1:1 con la scrittura piccola ma leggibile: riga di 4,5 mm, circa 48 caratteri per colonna.
CSS = r"""
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:#fff;color:#111}
body{font-family:Carlito,Calibri,"Liberation Sans",Arial,sans-serif;font-size:10.6pt;line-height:4.5mm;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:210mm;height:297mm;padding:7mm 8mm 6mm 11mm;overflow:hidden;page-break-after:always;display:flex;flex-direction:column}
.page:last-child{page-break-after:auto}
.top{font-size:9.6pt;font-weight:700;line-height:4.5mm;border-bottom:0.8pt solid #1d3b8b;padding-bottom:1mm;margin-bottom:2mm;color:#1d3b8b}
.top b{font-weight:700}
.cols{flex:1;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));min-height:0}
.col{display:flex;flex-direction:column;gap:2.2mm;min-height:0;padding:0 3.2mm 0 0;overflow:visible}
.col+.col{border-left:0.5pt dashed #999;padding:0 0 0 3.6mm}
.b{break-inside:avoid;position:relative}
.b h2{font-size:11.2pt;line-height:4.8mm;margin:0 0 .6mm;font-weight:700;color:#1d3b8b;border-bottom:0.7pt solid #1d3b8b;padding-bottom:.1mm}
.b p{margin:0 0 .5mm}
.b p.i{padding-left:3mm;text-indent:-3mm;position:relative}
.b p.i::before{content:"\2022\00a0\00a0";}
.b p.i.o::before{content:"";display:inline-block;width:2mm;height:2mm;border:0.6pt solid #777;border-radius:50%;margin:0 1mm 0 0;vertical-align:-.15mm}
.b p.w{padding-left:3.6mm;text-indent:-3.6mm}
.b p.w .x{display:inline-block;color:#b3261e;font-weight:700;width:3.6mm;text-indent:0;text-align:left}
.b p.e{text-align:center;margin:.3mm 0 .6mm}
.b table{border-collapse:collapse;width:100%;margin:.4mm 0 .8mm}
.b td{border:0.5pt solid #444;padding:.2mm 1mm;vertical-align:top;line-height:4.5mm}
span.n{font-size:7.6pt;color:#888;font-weight:400;vertical-align:.8mm;margin-left:.5mm;letter-spacing:0}
mjx-container{margin:0 !important;text-indent:0;line-height:0}
mjx-container[jax="SVG"]{display:inline-block}
mjx-container svg{vertical-align:middle}
b{font-weight:700}
"""

HTML = """<!doctype html>
<html lang="it"><head><meta charset="utf-8"><title>Formulario da ricopiare a mano</title>
<style>%(css)s</style>
<script>window.MathJax={tex:{inlineMath:[['\\\\(','\\\\)']]},svg:{fontCache:'none',scale:1.02},startup:{typeset:false}};</script>
<script src="%(mj)s"></script>
</head><body>
%(front)s
%(back)s
</body></html>
"""


def main():
    DIST.mkdir(exist_ok=True)
    mj = (HERE.parent / "node_modules" / "mathjax" / "es5" / "tex-svg.js").as_uri()
    front = B.page(HERE / "mano-fronte.txt", "front", "")
    back = B.page(HERE / "mano-retro.txt", "back", "")
    (DIST / "a-mano.html").write_text(HTML % {"css": CSS, "mj": mj, "front": front, "back": back}, encoding="utf-8")
    print("scritto", DIST / "a-mano.html")


if __name__ == "__main__":
    main()
