#!/usr/bin/env python3
"""Essenziale: il portale con meno cose possibili per portare a casa i punti dello scritto.

Dall'analisi dei 33 fogli veri (19 prove) escono due fatti:
  - le sette multiple di ogni foglio escono dagli stessi sette argomenti (capitoli 2, 3, 5, 7, 8, 9, 10) e in ogni argomento
    un tipo di quesito domina: otto tipi (il «nucleo») coprono piu' di tre quarti delle multiple degli ultimi sei fogli;
  - i Vero/Falso sono piatti: 99 regole per 186 quesiti, nessuna scorciatoia. Per loro serve un giro breve ogni giorno.

Quindi: una scheda per tipo di multipla (come si riconosce, i passi, la trappola, cosa fare se sei bloccato, un quesito vero
svolto passo per passo, da scoprire un passo alla volta), un giro quotidiano da sei Vero/Falso reali, le «frecce» (i controesempi
che tornano), la pagina dell'esame e un piano con due blocchi al giorno. Non inventa niente: legge i file dei portali.
Uscita: essenziale/dist, tutto ASCII.
"""
import importlib.util
import json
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
G, analisi, DIST = A.G, A.analisi, A.DIST
import ricette  # noqa: E402  (strategia)

# ------------------------------------------------------------------ i tipi di quesito
# id, nome, sezioni, livello (1 = nucleo, 2 = se hai energia), guida (un quesito vero svolto)
METHODS = [
    ("superfici", "Integrale di superficie", ["8.1", "8.2", "8.3", "8.4", "8.5"], 1, "p251217a13"),
    ("potenze", "Serie di potenze: raggio e insieme di convergenza", ["10.4"], 1, "p240207a09"),
    ("potenziale", "Campo conservativo, potenziale e lavoro", ["7.1", "7.2"], 1, "p250709a10"),
    ("somiglianza", "Equazione del secondo ordine e risonanza", ["9.4", "9.5"], 1, "p250903a10"),
    ("tratti", "Funzione a tratti nell'origine", ["2.6"], 1, "p250611a10"),
    ("normali", "Integrale doppio: domini normali", ["5.1", "5.2"], 1, "p250205a10"),
    ("polari", "Integrale doppio: coordinate polari", ["5.3"], 1, "p250611a09"),
    ("hessiana", "Punti critici e Hessiana", ["3.1", "3.2", "3.3"], 1, "p251217a07"),
    ("dubbi", "Estremi con valori assoluti e su un dominio", ["3.4", "3.5"], 2, "p260715b12"),
    ("irrot", "Campo irrotazionale con parametri", ["7.3"], 2, "p240207a11"),
    ("green", "Green e flusso nel piano", ["7.4"], 2, "p240124a09"),
    ("primo", "Equazione del primo ordine", ["9.1", "9.2", "9.3"], 2, "p250611a11"),
    ("implicazioni", "Continua, derivabile, differenziabile", ["2.3", "2.4"], 2, "p250625a08"),
    ("direzionali", "Derivata direzionale e piano tangente", ["2.1", "2.2", "2.5"], 2, "p250625a11"),
    ("numeriche", "Serie numeriche: geometrica e assoluta", ["10.1", "10.2", "10.3", "10.5"], 2, "p251217a08"),
    ("simmetrie", "Simmetrie e baricentro", ["5.4", "5.5", "5.6"], 2, "p260701x08"),
]
# i sette argomenti, nell'ordine in cui conviene studiarli (meno tipi da imparare e piu' sicuri per primi)
SLOTS = [
    ("sup", 8, "Integrali di superficie", ["superfici"]),
    ("pot", 10, "Serie", ["potenze", "numeriche"]),
    ("cam", 7, "Campi vettoriali", ["potenziale", "irrot", "green"]),
    ("eq", 9, "Equazioni differenziali", ["somiglianza", "primo"]),
    ("tr", 2, "Continuità e differenziabilità", ["tratti", "implicazioni", "direzionali"]),
    ("dop", 5, "Integrali doppi", ["normali", "polari", "simmetrie"]),
    ("crit", 3, "Punti critici ed estremi", ["hessiana", "dubbi"]),
]
# blocchi del piano: ogni blocco e' una o due schede (o le frecce), circa 25 minuti
BLOCKS = [
    ("b-sup", "Integrali di superficie", ["superfici"], 1),
    ("b-pot", "Serie di potenze", ["potenze"], 1),
    ("b-cam", "Campi conservativi e potenziale", ["potenziale"], 1),
    ("b-eq", "Equazioni del secondo ordine", ["somiglianza"], 1),
    ("b-tr", "Funzione a tratti", ["tratti"], 1),
    ("b-dop", "Integrali doppi", ["normali", "polari"], 1),
    ("b-crit", "Punti critici", ["hessiana"], 1),
    ("b-fr", "Le frecce dei Vero/Falso", [], 1),
    ("c-dub", "Estremi con valori assoluti", ["dubbi"], 2),
    ("c-cam2", "Irrotazionale e Green", ["irrot", "green"], 2),
    ("c-eq1", "Equazione del primo ordine", ["primo"], 2),
    ("c-der", "Differenziabilità e piano tangente", ["implicazioni", "direzionali"], 2),
    ("c-num", "Serie numeriche", ["numeriche"], 2),
    ("c-sim", "Simmetrie e baricentro", ["simmetrie"], 2),
]
SEC2M = {s: m[0] for m in METHODS for s in m[2]}
MID = {m[0]: m for m in METHODS}
CORE = [m[0] for m in METHODS if m[3] == 1]
mtype = lambda sec: SEC2M.get(sec, "altro")   # capitoli 1, 4 e 6: fuori dai sette argomenti delle multiple recenti


