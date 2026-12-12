#!/usr/bin/env python3
"""Allenamento: il portale per passare lo scritto di Analisi 2.

Due piste, una per ogni tipo di domanda dello scritto:
  - Vero/Falso: 36 «concetti» (cosa si chiede davvero), ognuno con le regole vere, la trappola falsa e il perche';
    ogni quesito reale (186) sta in una sola regola; i quesiti nuovi (176) servono solo per allenarsi di piu'.
  - Risposta multipla: 20 metodi, 32 esempi svolti fino in fondo (ogni passo ha il suo perche' e la sua origine),
    poi tutte le altre multiple vere (231 in tutto) da fare «a te».
In piu': simulazione dello scritto con i punteggi veri, ripasso a intervalli, stima onesta del punteggio.

Legge allenamento/content/*.txt e i dati gia' pronti di esercizi/dist (formule gia' disegnate), strategia/analisi.py
(frequenze, fogli, regole). Uscita: allenamento/dist/allenamento.html e index.html, tutto ASCII.
"""
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "strategia"))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


G = _load("guida_build", ROOT / "guida" / "build.py")
import analisi  # noqa: E402

DIST = ROOT / "esercizi" / "dist"
REF = re.compile(r"\[(mj[0-9a-z]+)(?=['\]])")
PH = re.compile(r"<!--m(\d+)-->")
TC = re.compile(r'<a class="tc" href="#" data-t="([^"]+)">(.*?)</a>')
secnum = lambda s: tuple(int(x) for x in s.split("."))  # noqa: E731


# ------------------------------------------------------------------ formule
class Table:
    """Una sola tabella di formule per tutta la pagina; i glifi sono uniti per contenuto."""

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
        """Rinumera le formule di un oggetto del portale; la teoria citata diventa un bottone."""
        if isinstance(obj, str):
            s = PH.sub(lambda m: f"<!--m{self.put(table[int(m.group(1))], glyphs)}-->", obj)
            return TC.sub(r'<button type="button" class="tc" data-t="\1">\2</button>', s)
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


def portal_boot():
    html = (DIST / "esercizi.html").read_text(encoding="utf-8")
    dec = json.JSONDecoder()
    grab = lambda k: dec.raw_decode(html[html.index(f'"{k}":') + len(k) + 3:])[0]  # noqa: E731
    sprite = dict(re.findall(r'<path id="(mj[0-9a-z]+)" d="([^"]*)"/>', html))
    return grab("tok"), sprite


# ------------------------------------------------------------------ lettura dei file di contenuto
# per ogni tipo di blocco: i campi ammessi (un campo continua sulle righe seguenti finche' non ne inizia un altro)
FIELDS = {
    "concetto": {"sec", "titolo", "chiave", "come", "extra"},
    "regola": {"v", "f", "perche", "q"},
    "guida": {"metodo", "titolo", "riconosci"},
    "passo": {"t", "fa", "conto", "perche", "origine"},
    "opzioni": {"1", "2", "3", "4", "5"},
    "ricorda": None,           # tutto il corpo e' testo libero
    "metodo": {"nome", "sezioni", "quando", "idea", "passi", "trappole", "guide"},
    "der": {"t", "testo"},
}
TOP = {"concetto", "guida", "metodo", "der"}


def parse(paths):
    out, top, cur, field = [], None, None, None
    for p in paths:
        for ln, line in enumerate(p.read_text(encoding="utf-8").split("\n"), 1):
            m = re.match(r"^@(\w+)\s*(.*)$", line)
            if m:
                kind = m.group(1)
                if kind not in FIELDS:
                    sys.exit(f"{p.name}:{ln}: blocco sconosciuto @{kind}")
                cur = {"@": kind, "id": m.group(2).strip(), "f": {}, "sub": []}
                if kind in TOP:
                    top = cur
                    out.append(cur)
                else:
                    if top is None:
                        sys.exit(f"{p.name}:{ln}: @{kind} senza blocco principale")
                    top["sub"].append(cur)
                field = "body" if FIELDS[kind] is None else None
                if field:
                    cur["f"]["body"] = []
                continue
            if cur is None:
                if line.strip():
                    sys.exit(f"{p.name}:{ln}: testo fuori da un blocco")
                continue
            allowed = FIELDS[cur["@"]]
            if allowed is not None:
                k = re.match(r"^([a-z0-9]+):\s?(.*)$", line)
                if k and k.group(1) in allowed:
                    field = k.group(1)
                    if field in cur["f"]:
                        sys.exit(f"{p.name}:{ln}: campo {field} ripetuto in {cur['@']} {cur['id']}")
                    cur["f"][field] = [k.group(2)]
                    continue
                if field is None:
                    if line.strip():
                        sys.exit(f"{p.name}:{ln}: riga fuori da un campo in {cur['@']} {cur['id']}: {line[:60]}")
                    continue
            cur["f"][field].append(line)
    for b in out:
        for c in [b] + b["sub"]:
            c["f"] = {k: "\n".join(v).strip("\n").strip() for k, v in c["f"].items()}
            for k, v in c["f"].items():
                assert v or k in ("extra",), f"campo vuoto {k} in {c['@']} {c['id']}"
    return out


