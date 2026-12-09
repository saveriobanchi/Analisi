"""Casi svolti del portale, incorporati nella pagina del piano.

Per ogni ricetta prende dal portale (esercizi/dist) tutti i casi reali delle sue sezioni: quesito, opzioni,
risposta, passi con il «perché» di ciascuno, risultato, «da ricordare», errore tipico e teoria usata. Le formule
sono già disegnate in SVG: qui si rinumerano in una tabella unica senza doppioni e si tengono solo i glifi usati.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "esercizi" / "dist"
PH = re.compile(r"<!--m(\d+)-->")
TC = re.compile(r'<a class="tc" href="#" data-t="[^"]+">(.*?)</a>')
GLYPH = re.compile(r"\[(mj[0-9a-z]+)['\]]")


class Formulas:
    """Tabella di formule condivisa: ogni formula compare una volta sola."""

    def __init__(self):
        self.items, self.index = [], {}

    def put(self, entry):
        k = json.dumps(entry, ensure_ascii=False)
        if k not in self.index:
            self.index[k] = len(self.items)
            self.items.append(entry)
        return self.index[k]

    def remap(self, obj, table):
        if isinstance(obj, str):
            s = PH.sub(lambda m: f"<!--m{self.put(table[int(m.group(1))])}-->", obj)
            s = TC.sub(r'<span class="tc">\1</span>', s)  # nel piano la teoria citata non è un collegamento
            assert "<a " not in s, s[:120]
            return s
        if isinstance(obj, list):
            return [self.remap(v, table) for v in obj]
        if isinstance(obj, dict):
            return {k: self.remap(v, table) for k, v in obj.items()}
        return obj


def _portal():
    html = (DIST / "esercizi.html").read_text(encoding="utf-8")
    dec = json.JSONDecoder()

    def grab(key):
        return dec.raw_decode(html[html.index(f'"{key}":') + len(key) + 3:])[0]

    sprite = dict(re.findall(r'<path id="(mj[0-9a-z]+)" d="([^"]*)"/>', html))
    return grab("tok"), grab("st"), grab("pt"), sprite


def assemble(recipes_secs):
    """recipes_secs: {id ricetta: [sezioni]} -> (sezioni per ricetta, formule, teoria, token, sprite SVG)."""
    tok, names, pt, sprite = _portal()
    ex, briefs, tabs = {}, {}, {}
    for c in range(1, 11):
        d = json.loads((DIST / "data" / f"c{c:02d}.json").read_text(encoding="utf-8"))
        for e in d["x"]:
            ex[e["id"]] = e
            tabs[e["id"]] = d["m"]
        for sec, v in (d.get("p") or {}).items():
            briefs[sec] = (v["b"], d["m"])
    teoria = json.loads((DIST / "data" / "teoria.json").read_text(encoding="utf-8"))

    F = Formulas()
    th_used, out = {}, {}
    for rid, secs in recipes_secs.items():
        rows = []
        for sec in secs:
            cases = []
            for g in pt[sec]["c"]:
                e, m = ex[g[0]], tabs[g[0]]
                sd = e["sd"]
                case = {
                    "i": e["id"], "k": e["k"], "t": sd["t"], "l": sd["l"], "w": sd["q"], "q": e["q"],
                    "o": e.get("o") or [], "a": e["a"], "idea": e.get("idea", ""), "st": e["st"], "n": sd["n"],
                    "res": e["res"], "r": sd["r"], "trap": e.get("trap", ""), "th": e["th"], "src": e["src"],
                    "ti": g[1:], "tw": [ex[t]["src"] for t in g[1:]],
                }
                assert len(case["n"]) <= len(case["st"]), e["id"]
                for k in e["th"]:
                    th_used[k] = 1
                cases.append(F.remap(case, m))
            b, m = briefs[sec]
            rows.append({"s": sec, "n": names[sec], "b": F.remap(b, m), "c": cases})
        out[rid] = rows
    th = {}
    for k in th_used:
        t = teoria["x"][k]
        th[k] = F.remap({"n": t["n"], "s": t["s"], "h": t["h"]}, teoria["m"])
    used = set()
    for entry in F.items:
        used.update(GLYPH.findall(entry[-1]))
    missing = used - set(sprite)
    assert not missing, sorted(missing)[:5]
    paths = "".join(f'<path id="{k}" d="{sprite[k]}"/>' for k in sorted(used))
    svg = ('<svg id="mj-glyphs" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false" '
           'style="position:absolute;width:0;height:0;overflow:hidden"><defs>' + paths + "</defs></svg>")
    return out, F.items, th, tok, svg
