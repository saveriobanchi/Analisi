#!/usr/bin/env python3
"""Capitoli 9 e 10: equazioni differenziali e serie, studiati a fondo.

Una pagina per ognuna delle dieci sezioni (9.1-9.5, 10.1-10.5) con cinque tappe: teoria approfondita, enunciati da saper dire,
Vero/Falso per concetti, multiple per metodi con guide passo per passo, domanda di teoria. In piu': strumenti interattivi,
la pagina «Esame» con le frequenze vere, una simulazione fatta solo con quesiti di questi due capitoli, ripasso a intervalli.

Riusa il motore di allenamento/build.py (formule gia' disegnate, lettura dei file di contenuto) e filtra sui capitoli 9 e 10.
Legge allenamento/content (concetti, metodi, guide, derivazioni) e capitoli910/content (il resto). Uscita: capitoli910/dist, tutto ASCII.
"""
import importlib.util
import json
import re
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


A = _load("allenamento_build", ROOT / "allenamento" / "build.py")
G, analisi, DIST = A.G, A.analisi, A.DIST
A.FIELDS.update({
    "sezione": {"serve", "sapere", "approfondimento", "errori", "esame"},
    "pagina": {"t", "testo"},
    "nodo": {"d", "o"},
    "rif": {"t", "testo"},
    "nvf": {"sec", "t", "q", "a", "perche"},
})
A.TOP |= {"sezione", "pagina", "nodo", "rif", "nvf"}
secnum = A.secnum
inch = lambda sec: sec.split(".")[0] in ("9", "10")  # noqa: E731
ANCHOR = re.compile(r'<a href="#[^"]*">(.*?)</a>', re.S)