def need(block, *keys):
    for k in keys:
        assert block["f"].get(k), f"{block['@']} {block['id']}: manca il campo {k}"


# ------------------------------------------------------------------ titoli di capitoli e sezioni
def load_titles(ctx):
    chap, sec = [], {}
    for p in sorted((ROOT / "guida" / "content").glob("[0-9][0-9]-*.md")):
        txt = p.read_text(encoding="utf-8")
        m = re.match(r"^---\n([\s\S]+?)\n---\n", txt)
        meta = dict(re.findall(r"^(\w+):\s*(.*)$", m.group(1), re.M))
        chap.append({"n": int(meta["n"]), "t": G.inline(meta["short"], ctx)})
        for h in re.finditer(r"^##\s+(\d+\.\d+)\s+(.+)$", txt[m.end():], re.M):
            sec[h.group(1)] = G.inline(h.group(2).strip(), ctx)
    return sorted(chap, key=lambda c: c["n"]), sec


def main():
    tok, sprite = portal_boot()
    ctx = G.Ctx()
    md = lambda s: G.blocks(s.split("\n"), ctx)  # noqa: E731
    il = lambda s: G.inline(s, ctx)  # noqa: E731
    chapters, sectitle = load_titles(ctx)

    # ---- quesiti del portale (reali e nuovi) con le loro tabelle di formule
    ex, tabs = {}, {}
    for c in range(1, 11):
        d = json.loads((DIST / "data" / f"c{c:02d}.json").read_text(encoding="utf-8"))
        for e in d["x"]:
            ex[e["id"]] = e
            tabs[e["id"]] = d["m"]
    teoria = json.loads((DIST / "data" / "teoria.json").read_text(encoding="utf-8"))
    real = analisi.load()
    real_ids = {q["id"] for q in real}
    rvf = sorted(q["id"] for q in real if q["k"] == "vf")
    rmc = sorted(q["id"] for q in real if q["k"] == "mc")
    assert len(rvf) == 186 and len(rmc) == 231, (len(rvf), len(rmc))
    assert all(q["k"] in ("vf", "mc") for q in real)
    sec2r = analisi.SEC2R
    recipes = analisi.RECIPES
    method_of = lambda i: recipes[sec2r[ex[i]["sec"]]][0]  # noqa: E731

    # ---- concetti Vero/Falso
    cons = parse(sorted((HERE / "content").glob("concetti-*.txt")))
    concepts, seen = [], {}
    for b in cons:
        need(b, "sec", "titolo", "chiave", "come")
        rules = []
        for r in b["sub"]:
            need(r, "v", "perche", "q")
            ids = r["f"]["q"].split()
            for i in ids:
                assert i in ex and ex[i]["k"] == "vf" and i in real_ids, f"{b['id']}/{r['id']}: {i} non e' un V/F reale"
                assert i not in seen, f"{i} e' in due regole: {seen.get(i)} e {b['id']}/{r['id']}"
                seen[i] = f"{b['id']}/{r['id']}"
            rules.append({"x": r["id"], "v": md(r["f"]["v"]), "f": md(r["f"]["f"]) if r["f"].get("f") else "",
                          "w": md(r["f"]["perche"]), "q": ids})
        extra = b["f"].get("extra", "").split()
        for i in extra:
            assert i in ex and ex[i]["k"] == "vf" and i not in real_ids, f"{b['id']}: extra {i} non valido"
        assert rules, b["id"]
        sec = b["f"]["sec"]
        concepts.append({"id": b["id"], "sec": sec, "ch": int(sec.split(".")[0]), "t": il(b["f"]["titolo"]),
                         "key": md(b["f"]["chiave"]), "how": md(b["f"]["come"]), "rules": rules, "extra": extra})
    assert set(seen) == set(rvf), f"V/F reali non coperti: {sorted(set(rvf) - set(seen))}"
    allextra = [i for c in concepts for i in c["extra"]]
    assert len(allextra) == len(set(allextra)), "un V/F nuovo e' in due concetti"
    cid_of = {}
    for c in concepts:
        for ri, r in enumerate(c["rules"]):
            for i in r["q"]:
                cid_of[i] = [c["id"], ri]
        for i in c["extra"]:
            cid_of[i] = [c["id"], -1]
    assert len({c["id"] for c in concepts}) == len(concepts)

    # ---- derivazioni
    ders = {}
    for b in parse(sorted((HERE / "content").glob("derivazioni-*.txt"))):
        need(b, "t", "testo")
        assert b["id"] not in ders, f"derivazione doppia {b['id']}"
        ders[b["id"]] = {"t": il(b["f"]["t"]), "h": md(b["f"]["testo"])}

    # ---- metodi e guide
    methods = parse([HERE / "content" / "metodi.txt"])
    mids = [m["id"] for m in methods]
    assert mids == [r[0] for r in recipes] or set(mids) == {r[0] for r in recipes}, "i metodi non sono le 20 ricette"
    guides, glist = {}, parse(sorted((HERE / "content").glob("guide-*.txt")))
    for b in glist:
        gid = b["id"]
        need(b, "metodo", "titolo", "riconosci")
        assert gid in real_ids and ex[gid]["k"] == "mc", f"guida {gid}: non e' una multipla reale"
        assert b["f"]["metodo"] == method_of(gid), f"guida {gid}: metodo {b['f']['metodo']} ma il quesito e' di {method_of(gid)}"
        steps = []
        for s in [x for x in b["sub"] if x["@"] == "passo"]:
            need(s, "t", "fa", "conto", "perche")
            o = s["f"].get("origine", "").strip()
            assert not o or o in ders, f"guida {gid}: origine {o} senza derivazione"
            steps.append({"t": il(s["f"]["t"]), "fa": md(s["f"]["fa"]), "conto": md(s["f"]["conto"]),
                          "w": md(s["f"]["perche"]), "o": o})
        assert len(steps) >= 3, gid
        opz = [x for x in b["sub"] if x["@"] == "opzioni"]
        rc = [x for x in b["sub"] if x["@"] == "ricorda"]
        assert len(opz) == 1 and len(rc) == 1, gid
        n = len(ex[gid]["o"])
        keys = sorted(opz[0]["f"])
        assert keys == [str(k) for k in range(1, n + 1)], f"guida {gid}: opzioni {keys}, il quesito ne ha {n}"
        right = [k for k in keys if opz[0]["f"][k].startswith("Giusta")]
        assert right == [str(ex[gid]["a"])], f"guida {gid}: giusta {right}, la chiave dice {ex[gid]['a']}"
        guides[gid] = {"id": gid, "m": b["f"]["metodo"], "t": il(b["f"]["titolo"]), "r": md(b["f"]["riconosci"]),
                       "s": steps, "o": [md(re.sub(r"^Giusta[.:]?\s*", "", opz[0]["f"][k])) if k in right else md(opz[0]["f"][k])
                                         for k in keys], "k": md(rc[0]["f"]["body"])}
    meths = []
    for b in methods:
        need(b, "nome", "sezioni", "quando", "idea", "passi", "trappole")
        mid = b["id"]
        gl = b["f"].get("guide", "").split()
        gl = [g for g in gl]
        assert sorted(gl) == sorted(g for g, v in guides.items() if v["m"] == mid), f"metodo {mid}: guide {gl} non coincidono"
        r = next(r for r in recipes if r[0] == mid)
        secs = set(b["f"]["sezioni"].split())
        assert secs <= set(r[2]), f"metodo {mid}: sezioni fuori dalla ricetta"
        assert {ex[i]["sec"] for i in rmc if method_of(i) == mid} <= secs, f"metodo {mid}: sezioni dei quesiti non elencate"
        meths.append({"id": mid, "t": il(b["f"]["nome"]), "secs": b["f"]["sezioni"].split(), "when": md(b["f"]["quando"]),
                      "idea": md(b["f"]["idea"]), "steps": md(b["f"]["passi"]), "trap": md(b["f"]["trappole"]),
                      "g": gl, "q": [i for i in rmc if method_of(i) == mid]})
    assert len(meths) == 20

    # ---- frequenze e fogli
    a = analisi.compute()
    rec = {r["id"]: r for r in a["recipes"]}
    for m in meths:
        m["app"], m["per"] = rec[m["id"]]["app"], rec[m["id"]]["per"]
    rules = json.loads((ROOT / "esercizi" / "content" / "prove.json").read_text(encoding="utf-8"))
    sheets = [{"id": s["id"], "l": s["l"], "era": s["era"], "q": [[k, i] for k, _, i in s["q"]]} for s in a["sheets"]]
    for s in sheets:
        for k, i in s["q"]:
            assert i in ex and ex[i]["k"] == k and i in real_ids, (s["id"], i)
    ndays = a["days"] if isinstance(a["days"], int) else len(a["days"])

    # ---- formule dei contenuti
    gd = render_keys(ctx.keys)
    assert gd["tokens"] == tok, "i token di math.js sono cambiati tra portale e allenamento"
    T = Table()

    def inject(obj):
        if isinstance(obj, str):
            def one(m):
                k = m.group(1)
                sv = gd["items"][k]
                if k.startswith("D:"):
                    e = ["d", sv]
                else:
                    va = re.match(r"^<svg style='vertical-align:([-\d.]+ex)'", sv)
                    e = ["i", va.group(1) if va else "0", sv]
                return f"<!--m{T.put(e, gd['glyphs'])}-->"
            return re.sub(r"\x00M([\s\S]+?)\x00", one, obj)
        if isinstance(obj, list):
            return [inject(v) for v in obj]
        if isinstance(obj, dict):
            return {k: inject(v) for k, v in obj.items()}
        return obj

    # ---- quesiti inclusi nella pagina
    include = list(rvf) + list(rmc) + sorted(set(allextra))
    exo = {}
    th_keys = set()
    for i in include:
        e = ex[i]
        sd = e.get("sd") or {}
        o = {"k": e["k"], "t": e["t"], "src": e.get("src", ""), "q": e["q"], "a": e["a"], "idea": e.get("idea", ""),
             "st": e["st"], "res": e["res"], "trap": e.get("trap", ""), "th": e.get("th", []), "sec": e["sec"]}
        if e["k"] == "mc":
            o["o"] = e["o"]
        if sd:
            assert len(sd["n"]) <= len(e["st"]), i
            o["n"], o["r"] = sd["n"], sd["r"]
        exo[i] = T.portal(o, tabs[i], sprite)
        th_keys.update(e.get("th", []))
    th = {}
    for k in sorted(th_keys):
        t = teoria["x"][k]
        th[k] = T.portal({"n": t["n"], "s": t["s"], "h": t["h"]}, teoria["m"], sprite)

    data = {
        "concepts": inject(concepts), "methods": inject(meths),
        "guides": inject(guides), "der": inject(ders), "ex": exo, "th": th, "cid": cid_of,
        "mof": {i: method_of(i) for i in rmc}, "sheets": sheets,
        "rules": {k: {"modi": v["modi"], "righe": v["righe"]} for k, v in rules["regole"].items()},
        "svolg": rules["svolg"], "days": ndays, "fm": T.items, "tok": tok,
        "chap": inject(chapters), "sect": inject(sectitle),
    }
    blob = json.dumps(data, ensure_ascii=True, separators=(",", ":")).replace("<", "\\u003c")

    paths = "".join(f'<path id="{k}" d="{v}"/>' for k, v in sorted(T.paths.items()))
    glyphs = ('<svg id="mj-glyphs" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false" '
              'style="position:absolute;width:0;height:0;overflow:hidden"><defs>' + paths + "</defs></svg>")
    page = (HERE / "page.html").read_text(encoding="utf-8")
    css = (HERE / "style.css").read_text(encoding="utf-8")
    js = "\n".join(f.read_text(encoding="utf-8") for f in sorted((HERE / "js").glob("[0-9]*.js")))
    assert "/*@DATA@*/" in js and "</script" not in js.lower()
    js = js.replace("/*@DATA@*/null", blob)
    page = page.replace("<!--@GLYPHS@-->", glyphs)
    page = G.html_ascii(page).replace("/*@CSS@*/", G.css_ascii(css)).replace("/*@JS@*/", G.js_ascii(js))
    if not page.isascii():
        sys.exit("l'uscita non e' ASCII")
    if "\x00" in page:
        sys.exit("formule non sostituite")
    dist = HERE / "dist"
    dist.mkdir(exist_ok=True)
    (dist / "allenamento.html").write_text(page)
    full = ('<!doctype html>\n<html lang="it">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n</head>\n<body>\n'
            + page + "\n</body>\n</html>\n")
    (dist / "index.html").write_text(full)
    nsteps = sum(len(g["s"]) for g in guides.values())
    print(f"allenamento/dist: {len(page) // 1024} KB, {len(concepts)} concetti ({sum(len(c['rules']) for c in concepts)} regole), "
          f"{len(guides)} guide ({nsteps} passi), {len(ders)} derivazioni, {len(exo)} quesiti, {len(T.items)} formule, "
          f"{len(T.paths)} glifi, {len(th)} enunciati")


if __name__ == "__main__":
    main()
