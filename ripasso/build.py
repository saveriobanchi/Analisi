#!/usr/bin/env python3
"""Ripasso sereno: un ultimo strumento da aprire quando si vuole, senza ordine e senza voti.

Tre cose, ognuna con una pagina sua:
  - Argomenti: 40 schede brevi (una per punto del programma: idea, teoria, pratica, trappola, un Vero/Falso reale da provare),
    scritte in ripasso/content/argomenti.md; un tasto ne sceglie una;
  - Teoria: le 34 domande di teoria del corso con la risposta, e gli altri enunciati del manuale (definizioni e teoremi);
  - Modello: sette multiple reali, una per capitolo dei sette che escono in tutti gli ultimi fogli, svolte passo per passo e
    collegate agli argomenti.

Non inventa dati: legge il manuale (guida/), i concetti (allenamento/, capitoli910/), le guide svolte (allenamento/, capitoli910/,
libro/) e i quesiti reali (esercizi/dist). Uscita: ripasso/dist, tutto ASCII.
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
GI = _load("giorno_build", ROOT / "giorno" / "build.py")          # i sedici tipi di multipla e le loro guide
METHODS, SEC2M, MID, mtype = GI.METHODS, GI.SEC2M, GI.MID, GI.mtype

# Le sette multiple del modello: una per capitolo dei sette che escono in tutti gli ultimi fogli (2, 3, 5, 7, 8, 9, 10).
# Per il capitolo 5 si sceglie fra i due tipi quello uscito piu' spesso negli ultimi fogli.
MODEL = [(2, ["tratti"]), (3, ["hessiana"]), (5, ["normali", "polari"]), (7, ["potenziale"]), (8, ["superfici"]), (9, ["somiglianza"]), (10, ["potenze"])]


def main():
    tok, _pt, sprite = GI.boot()
    ctx = G.Ctx()
    md = lambda s: G.blocks(s.split("\n"), ctx)  # noqa: E731
    il = lambda s: G.inline(s, ctx)  # noqa: E731

    # ------------------------------------------------------------------ quesiti reali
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
    sheets = {}
    for q in real:
        if q["id"][1:7] in recent and q["k"] == "mc":
            sheets.setdefault((q["id"][1:7], q["id"][7]), {})[int(q["sec"].split(".")[0])] = mtype(q["sec"])
    assert all(len(v) == 7 for v in sheets.values())
    nsheets = len(sheets)
    mc_all = [q for q in real if q["k"] == "mc"]

    # ------------------------------------------------------------------ il manuale: capitoli, sezioni, enunciati
    chapters, blocks = {}, {}
    for p in sorted((ROOT / "guida" / "content").glob("[0-9][0-9]-*.md")):
        txt = p.read_text(encoding="utf-8")
        m = re.match(r"^---\n([\s\S]+?)\n---\n", txt)
        meta = dict(re.findall(r"^(\w+):\s*(.*)$", m.group(1), re.M))
        n = int(meta["n"])
        chapters[n] = {"n": n, "t": il(meta["title"])}
        lines, sec, i = txt[m.end():].split("\n"), None, 0
        while i < len(lines):
            h = re.match(r"^##\s+(\d+\.\d+)\s", lines[i])
            if h:
                sec = h.group(1)
            b = re.match(r"^:::(def|thm)\s+(.*)$", lines[i])
            if b and sec:
                j = i + 1
                while lines[j] != ":::":
                    j += 1
                title = re.sub(r"\s*\[teoria\]\s*$", "", b.group(2)).strip()
                blocks.setdefault(sec, []).append((b.group(1), title, lines[i + 1:j]))
                i = j
            i += 1
    assert sorted(chapters) == list(range(1, 11))
    assert sum(len(v) for v in blocks.values()) == 66

    used = set()

    def block_html(sec, prefix):
        found = [(k, b) for k, b in enumerate(blocks.get(sec, [])) if b[1].lower().startswith(prefix.lower())]
        assert len(found) == 1, f"blocco {sec} '{prefix}': {len(found)} trovati"
        k, (kind, title, inner) = found[0]
        used.add((sec, k))
        word = "Definizione" if kind == "def" else "Teorema"
        head = "<b>" + il(title) + "</b>" if title.lower().startswith(word.lower()) else "<b>" + word + "</b> " + il(title)
        return '<div class="bk"><p class="bt">' + head + "</p>" + md("\n".join(inner)) + "</div>"

    # ---- le 34 domande di teoria del corso, con le risposte di teoria/content/domande.md
    questions, ch = [], None
    for line in (ROOT / "guida" / "content" / "_teoria.md").read_text(encoding="utf-8").split("\n"):
        mm = re.match(r"^## Capitolo (\d+)", line)
        if mm:
            ch = int(mm.group(1))
            continue
        if line.startswith("- ") and ch:
            secs = re.findall(r"\[(\d+\.\d+)\]\(#s-", line)
            questions.append((ch, re.sub(r"\s*Risposta in .*$", "", line[2:]).strip(), secs))
    assert len(questions) == 34
    answers, cur = {}, None
    for line in (ROOT / "teoria" / "content" / "domande.md").read_text(encoding="utf-8").split("\n"):
        mm = re.match(r"^## (\d+)\s*$", line)
        if mm:
            cur = int(mm.group(1))
            answers[cur] = []
        elif cur:
            answers[cur].append(line)
    assert sorted(answers) == list(range(1, 35))
    PL = re.compile(r"^\{\{blocco (\d+\.\d+) (.+?)\}\}\s*$")
    EXTRA = {17: ("4.4",)}
    tq = {}
    for k, (ch, qtext, secs) in enumerate(questions, 1):
        out, chunk = [], []
        for line in answers[k]:
            pm = PL.match(line)
            if pm:
                if chunk:
                    out.append(md("\n".join(chunk)))
                    chunk = []
                out.append(block_html(pm.group(1), pm.group(2)))
                assert pm.group(1) in secs or pm.group(1) in EXTRA.get(k, ()), f"domanda {k}: la sezione {pm.group(1)} non e' tra {secs}"
            else:
                chunk.append(line)
        if chunk:
            out.append(md("\n".join(chunk)))
        tq[f"t{k}"] = {"ch": ch, "q": il(qtext), "a": "".join(out), "secs": secs + [s for s in EXTRA.get(k, ()) if s not in secs]}

    # ---- gli enunciati che nessuna risposta riporta intera: restano come lista a parte
    extras = []
    for sec in sorted(blocks, key=lambda s: tuple(int(x) for x in s.split("."))):
        for k, (kind, title, inner) in enumerate(blocks[sec]):
            if (sec, k) in used:
                continue
            word = "Definizione" if kind == "def" else "Teorema"
            head = il(title) if title.lower().startswith(word.lower()) else word + " " + il(title)
            extras.append({"id": f"e{sec.replace('.', '-')}-{k}", "ch": int(sec.split(".")[0]), "sec": sec, "t": head, "h": md("\n".join(inner))})

    # ------------------------------------------------------------------ concetti dei Vero/Falso (per sapere in che sezione cade ogni quesito)
    cfiles = sorted((ROOT / "allenamento" / "content").glob("concetti-*.txt")) + sorted((ROOT / "capitoli910" / "content").glob("concetti-*.txt"))
    concepts, seen, qrule = {}, {}, {}
    for b in A.parse(cfiles):
        if b["@"] != "concetto":
            continue
        A.need(b, "sec", "titolo", "chiave", "come")
        for r in b["sub"]:
            A.need(r, "v", "perche", "q")
            ids = [i for i in r["f"]["q"].split() if i != "-"]
            for i in ids:
                assert i in ex and ex[i]["k"] == "vf" and i in real_ids, f"{b['id']}: {i} non e' un V/F reale"
                assert i not in seen, f"{i} e' in due regole"
                seen[i] = b["id"]
                qrule[i] = {"c": b["id"], "w": md(r["f"]["perche"])}
        concepts[b["id"]] = {"t": il(b["f"]["titolo"]), "sec": b["f"]["sec"]}
    assert set(seen) == set(rvf)
    vsec = {i: concepts[qrule[i]["c"]]["sec"] for i in rvf}          # la sezione del concetto che il Vero/Falso mette alla prova

    # ------------------------------------------------------------------ gli argomenti brevi
    text = (HERE / "content" / "argomenti.md").read_text(encoding="utf-8")
    topics = []
    for chunk in re.split(r"^## ", text, flags=re.M)[1:]:
        head, _, rest = chunk.partition("\n")
        tid = head.strip()
        meta, secs_txt = {}, {}
        lines = rest.split("\n")
        i = 0
        while i < len(lines) and not lines[i].startswith("### "):
            mm = re.match(r"^(\w+):\s*(.*)$", lines[i])
            if mm:
                meta[mm.group(1)] = mm.group(2).strip()
            i += 1
        cur, buf = None, []
        for line in lines[i:]:
            if line.startswith("### "):
                if cur:
                    secs_txt[cur] = buf
                cur, buf = line[4:].strip(), []
            else:
                buf.append(line)
        if cur:
            secs_txt[cur] = buf
        assert set(secs_txt) == {"In breve", "La teoria", "In pratica", "Attenzione"}, (tid, sorted(secs_txt))
        sec_list = meta["sec"].split()
        assert all(any(s == k for k in blocks) or re.match(r"^\d+\.\d+$", s) for s in sec_list), tid
        topics.append({"id": tid, "t": il(meta["titolo"]), "ch": int(meta["cap"]), "secs": sec_list,
                       "b": md("\n".join(secs_txt["In breve"])), "th": md("\n".join(secs_txt["La teoria"])),
                       "pr": md("\n".join(secs_txt["In pratica"])), "at": md("\n".join(secs_txt["Attenzione"]))})
    tids = [t["id"] for t in topics]
    assert len(tids) == len(set(tids)) == 40, len(tids)
    allsecs = {s for ch_blocks in [chapters] for s in []}
    # ogni sezione del programma sta in almeno un argomento
    prog = sorted({m.group(1) for p in sorted((ROOT / "guida" / "content").glob("[0-9][0-9]-*.md"))
                   for m in re.finditer(r"^##\s+(\d+\.\d+)\s", p.read_text(encoding="utf-8"), re.M)})
    cover = {s for t in topics for s in t["secs"]}
    assert set(prog) <= cover, f"sezioni senza argomento: {sorted(set(prog) - cover)}"
    assert all(int(t["secs"][0].split(".")[0]) == t["ch"] for t in topics)

    # statistiche e Vero/Falso di esempio per ogni argomento
    for t in topics:
        ss = set(t["secs"])
        vfs = [i for i in rvf if vsec[i] in ss]
        mcs = [q["id"] for q in mc_all if q["sec"] in ss]
        days = {i[1:7] for i in vfs + mcs}
        t["st"] = {"vf": len(vfs), "mc": len(mcs), "pr": len(days)}
        # un Vero e un Falso, i piu' recenti e piu' brevi: cosi' si vede com'e' fatto il quesito vero
        pool = sorted(vfs, key=lambda i: (-int(i[1:7]), len(ex[i]["q"])))
        pick = []
        for want in ("V", "F"):
            c = [i for i in pool if ex[i]["a"] == want and i not in pick and len(ex[i]["q"]) < 420]
            if c:
                pick.append(c[0])
        t["ex"] = pick
        t["tq"] = [k for k, q in tq.items() if set(q["secs"]) & ss]
    for k, q in tq.items():
        q["top"] = [t["id"] for t in topics if set(t["secs"]) & set(q["secs"])]
    for e in extras:
        e["top"] = [t["id"] for t in topics if e["sec"] in t["secs"]]

    # ------------------------------------------------------------------ il modello: sette multiple reali con la guida passo per passo
    stat = {}
    for mid, nome, secs, tier, gid in METHODS:
        qs = [q for q in mc_all if mtype(q["sec"]) == mid]
        stat[mid] = {"mc": len(qs), "pr": len({q["id"][1:7] for q in qs}), "recq": sum(1 for v in sheets.values() for m in v.values() if m == mid)}
    ders_src = {b["id"]: b for b in A.parse(sorted((ROOT / "allenamento" / "content").glob("derivazioni-*.txt")) + sorted((ROOT / "capitoli910" / "content").glob("derivazioni-*.txt")))}
    gfiles = (sorted((ROOT / "allenamento" / "content").glob("guide-*.txt")) + sorted((ROOT / "capitoli910" / "content").glob("guide-*.txt"))
              + sorted((ROOT / "libro" / "content").glob("guide-*.txt")))
    gsrc = {b["id"]: b for b in A.parse(gfiles) if b["@"] == "guida"}
    chosen = []
    for chn, cands in MODEL:
        mid = max(cands, key=lambda m: (stat[m]["recq"], stat[m]["mc"]))
        gid = MID[mid][4]
        assert int(ex[gid]["sec"].split(".")[0]) == chn, (gid, ex[gid]["sec"], chn)
        chosen.append((chn, mid, gid))
    model, used_der = [], set()
    T = A.Table()
    pg = lambda obj, table: T.portal(obj, table, sprite)  # noqa: E731
    for chn, mid, gid in chosen:
        b = gsrc[gid]
        A.need(b, "metodo", "titolo", "riconosci")
        assert gid in real_ids and ex[gid]["k"] == "mc", gid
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
        secs = MID[mid][2]
        # gli altri tipi di multipla usciti nello stesso capitolo, con in quanti dei fogli recenti
        alts = [[MID[o][1], stat[o]["recq"]] for o in MID
                if o != mid and stat[o]["recq"] > 0 and any(int(s.split(".")[0]) == chn for s in MID[o][2])]
        alts.sort(key=lambda a: -a[1])
        model.append({"id": gid, "ch": chn, "mid": mid, "tipo": MID[mid][1], "alt": alts, "t": il(b["f"]["titolo"]), "r": md(b["f"]["riconosci"]), "s": steps,
                      "o": [md(re.sub(r"^Giusta[.:]?\s*", "", opz[0]["f"][k])) for k in keys], "k": md(rc[0]["f"]["body"]),
                      "a": ex[gid]["a"], "st": stat[mid], "top": [t["id"] for t in topics if set(t["secs"]) & set(secs)]})
    ders = {}
    for k in sorted(used_der):
        b = ders_src[k]
        A.need(b, "t", "testo")
        ders[k] = {"t": il(b["f"]["t"]), "h": md(b["f"]["testo"])}
    ex_out = {m["id"]: pg({"s": ex[m["id"]]["src"], "q": ex[m["id"]]["q"], "a": ex[m["id"]]["a"], "o": ex[m["id"]]["o"]}, tabs[m["id"]]) for m in model}

    vf_ids = sorted({i for t in topics for i in t["ex"]})
    vf_out = {}
    for i in vf_ids:
        e = ex[i]
        vf_out[i] = pg({"s": e["src"], "q": e["q"], "a": e["a"], "r": e.get("res", ""), "i": e.get("idea", "")}, tabs[i])
        vf_out[i]["w"] = qrule[i]["w"]

    # ------------------------------------------------------------------ formule: una sola corsa di math.js
    pre = {"top": topics, "tq": tq, "ext": extras, "mod": model, "der": ders, "vfw": {i: vf_out[i]["w"] for i in vf_ids}}
    for i in vf_ids:
        del vf_out[i]["w"]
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
    data = inject(pre)
    data["vf"] = vf_out
    data["exq"] = ex_out
    data["ch"] = [dict(chapters[n]) for n in range(1, 11)]
    data["ch"] = [dict(c, t=inject(c["t"])) for c in data["ch"]]
    data["st"] = {"nd": len(all_days), "nvf": len(rvf), "nmc": len(rmc), "streak": streak, "nsheets": nsheets, "ntq": len(tq), "next": len(extras), "ntop": len(topics)}
    data["fm"] = T.items
    data["tok"] = tok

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
    (dist / "ripasso.html").write_text(page)
    full = ('<!doctype html>\n<html lang="it">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n</head>\n<body>\n' + page + "\n</body>\n</html>\n")
    (dist / "index.html").write_text(full)
    print(f"ripasso/dist: {len(page) // 1024} KB, {len(topics)} argomenti, {len(tq)} domande di teoria, {len(extras)} altri enunciati, "
          f"{len(model)} multiple del modello ({sum(len(m['s']) for m in model)} passi, {len(ders)} derivazioni), {len(vf_out)} Vero/Falso di esempio, {len(T.items)} formule")
    print("modello:", [(m["ch"], m["mid"], m["id"], m["st"]["recq"]) for m in model], f"su {nsheets} file negli ultimi {streak} fogli")


if __name__ == "__main__":
    main()