def main():
    tok, sprite = A.portal_boot()
    ctx = G.Ctx()
    md = lambda s: G.blocks(s.split("\n"), ctx)  # noqa: E731
    il = lambda s: G.inline(s, ctx)  # noqa: E731
    chapters, sectitle = A.load_titles(ctx)
    SECS = sorted([s for s in sectitle if inch(s)], key=secnum)
    assert len(SECS) == 10, SECS

    # ---- quesiti del portale (capitoli 9 e 10) e teoria citabile
    ex, tabs = {}, {}
    for c in (9, 10):
        d = json.loads((DIST / "data" / f"c{c:02d}.json").read_text(encoding="utf-8"))
        for e in d["x"]:
            ex[e["id"]] = e
            tabs[e["id"]] = d["m"]
    teoria = json.loads((DIST / "data" / "teoria.json").read_text(encoding="utf-8"))
    real = [q for q in analisi.load() if inch(q["sec"])]
    real_ids = {q["id"] for q in real}
    rvf = sorted(q["id"] for q in real if q["k"] == "vf")
    rmc = sorted(q["id"] for q in real if q["k"] == "mc")
    assert all(q["k"] in ("vf", "mc") for q in real)
    sec2r, recipes = analisi.SEC2R, analisi.RECIPES
    method_of = lambda i: recipes[sec2r[ex[i]["sec"]]][0]  # noqa: E731

    # ---- quesiti Vero/Falso scritti per questa pagina (dove i fogli non ne hanno)
    own = set()
    for b in A.parse(sorted((HERE / "content").glob("nuovi-*.txt"))):
        if b["@"] != "nvf":
            continue
        A.need(b, "sec", "t", "q", "a", "perche")
        assert b["f"]["a"] in ("V", "F") and b["id"] not in ex, b["id"]
        ex[b["id"]] = {"id": b["id"], "k": "vf", "t": b["f"]["t"], "src": "", "sec": b["f"]["sec"], "a": b["f"]["a"],
                       "q": md(b["f"]["q"]), "idea": "", "st": [md(b["f"]["perche"])], "res": md(("Vero. " if b["f"]["a"] == "V" else "Falso. ") + b["f"]["perche"].split("\n")[0]),
                       "trap": "", "th": []}
        own.add(b["id"])

    # ---- concetti Vero/Falso
    cfiles = sorted((ROOT / "allenamento" / "content").glob("concetti-*.txt")) + sorted((HERE / "content").glob("concetti-*.txt"))
    cons = [b for b in A.parse(cfiles) if b["@"] == "concetto" and inch(b["f"]["sec"])]
    concepts, seen = [], {}
    for b in cons:
        A.need(b, "sec", "titolo", "chiave", "come")
        rules = []
        for r in b["sub"]:
            A.need(r, "v", "perche", "q")
            ids = [i for i in r["f"]["q"].split() if i != "-"]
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
    concepts.sort(key=lambda c: (secnum(c["sec"]), c["id"]))
    allextra = [i for c in concepts for i in c["extra"]]
    assert len(allextra) == len(set(allextra)), "un V/F nuovo e' in due concetti"
    assert own <= set(allextra), f"V/F scritti ma non usati: {sorted(own - set(allextra))}"
    cid_of = {}
    for c in concepts:
        for ri, r in enumerate(c["rules"]):
            for i in r["q"]:
                cid_of[i] = [c["id"], ri]
        for i in c["extra"]:
            cid_of[i] = [c["id"], -1]
    assert len({c["id"] for c in concepts}) == len(concepts)

    # ---- metodi e guide
    methods = [m for m in A.parse([ROOT / "allenamento" / "content" / "metodi.txt"])
               if all(inch(s) for s in next(r for r in recipes if r[0] == m["id"])[2])]
    assert [m["id"] for m in methods] and {m["id"] for m in methods} == {"primo", "somiglianza", "potenze", "numeriche"}, [m["id"] for m in methods]
    gfiles = sorted((ROOT / "allenamento" / "content").glob("guide-*.txt")) + sorted((HERE / "content").glob("guide-*.txt"))
    ders_src = {b["id"]: b for b in A.parse(sorted((ROOT / "allenamento" / "content").glob("derivazioni-*.txt")) + sorted((HERE / "content").glob("derivazioni-*.txt")))}
    guides, used_der = {}, set()
    for b in A.parse(gfiles):
        gid = b["id"]
        if b["@"] != "guida" or gid not in ex or not inch(ex[gid]["sec"]):
            continue
        assert gid not in guides, f"guida doppia {gid}"
        A.need(b, "metodo", "titolo", "riconosci")
        assert gid in real_ids and ex[gid]["k"] == "mc", f"guida {gid}: non e' una multipla reale"
        assert b["f"]["metodo"] == method_of(gid), f"guida {gid}: metodo {b['f']['metodo']} ma il quesito e' di {method_of(gid)}"
        steps = []
        for s in [x for x in b["sub"] if x["@"] == "passo"]:
            A.need(s, "t", "fa", "conto", "perche")
            o = s["f"].get("origine", "").strip()
            assert not o or o in ders_src, f"guida {gid}: origine {o} senza derivazione"
            if o:
                used_der.add(o)
            steps.append({"t": il(s["f"]["t"]), "fa": md(s["f"]["fa"]), "conto": md(s["f"]["conto"]), "w": md(s["f"]["perche"]), "o": o})
        assert len(steps) >= 3, gid
        opz = [x for x in b["sub"] if x["@"] == "opzioni"]
        rc = [x for x in b["sub"] if x["@"] == "ricorda"]
        assert len(opz) == 1 and len(rc) == 1, gid
        n = len(ex[gid]["o"])
        keys = sorted(opz[0]["f"])
        assert keys == [str(k) for k in range(1, n + 1)], f"guida {gid}: opzioni {keys}, il quesito ne ha {n}"
        right = [k for k in keys if opz[0]["f"][k].startswith("Giusta")]
        assert right == [str(ex[gid]["a"])], f"guida {gid}: giusta {right}, la chiave dice {ex[gid]['a']}"
        guides[gid] = {"id": gid, "m": b["f"]["metodo"], "sec": ex[gid]["sec"], "t": il(b["f"]["titolo"]), "r": md(b["f"]["riconosci"]), "s": steps,
                       "o": [md(re.sub(r"^Giusta[.:]?\s*", "", opz[0]["f"][k])) if k in right else md(opz[0]["f"][k]) for k in keys],
                       "k": md(rc[0]["f"]["body"])}
    ders = {}
    for k in sorted(used_der):
        b = ders_src[k]
        A.need(b, "t", "testo")
        ders[k] = {"t": il(b["f"]["t"]), "h": md(b["f"]["testo"])}
    # le guide stanno nella sezione del loro quesito: ordine di studio = ordine di sezione
    gorder = sorted(guides, key=lambda g: (secnum(guides[g]["sec"]), g))
    guides = {g: guides[g] for g in gorder}

    # ---- frequenze (appelli veri in cui compare ogni sezione) e fogli
    a = analisi.compute()
    ndays = a["days"] if isinstance(a["days"], int) else len(a["days"])
    rec = {r["id"]: r for r in a["recipes"]}
    meths = []
    for b in methods:
        A.need(b, "nome", "sezioni", "quando", "idea", "passi", "trappole")
        mid = b["id"]
        gl = [g for g, v in guides.items() if v["m"] == mid]
        r = next(r for r in recipes if r[0] == mid)
        secs = set(b["f"]["sezioni"].split())
        assert secs <= set(r[2]), f"metodo {mid}: sezioni fuori dalla ricetta"
        assert {ex[i]["sec"] for i in rmc if method_of(i) == mid} <= secs, f"metodo {mid}: sezioni dei quesiti non elencate"
        meths.append({"id": mid, "t": il(b["f"]["nome"]), "secs": b["f"]["sezioni"].split(), "when": md(b["f"]["quando"]), "idea": md(b["f"]["idea"]),
                      "steps": md(b["f"]["passi"]), "trap": md(b["f"]["trappole"]), "g": sorted(gl, key=lambda g: (secnum(guides[g]["sec"]), g)),
                      "q": [i for i in rmc if method_of(i) == mid], "app": rec[mid]["app"], "per": rec[mid]["per"]})
    rules = json.loads((ROOT / "esercizi" / "content" / "prove.json").read_text(encoding="utf-8"))
    sheets = []
    for s in a["sheets"]:
        q = [[k, i] for k, _, i in s["q"] if i in real_ids]
        for k, i in q:
            assert i in ex and ex[i]["k"] == k, (s["id"], i)
        sheets.append({"id": s["id"], "l": s["l"], "era": s["era"], "q": q, "n": len(s["q"])})
    stat = {}
    for sec in SECS:
        qs = [q for q in real if q["sec"] == sec]
        stat[sec] = {"app": len({q["id"][1:7] for q in qs}), "vf": sum(q["k"] == "vf" for q in qs), "mc": sum(q["k"] == "mc" for q in qs)}
    tot_days = len({q["id"][1:7] for q in real})

    # ---- sezioni: teoria del manuale + approfondimenti scritti per questa pagina
    sez_src = {b["id"]: b for b in A.parse(sorted((HERE / "content").glob("sezioni-*.txt"))) if b["@"] == "sezione"}
    assert set(sez_src) == set(SECS), f"sezioni.txt: mancano {sorted(set(SECS) - set(sez_src))}"
    theory = {}
    for p in sorted((ROOT / "guida" / "content").glob("[0-9][0-9]-*.md")):
        txt = p.read_text(encoding="utf-8")
        m = re.match(r"^---\n([\s\S]+?)\n---\n", txt)
        parts = re.split(r"^##\s+(\d+\.\d+)\s+.+$", txt[m.end():], flags=re.M)
        for k in range(1, len(parts), 2):
            if inch(parts[k]):
                theory[parts[k]] = ANCHOR.sub(r"\1", md(parts[k + 1].strip("\n")))
    opens = {i: e for i, e in ex.items() if e["k"] == "open"}
    secs = []
    for sec in SECS:
        b = sez_src[sec]
        A.need(b, "serve", "sapere", "approfondimento", "errori")
        ths = [k for k, t in teoria["x"].items() if t["s"] == sec]
        op = [i for i, e in opens.items() if e["sec"] == sec]
        assert len(op) <= 1, (sec, op)
        secs.append({"n": sec, "ch": int(sec.split(".")[0]), "t": sectitle[sec], "serve": md(b["f"]["serve"]), "sap": md(b["f"]["sapere"]),
                     "deep": md(b["f"]["approfondimento"]), "err": md(b["f"]["errori"]), "esame": md(b["f"]["esame"]) if b["f"].get("esame") else "",
                     "theory": theory[sec], "ths": ths, "open": op[0] if op else "", "st": stat[sec]})
    assert sum(1 for s in secs if s["open"]) == 7, [s["n"] for s in secs if s["open"]]

    # ---- strumenti e pagine
    tree = {}
    for b in A.parse(sorted((HERE / "content").glob("strumenti-*.txt"))):
        if b["@"] == "nodo":
            A.need(b, "d")
            opts = []
            for line in b["f"].get("o", "").split("\n"):
                if line.strip():
                    t, to = line.rsplit("==>", 1)
                    opts.append({"t": il(t.strip()), "to": to.strip()})
            tree[b["id"]] = {"d": md(b["f"]["d"]), "o": opts}
    for k, n in tree.items():
        for o in n["o"]:
            assert o["to"] in tree, f"nodo {k}: salto a {o['to']} che non esiste"
    refs, pages = [], {}
    for b in A.parse(sorted((HERE / "content").glob("riferimenti-*.txt")) + sorted((HERE / "content").glob("pagine-*.txt"))):
        if b["@"] == "rif":
            A.need(b, "t", "testo")
            refs.append({"id": b["id"], "t": il(b["f"]["t"]), "h": md(b["f"]["testo"])})
        elif b["@"] == "pagina":
            A.need(b, "t", "testo")
            pages[b["id"]] = {"t": il(b["f"]["t"]), "h": md(b["f"]["testo"])}

    # ---- formule dei contenuti
    gd = A.render_keys(ctx.keys)
    assert gd["tokens"] == tok, "i token di math.js sono cambiati tra portale e capitoli910"
    T = A.Table()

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

    # ---- quesiti inclusi: tutti i veri dei capitoli 9-10, i nuovi (V/F dei concetti, tutte le multiple generate) e le domande di teoria
    newmc = sorted(i for i, e in ex.items() if e["k"] == "mc" and i not in real_ids)
    include = list(rvf) + list(rmc) + sorted(set(allextra)) + newmc + sorted(opens)
    exo, th_keys = {}, set()
    for i in include:
        e = ex[i]
        sd = e.get("sd") or {}
        o = {"k": e["k"], "t": e["t"], "src": e.get("src", ""), "q": e["q"], "a": e["a"], "idea": e.get("idea", ""), "st": e.get("st", []),
             "res": e.get("res", ""), "trap": e.get("trap", ""), "th": e.get("th", []), "sec": e["sec"]}
        if e["k"] == "mc":
            o["o"] = e["o"]
        if e["k"] == "open":
            o["kc"] = e.get("kc", [])
        if sd:
            assert len(sd["n"]) <= len(e["st"]), i
            o["n"], o["r"] = sd["n"], sd["r"]
        exo[i] = inject(o) if i in own else T.portal(o, tabs[i], sprite)
        th_keys.update(e.get("th", []))
    th_keys |= {k for k, t in teoria["x"].items() if inch(t["s"])}
    th = {}
    for k in sorted(th_keys):
        t = teoria["x"][k]
        th[k] = T.portal({"n": t["n"], "s": t["s"], "h": t["h"]}, teoria["m"], sprite)
    mof = {i: method_of(i) for i in rmc + newmc}

    data = {
        "secs": inject(secs), "concepts": inject(concepts), "methods": inject(meths), "guides": inject(guides), "der": inject(ders),
        "ex": exo, "th": th, "cid": cid_of, "mof": mof, "sheets": sheets, "rules": {k: {"modi": v["modi"], "righe": v["righe"]} for k, v in rules["regole"].items()},
        "svolg": rules["svolg"], "days": tot_days, "alldays": ndays, "fm": T.items, "tok": tok, "chap": inject(chapters), "sect": inject(sectitle),
        "tree": inject(tree), "refs": inject(refs), "pages": inject(pages), "nsheets": len(sheets),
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
    (dist / "capitoli910.html").write_text(page)
    full = ('<!doctype html>\n<html lang="it">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n</head>\n<body>\n' + page + "\n</body>\n</html>\n")
    (dist / "index.html").write_text(full)
    nsteps = sum(len(g["s"]) for g in guides.values())
    print(f"capitoli910/dist: {len(page) // 1024} KB, {len(secs)} sezioni, {len(concepts)} concetti ({sum(len(c['rules']) for c in concepts)} regole), "
          f"{len(guides)} guide ({nsteps} passi), {len(ders)} derivazioni, {len(exo)} quesiti ({len(rvf)} V/F e {len(rmc)} multiple vere), "
          f"{len(T.items)} formule, {len(T.paths)} glifi, {len(th)} enunciati, {len(tree)} nodi, {len(refs)} riferimenti")


if __name__ == "__main__":
    main()
