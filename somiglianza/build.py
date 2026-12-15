#!/usr/bin/env python3
"""Metodo di somiglianza: una pagina sola, senza script, con i modelli della soluzione particolare.

Solo quello che serve: la forma generale e i sette modelli (senza risonanza e con risonanza).
Le formule sono disegnate in anticipo con tools/math.js e scritte dentro la pagina.
Uscita: somiglianza/dist/somiglianza.html (comincia con <title>) e index.html per le prove in locale.
"""
import importlib.util
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "strategia"))
sys.path.insert(0, str(ROOT / "manuale"))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


A = _load("allenamento_build", ROOT / "allenamento" / "build.py")
G = A.G
GI = _load("giorno_build", ROOT / "giorno" / "build.py")

# (g, senza risonanza, [(quando, forma con risonanza)], nota)
MODELS = [
    (r"g(t)=K",
     r"y_p=A",
     [("$b=0$ (0 è radice semplice)", r"y_p=A\,t"),
      ("$a=b=0$ (0 è radice doppia)", r"y_p=A\,t^2")],
     ""),
    (r"g(t)=\text{polinomio di grado }m",
     r"y_p=A_mt^m+\dots+A_1t+A_0",
     [("$b=0$ (0 è radice semplice)", r"y_p=t\,(A_mt^m+\dots+A_0)"),
      ("$a=b=0$ (0 è radice doppia)", r"y_p=t^2\,(A_mt^m+\dots+A_0)")],
     "Il polinomio è completo: ci sono tutte le potenze, anche se $g$ non le ha."),
    (r"g(t)=K\,e^{\mu t}",
     r"y_p=A\,e^{\mu t}",
     [("$\\mu$ è radice semplice di $\\chi$", r"y_p=A\,t\,e^{\mu t}"),
      ("$\\mu$ è radice doppia ($\\mu=-a/2$)", r"y_p=A\,t^2e^{\mu t}")],
     ""),
    (r"g(t)=P_m(t)\,e^{\mu t}",
     r"y_p=Q_m(t)\,e^{\mu t}",
     [("$\\mu$ è radice semplice di $\\chi$", r"y_p=t\,Q_m(t)\,e^{\mu t}"),
      ("$\\mu$ è radice doppia ($\\mu=-a/2$)", r"y_p=t^2\,Q_m(t)\,e^{\mu t}")],
     "$Q_m$ è un polinomio completo dello stesso grado di $P_m$."),
    (r"g(t)=\cos\nu t\ \text{ o }\ \sin\nu t\ \text{ (o una loro combinazione)}",
     r"y_p=A\cos\nu t+B\sin\nu t",
     [("$a=0$ e $b=\\nu^2$ ($\\pm i\\nu$ sono le radici)", r"y_p=t\,(A\cos\nu t+B\sin\nu t)")],
     "Servono sempre sia il coseno sia il seno, anche se $g$ ne ha uno solo."),
    (r"g(t)=e^{\mu t}\big[p(t)\cos\nu t+q(t)\sin\nu t\big]",
     r"y_p=e^{\mu t}\big[P(t)\cos\nu t+Q(t)\sin\nu t\big]",
     [("$\\mu\\pm i\\nu$ sono le radici di $\\chi$", r"y_p=t\,e^{\mu t}\big[P(t)\cos\nu t+Q(t)\sin\nu t\big]")],
     "$P$ e $Q$ sono polinomi completi, di grado uguale al maggiore tra i gradi di $p$ e $q$."),
]


