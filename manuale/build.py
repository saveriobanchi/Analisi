#!/usr/bin/env python3
"""Il manuale definitivo: teoria, esame e casi reali in un solo file.

Mette insieme, sezione per sezione (1.1 ... 10.5):
  - la teoria del manuale (guida/content/*.md), con gli stessi blocchi e le stesse figure;
  - gli enunciati che i quesiti reali citano (esercizi/content/teoria.txt), con quante volte servono;
  - le statistiche dei 33 fogli reali (analisi_def.py);
  - i casi reali svolti passo per passo (esercizi/dist, che li legge da esercizi/content/studio-NN.txt);
e in più la pagina «L'esame», le 34 domande di teoria aperte, il formulario e il kit dei controesempi.

Prima vanno costruiti il manuale di teoria e il portale: guida/build.py ha già reso le formule, qui si riusano il
motore (guida/build.py) e i dati già disegnati (esercizi/dist). Le formule finiscono in una tabella unica senza
doppioni, con i glifi uniti: la pagina le espande solo quando servono.

Uscita: manuale/dist/manuale.html (per gli Artifacts) e manuale/dist/index.html (documento completo), tutto ASCII.
"""
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "strategia"))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


G = _load("guida_build", ROOT / "guida" / "build.py")          # blocks(), inline(), Ctx, figures
import analisi  # noqa: E402  (strategia)
import analisi_def  # noqa: E402
import casi  # noqa: E402  (strategia): lettura dei dati del portale

DIST = ROOT / "esercizi" / "dist"
REF = re.compile(r"\[(mj[0-9a-z]+)(?=['\]])")
PH = re.compile(r"<!--m(\d+)-->")
LINKS = [(re.compile(r'href="#s-(\d+)-(\d+)"'), r'href="#/s/\1.\2"'), (re.compile(r'href="#cap-(\d+)"'), r'href="#/c/\1"'),
         (re.compile(r'href="#teoria"'), 'href="#/aperte"')]


def links(s):
    for rx, rep in LINKS:
        s = rx.sub(rep, s)
    return s

TC = re.compile(r'<a class="tc" href="#" data-t="([^"]+)">(.*?)</a>')
secnum = lambda s: tuple(int(x) for x in s.split("."))  # noqa: E731


# ------------------------------------------------------------------ tabella delle formule
class Table:
    """Una sola tabella di formule per tutta la pagina; i glifi (i contorni dei simboli) sono uniti per contenuto."""

    def __init__(self):
        self.items, self.index, self.glyph_id, self.paths = [], {}, {}, {}

    def gid(self, d):
        if d not in self.glyph_id:
            n, s = len(self.glyph_id), ""
            while True:
                s = "0123456789abcdefghijklmnopqrstuvwxyz"[n % 36] + s
                n //= 36
                if not n:
                    break
            self.glyph_id[d] = "g" + s
            self.paths["g" + s] = d
        return self.glyph_id[d]

    def put(self, entry, src_glyphs):
        e = list(entry)
        e[-1] = REF.sub(lambda m: "[" + self.gid(src_glyphs[m.group(1)]), e[-1])
        k = json.dumps(e, ensure_ascii=False)
        if k not in self.index:
            self.index[k] = len(self.items)
            self.items.append(e)
        return self.index[k]

    def portal(self, obj, table, glyphs):
        """Rinumera le formule di un oggetto del portale (stringhe con <!--mN-->); la teoria citata diventa un bottone."""
        if isinstance(obj, str):
            s = PH.sub(lambda m: f"<!--m{self.put(table[int(m.group(1))], glyphs)}-->", obj)
            return links(TC.sub(r'<button type="button" class="tc" data-t="\1">\2</button>', s))
        if isinstance(obj, list):
            return [self.portal(v, table, glyphs) for v in obj]
        if isinstance(obj, dict):
            return {k: self.portal(v, table, glyphs) for k, v in obj.items()}
        return obj