def boot():
    html = (DIST / "esercizi.html").read_text(encoding="utf-8")
    dec = json.JSONDecoder()
    grab = lambda k: dec.raw_decode(html[html.index(f'"{k}":') + len(k) + 3:])[0]  # noqa: E731
    sprite = dict(re.findall(r'<path id="(mj[0-9a-z]+)" d="([^"]*)"/>', html))
    return grab("tok"), grab("pt"), sprite


def main():
    tok, _pt, sprite = boot()
    ctx = G.Ctx()
    md = lambda s: G.blocks(s.split("\n"), ctx)  # noqa: E731
    il = lambda s: G.inline(s, ctx)  # noqa: E731
    ex, tabs = {}, {}
    for c in range(1, 11):
        d = json.loads((DIST / "data" / f"c{c:02d}.json").read_text(encoding="utf-8"))
        for e in d["x"]:
            ex[e["id"]] = e
            tabs[e["id"]] = d["m"]
    real = analisi.load()
    real_ids = {q["id"] for q in real}
    rvf = sorted(q["id"] for q in real if q["k"] == "vf")
    rmc = sorted(q["id"] for q in real if q["k"] == "mc")
    assert len(rvf) == 186 and len(rmc) == 231, (len(rvf), len(rmc))
    all_days = sorted({q["id"][1:7] for q in real})
    assert len(all_days) == 19

    # ---- gli ultimi fogli con il modello dei sette argomenti (stesso criterio del libro)
    PAT = {2, 3, 5, 7, 8, 9, 10}
    pat_days = []
    for d in all_days:
        sheets_d = {}
        for q in real:
            if q["id"][1:7] == d and q["k"] == "mc":
                sheets_d.setdefault(q["id"][7], []).append(int(q["sec"].split(".")[0]))
        if sheets_d and all(len(chs) == 7 and set(chs) == PAT for chs in sheets_d.values()):
            pat_days.append(d)
    streak = 0
    for d in reversed(all_days):
        if d in pat_days:
            streak += 1
        else:
            break
    recent = pat_days[-streak:]
    sheets = {}                                    # (giorno, fila) -> {capitolo: tipo} delle sette multiple
    for q in real:
        if q["id"][1:7] in recent and q["k"] == "mc":
            sheets.setdefault((q["id"][1:7], q["id"][7]), {})[int(q["sec"].split(".")[0])] = mtype(q["sec"])
    assert all(len(v) == 7 for v in sheets.values())
    nsheets = len(sheets)
    core_hits = sum(sum(1 for m in v.values() if m in CORE) for v in sheets.values())
    core_avg = core_hits / nsheets
    mc_all = [q for q in real if q["k"] == "mc"]
    core_all = sum(1 for q in mc_all if mtype(q["sec"]) in CORE)
    print(f"[dati] ultimi {streak} fogli (in {nsheets} file): il nucleo copre {core_hits}/{nsheets * 7} multiple, in media {core_avg:.1f} su 7; "
          f"su tutte le 231 multiple: {core_all} ({round(100 * core_all / 231)}%)")

    # ---- statistiche per tipo
    stat = {}
    for mid, nome, secs, tier, gid in METHODS:
        qs = [q for q in mc_all if mtype(q["sec"]) == mid]
        rec_days = {q["id"][1:7] for q in qs if q["id"][1:7] in recent}
        rec_q = sum(1 for v in sheets.values() for m in v.values() if m == mid)
        stat[mid] = {"mc": len(qs), "prove": len({q["id"][1:7] for q in qs}), "rec": len(rec_days), "recq": rec_q}

    # ---- guide scelte (un quesito vero per tipo), con le loro derivazioni
    ders_src = {b["id"]: b for b in A.parse(sorted((ROOT / "allenamento" / "content").glob("derivazioni-*.txt")) + sorted((ROOT / "capitoli910" / "content").glob("derivazioni-*.txt")))}
    gfiles = (sorted((ROOT / "allenamento" / "content").glob("guide-*.txt")) + sorted((ROOT / "capitoli910" / "content").glob("guide-*.txt"))
              + sorted((ROOT / "libro" / "content").glob("guide-*.txt")))
    want = {m[4]: m[0] for m in METHODS}
    guides, used_der = {}, set()
    for b in A.parse(gfiles):
        if b["@"] != "guida" or b["id"] not in want:
            continue
        gid = b["id"]
        A.need(b, "metodo", "titolo", "riconosci")
        assert gid in real_ids and ex[gid]["k"] == "mc", gid
        sec_m = SEC2M[ex[gid]["sec"]]
        assert sec_m == want[gid], f"guida {gid}: la sezione {ex[gid]['sec']} e' del tipo {sec_m}, non {want[gid]}"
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
        guides[gid] = {"id": gid, "t": il(b["f"]["titolo"]), "r": md(b["f"]["riconosci"]), "s": steps,
                       "o": [md(re.sub(r"^Giusta[.:]?\s*", "", opz[0]["f"][k])) for k in keys], "k": md(rc[0]["f"]["body"])}
    assert set(guides) == set(want), f"guide mancanti: {sorted(set(want) - set(guides))}"
    ders = {}
    for k in sorted(used_der):
        b = ders_src[k]
        A.need(b, "t", "testo")
        ders[k] = {"t": il(b["f"]["t"]), "h": md(b["f"]["testo"])}

    # ---- schede dei tipi: i testi di strategia/ricette.py (gia' scritti e rivisti), piu' le statistiche
    met = {}
    for mid, nome, secs, tier, gid in METHODS:
        t = ricette.TEXT[mid if mid != "hessiana" else "hessiana"]
        met[mid] = {"id": mid, "t": nome, "tier": tier, "secs": secs, "seg": t["seg"], "passi": t["passi"], "trap": t["trap"], "sblocco": t["sblocco"],
                    "gd": gid, "st": stat[mid]}

    # ---- Vero/Falso: tutti i reali, con la regola che li spiega
    cfiles = sorted((ROOT / "allenamento" / "content").glob("concetti-*.txt")) + sorted((ROOT / "capitoli910" / "content").glob("concetti-*.txt"))
    concepts, seen, qrule = {}, {}, {}
    for b in A.parse(cfiles):
        if b["@"] != "concetto":
            continue
        A.need(b, "sec", "titolo", "chiave", "come")
        rules = []
        for r in b["sub"]:
            A.need(r, "v", "perche", "q")
            ids = [i for i in r["f"]["q"].split() if i != "-"]
            for i in ids:
                assert i in ex and ex[i]["k"] == "vf" and i in real_ids, f"{b['id']}: {i} non e' un V/F reale"
                assert i not in seen, f"{i} e' in due regole"
                seen[i] = b["id"]
                qrule[i] = {"c": b["id"], "w": md(r["f"]["perche"])}
            rules.append(ids)
        concepts[b["id"]] = {"t": il(b["f"]["titolo"]), "n": sum(len(x) for x in rules)}
    assert set(seen) == set(rvf), f"V/F reali non coperti: {sorted(set(rvf) - set(seen))}"
    counts = sorted((v["n"] for v in concepts.values()), reverse=True)
    cov14 = round(100 * sum(counts[:14]) / len(rvf))
    vf_true = round(100 * sum(1 for i in rvf if ex[i]["a"] == "V") / len(rvf))
    T = A.Table()
    pg = lambda obj, table: T.portal(obj, table, sprite)  # noqa: E731
    vf_out, ex_out = {}, {}
    for i in rvf:
        e = ex[i]
        vf_out[i] = pg({"s": e["src"], "q": e["q"], "a": e["a"], "r": e.get("res", ""), "i": e.get("idea", "")}, tabs[i])
    for gid in guides:
        e = ex[gid]
        ex_out[gid] = pg({"s": e["src"], "q": e["q"], "a": e["a"], "o": e["o"]}, tabs[gid])
    vw = {i: {"w": qrule[i]["w"], "c": qrule[i]["c"], "ch": int(ex[i]["sec"].split(".")[0]), "rec": 1 if i[1:7] in recent else 0} for i in rvf}

    # ---- le frecce (controesempi) e l'editoriale
    kit_rows = [[c.strip() for c in l.strip().strip("|").split("|")]
                for l in (ROOT / "manuale" / "content" / "kit.md").read_text(encoding="utf-8").split("\n") if l.startswith("|")][2:]
    assert all(len(r) == 2 for r in kit_rows)
    kit = [[il(a), il(b)] for a, b in kit_rows]
    nessuna4 = [i for i in rmc if i[1:7] >= "240612" and str(ex[i]["o"][ex[i]["a"] - 1]).lower().startswith("nessuna")]
    since = [i for i in rmc if i[1:7] >= "240612"]
    subs = {"nessuna4_pct": str(round(100 * len(nessuna4) / len(since)))}
    gens = {"calcolatore": lambda: '<div class="calc" id="calc"></div>'}
    PLACE = re.compile(r"^@@(\w+)@@\s*$")

    def editorial(name):
        text = (HERE / "content" / name).read_text(encoding="utf-8")
        text = re.sub(r"\{\{(\w+)\}\}", lambda m: subs[m.group(1)], text)
        out, chunk = [], []
        for line in text.split("\n"):
            m = PLACE.match(line)
            if m:
                out.append(G.blocks(chunk, ctx))
                chunk = []
                out.append(("@@", m.group(1)))
            else:
                chunk.append(line)
        out.append(G.blocks(chunk, ctx))
        return "".join(o if isinstance(o, str) else gens[o[1]]() for o in out)

    metodo_html, esame_html = editorial("metodo.md"), editorial("esame.md")

    # ---- formule: una sola corsa di math.js
    gd = A.render_keys(ctx.keys)
    assert gd["tokens"] == tok, "i token di math.js sono cambiati"

    def inject(obj):
        if isinstance(obj, str):
            def one(m):
                sv = gd["items"][m.group(1)]
                if m.group(1).startswith("D:"):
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

    pre = {"gd": guides, "der": ders, "vw": vw, "con": concepts, "kit": kit, "metodo": metodo_html, "esame": esame_html}
    data = inject(pre)
    data.update({"vf": vf_out, "ex": ex_out})
    data["met"] = met
    def slot_rec(ch, ms):                          # in quanti degli ultimi fogli (giorni) quell'argomento era un tipo del nucleo
        return len({d for (d, _f), v in sheets.items() if v[ch] in ms and v[ch] in CORE})
    data["slots"] = [{"id": s[0], "ch": s[1], "t": s[2], "ms": s[3], "rec": slot_rec(s[1], s[3])} for s in SLOTS]
    data["blocks"] = [{"id": b[0], "t": b[1], "ms": b[2], "tier": b[3]} for b in BLOCKS]
    data["st"] = {"nd": len(all_days), "nmc": len(rmc), "nvf": len(rvf), "streak": streak, "nsheets": nsheets, "core": len(CORE),
                  "core_avg": round(core_avg, 1), "core_all": round(100 * core_all / 231), "cov14": cov14, "ncon": len(concepts),
                  "vf_true": vf_true, "recent": [d for d in recent]}
    data["fm"] = T.items
    data["tok"] = tok

    # ================================================================ novita' dell'ultimo giorno
    # ---- tutte le multiple reali, con la soluzione (si pescano a caso in diagnosi, esercizi e prova)
    mcx = {}
    for i in rmc:
        e = ex[i]
        assert e.get("st") and e.get("res"), f"{i}: manca la soluzione"
        mcx[i] = pg({"s": e["src"], "q": e["q"], "a": e["a"], "o": e["o"], "i": e.get("idea", ""), "st": e["st"], "r": e["res"]}, tabs[i])
    mmeta = {}
    for i in rmc:
        e = ex[i]
        mmeta[i] = {"ch": int(e["sec"].split(".")[0]), "m": mtype(e["sec"]), "d": i[1:7], "tw": i[1:7] + "|" + e["t"], "rec": 1 if i[1:7] in recent else 0}
    # i quesiti dei tipi svolti nelle schede non si ripetono altrove
    guide_ids = set(guides)

    def best(cands):                                 # i piu' recenti, poi i piu' tipici (quelli con un gemello)
        return sorted(cands, key=lambda i: (-int(i[1:7]), i))
    diag, taken_tw = [], set()
    for sl in SLOTS:
        ch = sl[1]
        pool = [i for i in rmc if mmeta[i]["ch"] == ch and mmeta[i]["m"] in CORE and i not in guide_ids and mmeta[i]["rec"]]
        pick = None
        for m_ in sl[3]:
            if MID[m_][3] == 1:
                c = [i for i in best(pool) if mmeta[i]["m"] == m_]
                if c:
                    pick = c[0]
                    break
        assert pick, f"nessuna multipla di diagnosi per il capitolo {ch}"
        diag.append(pick)
        taken_tw.add(mmeta[pick]["tw"])
    train = {}
    for mid in CORE:
        c = [i for i in best([i for i in rmc if mmeta[i]["m"] == mid and i not in guide_ids and i not in diag]) if mmeta[i]["tw"] not in taken_tw]
        out, tws = [], set()
        for i in c:
            if mmeta[i]["tw"] in tws:
                continue
            out.append(i)
            tws.add(mmeta[i]["tw"])
            if len(out) == 2:
                break
        assert len(out) == 2, (mid, out)
        train[mid] = out
        taken_tw |= tws
    # dieci Vero/Falso di diagnosi: uno per concetto, dai dieci concetti piu' frequenti
    byc = {}
    for i in rvf:
        byc.setdefault(vw[i]["c"], []).append(i)
    topc = sorted(byc, key=lambda c: (-len(byc[c]), c))[:10]
    diagvf = []
    for c in topc:
        cand = sorted(byc[c], key=lambda i: (-vw[i]["rec"], -int(i[1:7]), i))
        diagvf.append(cand[0])
    # ---- il formulario a mano, le due facce come immagini
    import base64
    import subprocess
    import tempfile
    pdf = ROOT / "formulario" / "dist" / "a-mano.pdf"
    assert pdf.exists(), "manca formulario/dist/a-mano.pdf (node formulario/render.js a-mano)"
    imgs = []
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(["pdftoppm", "-r", "125", "-png", str(pdf), td + "/f"], check=True)
        for f_ in sorted(Path(td).glob("f-*.png")):
            imgs.append("data:image/png;base64," + base64.b64encode(f_.read_bytes()).decode("ascii"))
    assert len(imgs) == 2
    data["mcx"] = mcx
    data["mm"] = mmeta
    data["diag"] = diag
    data["diagvf"] = diagvf
    data["train"] = train
    data["img"] = imgs
    data.pop("blocks", None)

    blob = json.dumps(data, ensure_ascii=True, separators=(",", ":")).replace("<", "\\u003c")

    paths = "".join(f'<path id="{k}" d="{v}"/>' for k, v in sorted(T.paths.items()))
    glyphs = ('<svg id="mj-glyphs" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false" '
              'style="position:absolute;width:0;height:0;overflow:hidden"><defs>' + paths + "</defs></svg>")
    page = (HERE / "page.html").read_text(encoding="utf-8")
    css = (ROOT / "quaderno" / "base.css").read_text(encoding="utf-8") + "\n" + (HERE / "style.css").read_text(encoding="utf-8")
    parts = sorted((HERE / "js").glob("[0-9]*.js"))
    parts.insert(len(parts) - 1, ROOT / "quaderno" / "ui.js")           # il disegno condiviso, prima del file dei percorsi
    js = "\n".join(f.read_text(encoding="utf-8") for f in parts)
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
    (dist / "giorno.html").write_text(page)
    full = ('<!doctype html>\n<html lang="it">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n</head>\n<body>\n' + page + "\n</body>\n</html>\n")
    (dist / "index.html").write_text(full)
    print(f"giorno/dist: {len(page) // 1024} KB, {len(METHODS)} schede, {len(guides)} quesiti svolti, {len(ders)} derivazioni, "
          f"{len(vf_out)} Vero/Falso, {len(kit)} frecce, {len(T.items)} formule; 14 concetti coprono il {cov14}% dei Vero/Falso, veri {vf_true}%")


if __name__ == "__main__":
    main()