def main():
    tok, _pt, sprite = GI.boot()
    ctx = G.Ctx()
    il = lambda s: G.inline(s, ctx)  # noqa: E731
    dm = lambda tex: G.blocks(["$$", tex, "$$"], ctx)  # noqa: E731

    def row_calm(tex):
        return '<div class="row"><p class="lb">Senza risonanza</p><div class="f">' + dm(tex) + "</div></div>"

    def row_res(cases):
        li = "".join('<li><p class="w">Se ' + il(c) + '</p><div class="f">' + dm(f) + "</div></li>" for c, f in cases)
        return '<div class="row res"><p class="lb">Con risonanza</p><ul class="cases">' + li + "</ul></div>"

    cards = []
    for g, calm, res, note in MODELS:
        cards.append('<article class="m"><div class="g">' + dm(g) + "</div>" + row_calm(calm) + row_res(res) +
                     ('<p class="note">' + il(note) + "</p>" if note else "") + "</article>")
    cards.append('<article class="m"><div class="g">' + dm(r"g=g_1+g_2") + "</div>" +
                 '<div class="row"><p class="lb">Si somma</p><div class="f">' + dm(r"y_p=y_{p,1}+y_{p,2}") + "</div></div>" +
                 '<p class="note">Ogni termine ha il suo modello e la sua risonanza, da guardare separatamente.</p></article>')

    head = ('<header><h1>Metodo di somiglianza</h1><p class="sub">Equazione non omogenea del secondo ordine ' + il(r"$y''+a\,y'+b\,y=g(t)$") +
            ', con polinomio caratteristico ' + il(r"$\chi(\lambda)=\lambda^2+a\lambda+b$") + ".</p></header>")
    rule = ('<section class="rule"><h2>La forma generale</h2>'
            "<p>Scrivi il termine noto così</p>" + dm(r"g(t)=e^{\mu t}\big[p(t)\cos\nu t+q(t)\sin\nu t\big]") +
            "<p>e sia " + il("$m$") + " il grado maggiore tra " + il("$p$") + " e " + il("$q$") + ". Allora</p>" +
            dm(r"y_p=t^k\,e^{\mu t}\big[P(t)\cos\nu t+Q(t)\sin\nu t\big]") +
            "<p>con " + il("$P,Q$") + " polinomi completi di grado " + il("$m$") + " e " + il("$k$") + " la molteplicità di " + il(r"$\mu+i\nu$") +
            " come radice di " + il(r"$\chi$") + " (" + il("$k=0$") + " se non lo è). Se " + il(r"$\mu+i\nu$") +
            " è radice c'è <strong>risonanza</strong>: la forma si moltiplica per " + il("$t$") + " o " + il("$t^2$") + ".</p></section>")
    body = head + rule + '<section class="models"><h2>I modelli</h2>' + "".join(cards) + "</section>"

    # ---- formule: una sola corsa di math.js, poi scritte dentro la pagina (nessuno script)
    gd = A.render_keys(ctx.keys)
    assert gd["tokens"] == tok, "i token di math.js sono cambiati"
    T = A.Table()
    expand = lambda x: re.sub(r"[~\[\]{}|]", lambda m: tok[m.group(0)], x)  # noqa: E731

    def one(m):
        sv = gd["items"][m.group(1)]
        if m.group(1).startswith("D:"):
            e = ["d", sv]
        else:
            va = re.match(r"^<svg style='vertical-align:([-\d.]+ex)'", sv)
            e = ["i", va.group(1) if va else "0", sv]
        e = T.items[T.put(e, gd["glyphs"])]
        if e[0] == "d":
            return '<span class="mxd">' + expand(e[1]) + "</span>"
        return '<span class="mx" style="vertical-align:' + e[1] + '">' + expand(e[2]) + "</span>"
    body = re.sub(r"\x00M([\s\S]+?)\x00", one, body)
    paths = "".join(f'<path id="{k}" d="{v}"/>' for k, v in sorted(T.paths.items()))
    glyphs = ('<svg id="mj-glyphs" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false" '
              'style="position:absolute;width:0;height:0;overflow:hidden"><defs>' + paths + "</defs></svg>")

    page = (HERE / "page.html").read_text(encoding="utf-8")
    css = (HERE / "style.css").read_text(encoding="utf-8")
    page = page.replace("<!--@GLYPHS@-->", glyphs).replace("<!--@BODY@-->", body)
    page = G.html_ascii(page).replace("/*@CSS@*/", G.css_ascii(css))
    if not page.isascii():
        sys.exit("l'uscita non e' ASCII")
    if "\x00" in page:
        sys.exit("formule non sostituite")
    dist = HERE / "dist"
    dist.mkdir(exist_ok=True)
    (dist / "somiglianza.html").write_text(page)
    full = ('<!doctype html>\n<html lang="it">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n</head>\n<body>\n' + page + "\n</body>\n</html>\n")
    (dist / "index.html").write_text(full)
    print(f"somiglianza/dist: {len(page) // 1024} KB, {len(MODELS) + 1} modelli, {len(T.items)} formule")


if __name__ == "__main__":
    main()
