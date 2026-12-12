#!/usr/bin/env python3
"""Formulario A4 fronte-retro per lo scritto di Analisi 2.

Legge fronte.txt e retro.txt (testo con formule TeX tra $...$), scrive dist/formulario.html.
Il PDF si ottiene con `node formulario/render.js` (Chromium + MathJax locale).

Sintassi dei file:
  @col                nuova colonna (tre per facciata)
  ## Titolo           nuovo blocco, con il titolo nella barra
  testo               paragrafo
  - testo             voce (rientro sospeso)
  ! testo             attenzione / trappola
  = $formula$         riga centrata
  | a | b | c |       riga di tabella (righe consecutive = una tabella; | --- | per l'intestazione)
Inline: **grassetto**, //corsivo//, $formula$.
"""
import html
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIST = HERE / "dist"


def inline(s):
    maths = []

    def keep(m):
        tex = m.group(1).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        maths.append(r"\(" + tex + r"\)")
        return "\x00%d\x00" % (len(maths) - 1)

    t = re.sub(r"\$([^$]+)\$", keep, s)
    t = html.escape(t, quote=False)
    t = re.sub(r"\{(\d+)\}", r'<span class="n">\1</span>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"//(.+?)//", r"<i>\1</i>", t)
    return re.sub(r"\x00(\d+)\x00", lambda m: maths[int(m.group(1))], t)


def split_cells(row):
    row = row.strip()
    if row.startswith("|"):
        row = row[1:]
    if row.endswith("|"):
        row = row[:-1]
    cells, cur, inm = [], "", False
    for ch in row:
        if ch == "$":
            inm = not inm
        if ch == "|" and not inm:
            cells.append(cur)
            cur = ""
        else:
            cur += ch
    cells.append(cur)
    return cells


def render_blocks(lines):
    out, i = [], 0
    cur = None

    def close():
        nonlocal cur
        if cur is not None:
            out.append("</section>")
            cur = None

    while i < len(lines):
        ln = lines[i].rstrip()
        i += 1
        if not ln.strip() or ln.startswith("#!"):
            continue
        if ln.startswith("## "):
            close()
            out.append('<section class="b"><h2>%s</h2>' % inline(ln[3:].strip()))
            cur = True
        elif ln.startswith("- "):
            out.append('<p class="i">%s</p>' % inline(ln[2:]))
        elif ln.startswith("~ "):
            out.append('<p class="i o">%s</p>' % inline(ln[2:]))
        elif ln.startswith("! "):
            out.append('<p class="w"><span class="x">!</span>%s</p>' % inline(ln[2:]))
        elif ln.startswith("= "):
            out.append('<p class="e">%s</p>' % inline(ln[2:]))
        elif ln.startswith("|"):
            rows = [ln]
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(lines[i].rstrip())
                i += 1
            t = ["<table>"]
            head = False
            for r in rows:
                cells = [c.strip() for c in split_cells(r.strip())]
                if all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
                    head = True
                    continue
                t.append("<tr>" + "".join("<td>%s</td>" % inline(c) for c in cells) + "</tr>")
            t.append("</table>")
            out.append("".join(t))
        else:
            out.append("<p>%s</p>" % inline(ln))
    close()
    return "\n".join(out)


def page(path, cls, title):
    txt = path.read_text(encoding="utf-8")
    cols = re.split(r"^@col\s*$", txt, flags=re.M)
    head, cols = cols[0], cols[1:]
    body = "\n".join('<div class="col">%s</div>' % render_blocks(c.split("\n")) for c in cols)
    return '<div class="page %s"><div class="top">%s</div><div class="cols">%s</div></div>' % (
        cls, inline(head.strip()), body)


CSS = r"""
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:#fff;color:#000}
body{font-family:Carlito,Calibri,"Liberation Sans",Arial,sans-serif;font-size:var(--fs,6.55pt);line-height:1.22;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:210mm;height:297mm;padding:4.2mm 4.6mm 3.6mm;overflow:hidden;page-break-after:always;display:flex;flex-direction:column}
.page:last-child{page-break-after:auto}
.top{font-size:7.4pt;font-weight:700;border-bottom:0.5pt solid #000;padding-bottom:0.8mm;margin-bottom:1.6mm;letter-spacing:.01em}
.cols{flex:1;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));column-gap:3.2mm;min-height:0}
.col{display:flex;flex-direction:column;justify-content:flex-start;gap:1.2mm;min-height:0;overflow:visible}
.b{border:0.45pt solid #000;border-radius:0.6mm;padding:0 1.3mm 0.9mm;break-inside:avoid}
.b h2{font-size:7pt;line-height:1.2;margin:0 -1.3mm 0.8mm;padding:0.35mm 1.3mm;background:#222;color:#fff;font-weight:700;border-radius:0.5mm 0.5mm 0 0;letter-spacing:.01em}
.b p{margin:0 0 .45mm}
.b p.i{padding-left:1.7mm;text-indent:-1.7mm}
.b p.i::before{content:"\2022\00a0";}
.b p.w{background:#e9e9e9;padding:0 .8mm;margin-left:-.4mm;margin-right:-.4mm;border-radius:.4mm}
.b p.w .x{display:inline-block;background:#000;color:#fff;font-weight:700;border-radius:50%;width:2.3mm;height:2.3mm;line-height:2.3mm;text-align:center;font-size:5.6pt;margin-right:.9mm;vertical-align:.05mm}
.b p.e{text-align:center;margin:.2mm 0 .5mm}
.b table{border-collapse:collapse;width:100%;margin:0 0 .6mm}
.b td{border:0.3pt solid #777;padding:.1mm .7mm;vertical-align:top}
mjx-container{margin:0 !important;text-indent:0;line-height:0}
mjx-container[jax="SVG"]{display:inline-block}
mjx-container svg{vertical-align:middle}
b{font-weight:700}
"""

HTML = """<!doctype html>
<html lang="it"><head><meta charset="utf-8"><title>Formulario Analisi 2</title>
<style>%(css)s</style>
<script>window.MathJax={tex:{inlineMath:[['\\\\(','\\\\)']],packages:{'[+]':[]}},svg:{fontCache:'none',scale:%(mjs)s},startup:{typeset:false}};</script>
<script src="%(mj)s"></script>
</head><body>
%(front)s
%(back)s
</body></html>
"""


def main():
    DIST.mkdir(exist_ok=True)
    mj = (HERE.parent / "node_modules" / "mathjax" / "es5" / "tex-svg.js").as_uri()
    front = page(HERE / "fronte.txt", "front", "")
    back = page(HERE / "retro.txt", "back", "")
    (DIST / "formulario.html").write_text(HTML % {"css": CSS, "mj": mj, "mjs": "0.93", "front": front, "back": back},
                                          encoding="utf-8")
    print("scritto", DIST / "formulario.html")


if __name__ == "__main__":
    main()
