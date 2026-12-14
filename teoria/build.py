#!/usr/bin/env python3
"""La teoria in un giorno: stessa giornata dell'«ultimo giorno», ma sulla teoria.

Che cosa e' «teoria» per lo scritto: i sei Vero/Falso di ogni foglio sono tutti teoria (enunciati, ipotesi, controesempi), sparsi
su nove capitoli; in piu' il corso ha 34 domande di teoria. Quindi la giornata va per capitoli: per ognuno le domande di teoria con la
risposta (gli enunciati sono quelli del manuale, parola per parola), i concetti dei Vero/Falso con le regole vere e false, e quattro
Vero/Falso reali da fare. Poi giri misti, prova a tempo di 18 Vero/Falso reali, errori, lista finale.

Non inventa dati: legge il manuale (guida/), i concetti (allenamento/ e capitoli910/) e i quesiti reali (esercizi/dist).
Uscita: teoria/dist, tutto ASCII.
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

    # gli ultimi fogli con il modello dei sette argomenti (stesso criterio degli altri portali)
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
    # Il capitolo di un Vero/Falso e' quello del concetto che mette alla prova (non quello in cui il portale lo archivia).

    # ------------------------------------------------------------------ il manuale: capitoli, sezioni, enunciati
    chapters, blocks = {}, {}                # blocks: (sezione) -> [(tipo, titolo, [righe])]
    for p in sorted((ROOT / "guida" / "content").glob("[0-9][0-9]-*.md")):
        txt = p.read_text(encoding="utf-8")
        m = re.match(r"^---\n([\s\S]+?)\n---\n", txt)
        meta = dict(re.findall(r"^(\w+):\s*(.*)$", m.group(1), re.M))
        n = int(meta["n"])
        chapters[n] = {"n": n, "t": il(meta["title"]), "short": il(meta["short"])}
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

    def block_html(sec, prefix):
        found = [b for b in blocks.get(sec, []) if b[1].lower().startswith(prefix.lower())]
        assert len(found) == 1, f"blocco {sec} '{prefix}': {len(found)} trovati"
        kind, title, inner = found[0]
        word = "Definizione" if kind == "def" else "Teorema"
        head = "<b>" + il(title) + "</b>" if title.lower().startswith(word.lower()) else "<b>" + word + "</b> " + il(title)   # niente «Teorema Teorema di ...»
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
    for line in (HERE / "content" / "domande.md").read_text(encoding="utf-8").split("\n"):
        mm = re.match(r"^## (\d+)\s*$", line)
        if mm:
            cur = int(mm.group(1))
            answers[cur] = []
        elif cur:
            answers[cur].append(line)
    assert sorted(answers) == list(range(1, 35)), sorted(answers)
    PL = re.compile(r"^\{\{blocco (\d+\.\d+) (.+?)\}\}\s*$")
    # La domanda 17 rimanda a 5.4 e 5.5; la definizione di cilindriche e sferiche e dell'elemento di volume sta in 4.4.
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
        assert any(l.strip() for l in answers[k]), k
        tq[f"t{k}"] = {"ch": ch, "q": il(qtext), "a": "".join(out), "secs": secs}

    # ------------------------------------------------------------------ concetti dei Vero/Falso, con le loro regole
    cfiles = sorted((ROOT / "allenamento" / "content").glob("concetti-*.txt")) + sorted((ROOT / "capitoli910" / "content").glob("concetti-*.txt"))
    concepts, seen, qrule = {}, {}, {}
    for b in A.parse(cfiles):
        if b["@"] != "concetto":
            continue
        A.need(b, "sec", "titolo", "chiave", "come")
        rules, n_real = [], 0
        for r in b["sub"]:
            A.need(r, "v", "perche", "q")      # la variante falsa (f) e' facoltativa: alcune regole sono solo una frase vera
            ids = [i for i in r["f"]["q"].split() if i != "-"]
            for i in ids:
                assert i in ex and ex[i]["k"] == "vf" and i in real_ids, f"{b['id']}: {i} non e' un V/F reale"
                assert i not in seen, f"{i} e' in due regole"
                seen[i] = b["id"]
                qrule[i] = {"c": b["id"], "w": md(r["f"]["perche"])}
            n_real += len(ids)
            rules.append({"v": il(r["f"]["v"]), "f": il(r["f"]["f"]) if r["f"].get("f") else "", "w": md(r["f"]["perche"]), "n": len(ids)})
        assert 1 <= int(b["f"]["sec"].split(".")[0]) <= 10
        concepts[b["id"]] = {"t": il(b["f"]["titolo"]), "ch": int(b["f"]["sec"].split(".")[0]), "sec": b["f"]["sec"],
                             "k": il(b["f"]["chiave"]), "c": il(b["f"]["come"]), "r": rules, "n": n_real}
    assert set(seen) == set(rvf), f"V/F reali non coperti: {sorted(set(rvf) - set(seen))}"
    vf_true = round(100 * sum(1 for i in rvf if ex[i]["a"] == "V") / len(rvf))

    T = A.Table()
    pg = lambda obj, table: T.portal(obj, table, sprite)  # noqa: E731
    vf_out = {}
    for i in rvf:
        e = ex[i]
        vf_out[i] = pg({"s": e["src"], "q": e["q"], "a": e["a"], "r": e.get("res", ""), "i": e.get("idea", "")}, tabs[i])
    vw = {i: {"w": qrule[i]["w"], "c": qrule[i]["c"], "ch": concepts[qrule[i]["c"]]["ch"], "rec": 1 if i[1:7] in recent else 0} for i in rvf}

    # ------------------------------------------------------------------ capitoli: quanto pesano nei Vero/Falso
    chs = []
    for n in range(1, 11):
        ids = [i for i in rvf if vw[i]["ch"] == n]
        chs.append({"n": n, "t": chapters[n]["t"], "nvf": len(ids), "rec": sum(vw[i]["rec"] for i in ids),
                    "tq": [f"t{k}" for k, q in enumerate(questions, 1) if q[0] == n],
                    "cons": [c for c, v in concepts.items() if v["ch"] == n]})
    assert sum(c["nvf"] for c in chs) == 186 and sum(len(c["tq"]) for c in chs) == 34
    nrec = sum(1 for i in rvf if vw[i]["rec"])

    # ------------------------------------------------------------------ selezione: diagnosi (18), esercizi per capitolo (4)
    size = {c: v["n"] for c, v in concepts.items()}

    def pick(chn, n, exclude):                         # concetti diversi, i piu' grandi e i piu' recenti per primi
        cand = sorted([i for i in rvf if vw[i]["ch"] == chn and i not in exclude],
                      key=lambda i: (-size[vw[i]["c"]], -vw[i]["rec"], -int(i[1:7]), i))
        out, used = [], set()
        for i in cand:
            if vw[i]["c"] not in used:
                out.append(i)
                used.add(vw[i]["c"])
            if len(out) == n:
                return out
        for i in cand:
            if i not in out:
                out.append(i)
            if len(out) == n:
                break
        return out
    diag, train = [], {}
    for n in range(1, 11):
        if not [i for i in rvf if vw[i]["ch"] == n]:
            continue                                    # il capitolo 8 non ha Vero/Falso reali
        d = pick(n, 2, set())
        assert len(d) == 2, n
        diag += d
        train[n] = pick(n, 4, set(d))
        assert len(train[n]) == 4, (n, train[n])
    assert len(diag) == 18 and len(set(diag)) == 18
    assert not set(diag) & {i for v in train.values() for i in v}

    # ------------------------------------------------------------------ le frecce e l'editoriale
    kit_rows = [[c.strip() for c in l.strip().strip("|").split("|")]
                for l in (ROOT / "manuale" / "content" / "kit.md").read_text(encoding="utf-8").split("\n") if l.startswith("|")][2:]
    assert all(len(r) == 2 for r in kit_rows)
    kit = [[il(a), il(b)] for a, b in kit_rows]
    since = [i for i in rmc if i[1:7] >= "240612"]
    nessuna4 = [i for i in since if str(ex[i]["o"][ex[i]["a"] - 1]).lower().startswith("nessuna")]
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

    # ------------------------------------------------------------------ formule: una sola corsa di math.js
    pre = {"tq": tq, "con": concepts, "vw": vw, "kit": kit, "metodo": metodo_html, "esame": esame_html}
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
    data["ch"] = [dict(c, t=inject(c["t"])) for c in chs]
    data["diag"] = diag
    data["train"] = {str(k): v for k, v in train.items()}
    data["st"] = {"nd": len(all_days), "nvf": len(rvf), "nmc": len(rmc), "streak": streak, "ncon": len(concepts), "nq": len(questions),
                  "vf_true": vf_true, "nrec": nrec, "recent": list(recent)}
    data["fm"] = T.items
    data["tok"] = tok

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
    (dist / "teoria.html").write_text(page)
    full = ('<!doctype html>\n<html lang="it">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n</head>\n<body>\n' + page + "\n</body>\n</html>\n")
    (dist / "index.html").write_text(full)
    print(f"teoria/dist: {len(page) // 1024} KB, {len(tq)} domande di teoria, {len(concepts)} concetti, {len(vf_out)} Vero/Falso, "
          f"{len(kit)} frecce, {len(T.items)} formule; diagnosi {len(diag)} Vero/Falso, esercizi {sum(len(v) for v in train.values())}")


if __name__ == "__main__":
    main()