def render_keys(keys):
    r = subprocess.run(["node", str(ROOT / "tools" / "math.js")], input=json.dumps(sorted(keys)),
                       capture_output=True, text=True, cwd=ROOT)
    if r.returncode:
        sys.exit("tools/math.js non funziona (npm install nella radice)\n" + r.stderr)
    data = json.loads(r.stdout)
    if data["errors"]:
        for e in data["errors"]:
            print("errore TeX:", e["key"], "->", e["message"], file=sys.stderr)
        sys.exit(f"{len(data['errors'])} formule non compilano")
    return data


# ------------------------------------------------------------------ teoria dal manuale
def load_teoria(ctx):
    chapters = []
    for p in sorted((ROOT / "guida" / "content").glob("[0-9][0-9]-*.md")):
        txt = p.read_text(encoding="utf-8")
        m = re.match(r"^---\n([\s\S]+?)\n---\n", txt)
        meta = dict(re.findall(r"^(\w+):\s*(.*)$", m.group(1), re.M))
        secs, cur, pre = [], None, []
        for line in txt[m.end():].split("\n"):
            h = re.match(r"^##\s+(\d+\.\d+)\s+(.+)$", line)
            if h:
                cur = {"n": h.group(1), "t": G.inline(h.group(2).strip(), ctx), "lines": []}
                secs.append(cur)
                continue
            (cur["lines"] if cur else pre).append(line)
        for s in secs:
            s["h"] = G.blocks(s.pop("lines"), ctx)
        chapters.append({"n": int(meta["n"]), "title": G.inline(meta["title"], ctx), "short": G.inline(meta["short"], ctx),
                         "lead": G.inline(meta.get("lead", ""), ctx), "weight": float(meta.get("weight", 0) or 0),
                         "intro": G.blocks(pre, ctx), "secs": secs})
    return sorted(chapters, key=lambda c: c["n"])


def load_formulario(ctx):
    """Le tabelle «Argomento ¦ Da ricordare» di ogni capitolo (blocco #sheet di Monte Analisi)."""
    out = {}
    for p in sorted((ROOT / "src" / "content").glob("ch[0-9][0-9].txt")):
        n = int(p.stem[2:])
        lines, on = [], False
        for line in p.read_text(encoding="utf-8").split("\n"):
            if line.startswith("#sheet"):
                on = True
                continue
            if on and line.startswith("#"):
                break
            if on and "¦" in line:
                lines.append(line)
        rows = [[G.inline(c.strip(), ctx) for c in r.split("¦", 1)] for r in lines[1:]]
        out[n] = rows
    return out


# ------------------------------------------------------------------ casi e statistiche
def portal_boot():
    html = (DIST / "esercizi.html").read_text(encoding="utf-8")
    dec = json.JSONDecoder()
    grab = lambda k: dec.raw_decode(html[html.index(f'"{k}":') + len(k) + 3:])[0]  # noqa: E731
    sprite = dict(re.findall(r'<path id="(mj[0-9a-z]+)" d="([^"]*)"/>', html))
    return grab("tok"), grab("st"), grab("pt"), sprite


def main():
    tok, names, pt, sprite = portal_boot()
    ctx = G.Ctx()
    chapters = load_teoria(ctx)
    sheet = load_formulario(ctx)
    esame_md = G.blocks((HERE / "content" / "esame.md").read_text(encoding="utf-8").split("\n"), ctx)
    kit_rows = [[c.strip() for c in l.strip().strip("|").split("|")]
                for l in (HERE / "content" / "kit.md").read_text(encoding="utf-8").split("\n") if l.startswith("|")][2:]
    assert all(len(r) == 2 for r in kit_rows), "kit.md: due colonne per riga"
    kit = [[G.inline(a, ctx), G.inline(b, ctx)] for a, b in kit_rows]

    # formule del manuale: una sola corsa di math.js
    gd = render_keys(ctx.keys)
    assert gd["tokens"] == tok, "i token di math.js sono cambiati tra manuale e portale"
    T = Table()

    def inject(s):
        def one(m):
            k = m.group(1)
            sv = gd["items"][k]
            if k.startswith("D:"):
                e = ["d", sv]
            else:
                va = re.match(r"^<svg style='vertical-align:([-\d.]+ex)'", sv)
                e = ["i", va.group(1) if va else "0", sv]
            return f"<!--m{T.put(e, gd['glyphs'])}-->"
        return links(re.sub(r"\x00M([\s\S]+?)\x00", one, s))

    for c in chapters:
        c["title"], c["lead"], c["intro"], c["short"] = inject(c["title"]), inject(c["lead"]), inject(c["intro"]), inject(c["short"])
        for s in c["secs"]:
            s["t"], s["h"] = inject(s["t"]), inject(s["h"])
    esame_md, kit_html = inject(esame_md), [[inject(a), inject(b)] for a, b in kit]
    sheet = {n: [[inject(a), inject(b)] for a, b in rows] for n, rows in sheet.items()}

    # dati del portale
    ex, briefs, tabs = {}, {}, {}
    for c in range(1, 11):
        d = json.loads((DIST / "data" / f"c{c:02d}.json").read_text(encoding="utf-8"))
        for e in d["x"]:
            ex[e["id"]] = e
            tabs[e["id"]] = d["m"]
        for sec, v in (d.get("p") or {}).items():
            briefs[sec] = (v["b"], d["m"])
    teoria = json.loads((DIST / "data" / "teoria.json").read_text(encoding="utf-8"))
    pg = lambda obj, table: T.portal(obj, table, sprite)  # noqa: E731

    stat, ndays, giorni = analisi_def.sezioni()
    chstat = analisi_def.capitoli(stat, ndays, giorni)
    real = {q["id"] for q in analisi.load()}

    # quante volte un enunciato di teoria serve in un quesito reale
    th_use = {}
    for e in ex.values():
        if e["id"] in real:
            for k in e["th"]:
                th_use[k] = th_use.get(k, 0) + 1
    th_sec = {}
    for k, v in teoria["x"].items():
        th_sec.setdefault(v["s"], []).append(k)

    sections, case_of, order = {}, {}, []
    for c in chapters:
        for s in c["secs"]:
            n = s["n"]
            cases = []
            for g in pt[n]["c"]:
                e, m = ex[g[0]], tabs[g[0]]
                sd = e["sd"]
                case = pg({"i": e["id"], "k": e["k"], "t": sd["t"], "l": sd["l"], "w": sd["q"], "q": e["q"],
                           "o": e.get("o") or [], "a": e["a"], "idea": e.get("idea", ""), "st": e["st"], "n": sd["n"],
                           "res": e["res"], "r": sd["r"], "trap": e.get("trap", "")}, m)
                case.update({"s": n, "th": e["th"], "src": e["src"], "ti": g[1:], "tw": [ex[t]["src"] for t in g[1:]]})
                assert len(sd["n"]) <= len(e["st"]), e["id"]
                cases.append(case)
                for i in g:
                    case_of[i] = e["id"]
            b, m = briefs[n]
            r = stat.get(n)
            sections[n] = {
                "n": n, "ch": c["n"], "t": s["t"], "h": s["h"], "b": pg(b, m),
                "k": sorted(th_sec.get(n, []), key=lambda k: -th_use.get(k, 0)),
                "x": ({"n": r["n"], "vf": r["vf"], "mc": r["mc"], "p": r["prove"], "u": r["ultima"], "per": r["per"]}
                      if r else None),
                "pr": analisi_def.priorita(r, ndays), "c": cases, "use": [],
            }
            order.append(n)
    # «dove serve»: i casi di altre sezioni che usano gli enunciati di questa (id del caso, i primi per quesiti gemelli)
    for n, s in sections.items():
        keys = set(th_sec.get(n, []))
        s["use"] = [c["i"] for m, o in sections.items() if m != n for c in o["c"] if keys & set(c["th"])]

    th = {}
    for k in {k for s in sections.values() for c in s["c"] for k in c["th"]} | {k for s in sections.values() for k in s["k"]}:
        t = teoria["x"][k]
        th[k] = pg({"n": t["n"], "s": t["s"], "h": t["h"]}, teoria["m"])
        th[k]["u"] = th_use.get(k, 0)

    # domande di teoria aperte (le 34 del portale)
    opens = []
    for c in range(1, 11):
        d = json.loads((DIST / "data" / f"c{c:02d}.json").read_text(encoding="utf-8"))
        for e in d["x"]:
            if e["k"] == "open":
                opens.append(pg({"i": e["id"], "ch": e["ch"], "s": e["sec"], "t": e["t"], "q": e["q"], "a": e["a"],
                                 "kc": e["kc"]}, d["m"]))
    opens.sort(key=lambda o: (o["ch"], secnum(o["s"]), o["i"]))

    # fogli reali per la copertura: ogni quesito rimanda al suo caso
    a = analisi.compute()
    sheets = [{"id": s["id"], "l": s["l"], "q": [[k, case_of[i], i] for k, _, i in s["q"]]} for s in a["sheets"]]
    assert all(i in case_of for s in a["sheets"] for _, _, i in s["q"])

    esame = {"days": ndays, "ch": {str(c): v for c, v in chstat.items()}, "answers": a["answers"],
             "map16": analisi_def.mappa16()}
    data = {
        "chapters": [{"n": c["n"], "t": c["title"], "short": c["short"], "lead": c["lead"], "w": c["weight"],
                      "intro": c["intro"], "secs": [s["n"] for s in c["secs"]]} for c in chapters],
        "sec": sections, "order": order, "th": th, "open": opens, "sheet": {str(n): r for n, r in sheet.items()},
        "kit": kit_html, "esame": esame, "esameHtml": esame_md, "sheets": sheets,
        "fm": T.items, "tok": tok,
    }
    blob = json.dumps(data, ensure_ascii=True, separators=(",", ":")).replace("<", "\\u003c")

    paths = "".join(f'<path id="{k}" d="{v}"/>' for k, v in sorted(T.paths.items()))
    glyphs = ('<svg id="mj-glyphs" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false" '
              'style="position:absolute;width:0;height:0;overflow:hidden"><defs>' + paths + "</defs></svg>")
    page = (HERE / "page.html").read_text(encoding="utf-8")
    css = (ROOT / "guida" / "style.css").read_text(encoding="utf-8") + "\n" + (HERE / "style.css").read_text(encoding="utf-8")
    js = (HERE / "app.js").read_text(encoding="utf-8")
    assert "/*@DATA@*/" in js and "</script" not in js.lower()
    js = js.replace("/*@DATA@*/null", blob)
    page = page.replace("<!--@GLYPHS@-->", glyphs)
    page = G.html_ascii(page).replace("/*@CSS@*/", G.css_ascii(css)).replace("/*@JS@*/", G.js_ascii(js))
    if not page.isascii():
        sys.exit("l'uscita non e' ASCII")
    dist = HERE / "dist"
    dist.mkdir(exist_ok=True)
    (dist / "manuale.html").write_text(page)
    full = ('<!doctype html>\n<html lang="it">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n</head>\n<body>\n'
            + page + "\n</body>\n</html>\n")
    (dist / "index.html").write_text(full)
    ncase = sum(len(s["c"]) for s in sections.values())
    print(f"manuale/dist: {len(page) // 1024} KB, {len(sections)} sezioni, {ncase} casi, {len(T.items)} formule, "
          f"{len(T.paths)} glifi, {len(th)} enunciati, {len(opens)} domande aperte")


if __name__ == "__main__":
    main()
