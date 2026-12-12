#!/usr/bin/env python3
"""Il libro: una lettura globale di Analisi 2 per passare lo scritto, da leggere dal letto, senza scrivere niente.

Una sola pagina, in ordine di corso (capitoli 1-10). Per ogni sezione il libro mette insieme, nell'ordine in cui serve:
  - la teoria in prosa (guida/content/*.md) con le sue figure;
  - come quella sezione esce davvero nei 33 fogli: i concetti dei Vero/Falso, con le frasi vere e la trappola falsa
    e, per ogni regola, come e' uscita nei quesiti reali;
  - i metodi delle multiple e i quesiti reali svolti passo per passo (guide), oppure, dove manca la guida, il caso del portale;
  - la domanda di teoria aperta, se c'e';
  - poche affermazioni da controllare a mente (Vero/Falso reali: si pensa, si tocca, si vede).
Alla fine di ogni capitolo il formulario («Da ricordare»). In apertura l'esame in dieci minuti, in chiusura l'ultimo giorno.

Non inventa niente: legge i file gia' scritti per i portali (concetti, metodi, guide, derivazioni, teoria, formulario) e i dati dei
fogli veri (strategia/analisi.py, esercizi/dist). Le formule sono gia' disegnate. Uscita: libro/dist, tutto ASCII.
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
import analisi_def  # noqa: E402  (manuale)

A.FIELDS.update({"sezione": {"serve", "sapere", "approfondimento", "errori", "esame"}})
A.TOP |= {"sezione"}
secnum = A.secnum
WPM = 150          # parole al minuto: lettura attenta di testo tecnico con formule (stima prudente)
PR_LABEL = {"fondamentale": "Fondamentale", "frequente": "Frequente", "occasionale": "Occasionale", "base": "Base"}
LINK = re.compile(r'href="#s-(\d+)-(\d+)"')
TC = re.compile(r'<a class="tc" href="#" data-t="[^"]+">(.*?)</a>')
PLACE = re.compile(r"^@@(\w+)@@\s*$")
MONTHS = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto", "settembre", "ottobre", "novembre", "dicembre"]


def nolink(s):
    """Dentro il libro i rimandi alla teoria del portale non servono: la teoria e' li' accanto."""
    return TC.sub(r"\1", LINK.sub(r'href="#/s/\1.\2"', s))


def day_label(d):  # '250205' -> '5 febbraio 2025'
    return f"{int(d[4:6])} {MONTHS[int(d[2:4]) - 1]} 20{d[0:2]}"


# ------------------------------------------------------------------ teoria e formulario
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
                         "lead": G.inline(meta.get("lead", ""), ctx), "intro": G.blocks(pre, ctx), "secs": secs})
    return sorted(chapters, key=lambda c: c["n"])


def load_formulario(ctx):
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
        out[n] = [[G.inline(c.strip(), ctx) for c in r.split("¦", 1)] for r in lines[1:]]
    return out


def boot():
    html = (DIST / "esercizi.html").read_text(encoding="utf-8")
    dec = json.JSONDecoder()
    grab = lambda k: dec.raw_decode(html[html.index(f'"{k}":') + len(k) + 3:])[0]  # noqa: E731
    sprite = dict(re.findall(r'<path id="(mj[0-9a-z]+)" d="([^"]*)"/>', html))
    return grab("tok"), grab("pt"), sprite


def main():
    tok, pt, sprite = boot()
    ctx = G.Ctx()
    md = lambda s: G.blocks(s.split("\n"), ctx)  # noqa: E731
    il = lambda s: G.inline(s, ctx)  # noqa: E731
    chapters = load_teoria(ctx)
    sheet = load_formulario(ctx)
    SECS = [s["n"] for c in chapters for s in c["secs"]]
    assert len(SECS) == 52, len(SECS)

    # ---- quesiti del portale con le loro tabelle di formule
    ex, tabs, brief = {}, {}, {}
    for c in range(1, 11):
        d = json.loads((DIST / "data" / f"c{c:02d}.json").read_text(encoding="utf-8"))
        for e in d["x"]:
            ex[e["id"]] = e
            tabs[e["id"]] = d["m"]
        for sec, v in (d.get("p") or {}).items():
            brief[sec] = (v["b"], d["m"])
    real = analisi.load()
    real_ids = {q["id"] for q in real}
    rvf = sorted(q["id"] for q in real if q["k"] == "vf")
    rmc = sorted(q["id"] for q in real if q["k"] == "mc")
    assert len(rvf) == 186 and len(rmc) == 231, (len(rvf), len(rmc))
    sec2r, recipes = analisi.SEC2R, analisi.RECIPES
    method_of = lambda i: recipes[sec2r[ex[i]["sec"]]][0]  # noqa: E731

    # ---- concetti Vero/Falso (solo quesiti reali: i «Nuovo» non entrano nel libro)
    cfiles = sorted((ROOT / "allenamento" / "content").glob("concetti-*.txt")) + sorted((ROOT / "capitoli910" / "content").glob("concetti-*.txt"))
    concepts, seen = [], {}
    for b in A.parse(cfiles):
        if b["@"] != "concetto":
            continue
        A.need(b, "sec", "titolo", "chiave", "come")
        rules = []
        for r in b["sub"]:
            A.need(r, "v", "perche", "q")
            ids = [i for i in r["f"]["q"].split() if i != "-"]
            for i in ids:
                assert i in ex and ex[i]["k"] == "vf" and i in real_ids, f"{b['id']}/{r['id']}: {i} non e' un V/F reale"
                assert i not in seen, f"{i} e' in due regole: {seen.get(i)} e {b['id']}/{r['id']}"
                seen[i] = f"{b['id']}/{r['id']}"
            rules.append({"v": md(r["f"]["v"]), "f": md(r["f"]["f"]) if r["f"].get("f") else "", "w": md(r["f"]["perche"]), "q": ids})
        concepts.append({"id": b["id"], "sec": b["f"]["sec"], "t": il(b["f"]["titolo"]), "key": md(b["f"]["chiave"]), "how": md(b["f"]["come"]), "rules": rules})
    assert set(seen) == set(rvf), f"V/F reali non coperti: {sorted(set(rvf) - set(seen))}"
    concepts.sort(key=lambda c: (secnum(c["sec"]), c["id"]))
    assert len({c["id"] for c in concepts}) == len(concepts)

    # ---- derivazioni e guide (le nuove del libro stanno in libro/content/guide-nuove.txt)
    ders_src = {b["id"]: b for b in A.parse(sorted((ROOT / "allenamento" / "content").glob("derivazioni-*.txt")) + sorted((ROOT / "capitoli910" / "content").glob("derivazioni-*.txt")))}
    gfiles = (sorted((ROOT / "allenamento" / "content").glob("guide-*.txt")) + sorted((ROOT / "capitoli910" / "content").glob("guide-*.txt"))
              + sorted((HERE / "content").glob("guide-*.txt")))
    guides, used_der = {}, set()
    for b in A.parse(gfiles):
        if b["@"] != "guida":
            continue
        gid = b["id"]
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
                       "o": [md(re.sub(r"^Giusta[.:]?\s*", "", opz[0]["f"][k])) for k in keys], "k": md(rc[0]["f"]["body"])}
    ders = {}
    for k in sorted(used_der):
        b = ders_src[k]
        A.need(b, "t", "testo")
        ders[k] = {"t": il(b["f"]["t"]), "h": md(b["f"]["testo"])}
    guides = {g: guides[g] for g in sorted(guides, key=lambda g: (secnum(guides[g]["sec"]), g))}

    # ---- metodi
    meths, mfirst = {}, {}
    for b in A.parse([ROOT / "allenamento" / "content" / "metodi.txt"]):
        if b["@"] != "metodo":
            continue
        A.need(b, "nome", "sezioni", "quando", "idea", "passi", "trappole")
        r = next(r for r in recipes if r[0] == b["id"])
        secs = b["f"]["sezioni"].split()
        assert set(secs) <= set(r[2]), f"metodo {b['id']}: sezioni fuori dalla ricetta"
        meths[b["id"]] = {"id": b["id"], "t": il(b["f"]["nome"]), "secs": secs, "when": md(b["f"]["quando"]), "idea": md(b["f"]["idea"]),
                          "steps": md(b["f"]["passi"]), "trap": md(b["f"]["trappole"])}
    for g in guides.values():
        assert g["m"] in meths, g["id"]

    # ---- statistiche dei fogli veri
    stat, ndays, giorni = analisi_def.sezioni()
    all_days = sorted({q["id"][1:7] for q in real})
    assert len(all_days) == ndays == 19, (len(all_days), ndays)
    chstat = {}
    for c in range(1, 11):
        qs = [q for q in real if int(q["sec"].split(".")[0]) == c]
        chstat[c] = {"mc": sum(q["k"] == "mc" for q in qs), "vf": sum(q["k"] == "vf" for q in qs),
                     "pmc": len({q["id"][1:7] for q in qs if q["k"] == "mc"}), "pvf": len({q["id"][1:7] for q in qs if q["k"] == "vf"}),
                     "p": len({q["id"][1:7] for q in qs})}
    # il «sette argomenti»: una multipla in ciascuno dei capitoli 2, 3, 5, 7, 8, 9, 10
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
    nessuna = [i for i in rmc if str(ex[i]["o"][ex[i]["a"] - 1]).lower().startswith("nessuna")]
    since = [i for i in rmc if i[1:7] >= "240612"]
    nessuna4 = [i for i in nessuna if i[1:7] >= "240612"]
    prio = {n: analisi_def.priorita(stat.get(n), ndays) for n in SECS}
    rules_json = json.loads((ROOT / "esercizi" / "content" / "prove.json").read_text(encoding="utf-8"))
    print(f"[dati] prove con il modello dei sette argomenti: {len(pat_days)} ({', '.join(day_label(d) for d in pat_days)}), ultime consecutive: {streak}")
    print(f"[dati] «Nessuna delle precedenti» giusta: {len(nessuna)}/{len(rmc)}, dal 12 giugno 2024: {len(nessuna4)}/{len(since)}")

    # ---- sezioni: testo extra dei capitoli 9 e 10
    extra = {b["id"]: b["f"] for b in A.parse(sorted((ROOT / "capitoli910" / "content").glob("sezioni-*.txt"))) if b["@"] == "sezione"}

    # ---- formule dei contenuti
    T = A.Table()

    def pg(obj, table):
        return T.portal(obj, table, sprite)

    # ---- struttura: sezioni con tutto quello che serve
    cases_of = {}                       # sezione -> gruppi [id, gemelli...] del portale
    for n in SECS:
        cases_of[n] = pt[n]["c"] if n in pt else []
    guided = set(guides)
    secs_out, cards_out, vf_out, ex_out, cs_out, open_out = {}, {}, {}, {}, {}, {}

    def put_ex(i):
        """Il quesito reale (testo, opzioni, chiave) con le formule rinumerate."""
        if i not in ex_out:
            e = ex[i]
            o = {"s": e["src"], "q": e["q"], "a": e["a"]}
            if e["k"] == "mc":
                o["o"] = e["o"]
            ex_out[i] = pg(o, tabs[i])

    def put_vf(i):
        if i not in vf_out:
            e = ex[i]
            vf_out[i] = pg({"s": e["src"], "q": e["q"], "a": e["a"], "r": e.get("res", ""), "t": e.get("trap", "")}, tabs[i])

    for c in chapters:
        for s in c["secs"]:
            n = s["n"]
            cons = [x for x in concepts if x["sec"] == n]
            for x in cons:
                for r in x["rules"]:
                    for i in r["q"]:
                        put_vf(i)
            gl = [g for g in guides if guides[g]["sec"] == n]
            for g in gl:
                put_ex(g)
            mcs = [q["id"] for q in real if q["sec"] == n and q["k"] == "mc"]
            want = 0 if not mcs else (1 if len(mcs) < 6 else 2)
            cs = []
            if len(gl) < want:                       # niente guida (o una sola): si aggiunge il caso del portale piu' frequente
                taken = set(gl)
                groups = sorted(cases_of[n], key=lambda g: -len(g))
                for g in groups:
                    if len(gl) + len(cs) >= want:
                        break
                    if taken & set(g) or ex[g[0]]["k"] != "mc" or g[0] not in real_ids:
                        continue
                    if not ex[g[0]].get("sd"):
                        continue
                    e = ex[g[0]]
                    sd = e["sd"]
                    assert len(sd["n"]) <= len(e["st"]), g[0]
                    cs.append(g[0])
                    cs_out[g[0]] = pg({"t": sd["t"], "w": sd["q"], "q": e["q"], "o": e["o"], "a": e["a"], "s": e["src"], "st": e["st"], "n": sd["n"],
                                       "res": e["res"], "r": sd["r"], "trap": e.get("trap", ""), "m": method_of(g[0]), "tw": [ex[t]["src"] for t in g[1:]]}, tabs[g[0]])
            op = [i for i, e in ex.items() if e["k"] == "open" and e["sec"] == n]
            op.sort()
            for oi in op:
                e = ex[oi]
                open_out[oi] = pg({"q": e["q"], "a": e["a"], "kc": e.get("kc", [])}, tabs[oi])
            # carte: una per regola (il quesito reale piu' recente), al massimo tre per sezione
            cards = []
            for x in cons:
                for ri, r in enumerate(x["rules"]):
                    if r["q"] and len(cards) < 3:
                        cards.append([max(r["q"]), x["id"], ri])
            cards_out[n] = cards
            b, bt = brief[n]
            x = stat.get(n)
            secs_out[n] = {
                "n": n, "ch": c["n"], "t": s["t"], "h": nolink(s["h"]), "b": pg(b, bt), "pr": prio[n],
                "x": ({"p": x["prove"], "vf": x["vf"], "mc": x["mc"]} if x else None),
                "con": [x["id"] for x in cons], "gd": gl, "cs": cs, "op": op,
                "ex": ({k: md(v) for k, v in extra[n].items()} if n in extra else None),
            }
    # il metodo si presenta la prima volta che compare una sua guida o un suo caso
    shown = set()
    for n in SECS:
        ms = []
        for g in secs_out[n]["gd"]:
            m = guides[g]["m"]
            if m not in shown:
                shown.add(m)
                ms.append(m)
        for i in secs_out[n]["cs"]:
            m = cs_out[i]["m"]
            if m not in shown:
                shown.add(m)
                ms.append(m)
        secs_out[n]["met"] = ms
    assert all(any(i in cs_out for i in secs_out[n]["cs"]) or secs_out[n]["gd"] for n in SECS if any(q["sec"] == n and q["k"] == "mc" for q in real)), "sezione con multiple ma senza esempio"

    # ---- editoriale: apertura e finale (con segnaposto @@nome@@ per le tabelle calcolate)
    def chap_table():
        rows = []
        for c in range(1, 11):
            s = chstat[c]
            t = next(x for x in chapters if x["n"] == c)
            rows.append(f'<tr><td><a href="#/c/{c}">{c}. {t["short"]}</a></td><td>{s["pmc"]} su {ndays}</td><td>{s["pvf"]} su {ndays}</td>'
                        f'<td>{s["mc"]}</td><td>{s["vf"]}</td></tr>')
        head = ('<thead><tr><th>Capitolo</th><th>Multiple in</th><th>Vero/Falso in</th><th>N. multiple</th><th>N. Vero/Falso</th></tr></thead>')
        return f'<div class="tw"><table class="two">{head}<tbody>{"".join(rows)}</tbody></table></div>'

    def top_secs():
        order = {"fondamentale": 0, "frequente": 1}
        items = sorted([n for n in SECS if prio[n] in order], key=lambda n: (order[prio[n]], -stat[n]["per"]))
        li = "".join(f'<li><a href="#/s/{n}"><b>{n}</b></a> {s["t"]} <small>({PR_LABEL[prio[n]].lower()}, in {stat[n]["prove"]} prove su {ndays})</small></li>'
                     for n in items for s in [next(s for c in chapters for s in c["secs"] if s["n"] == n)])
        return f'<ul class="sl">{li}</ul>'

    def rare_secs():
        items = [n for n in SECS if prio[n] in ("occasionale", "base")]
        li = "".join(f'<li><a href="#/s/{n}"><b>{n}</b></a> {s["t"]}</li>' for n in items for s in [next(s for c in chapters for s in c["secs"] if s["n"] == n)])
        return f'<ul class="sl">{li}</ul>'

    gens = {"capitoli": chap_table, "prime": top_secs, "rare": rare_secs}
    subs = {"nprove": str(ndays), "nfogli": "33", "nreal": str(len(rvf) + len(rmc)), "nmc": str(len(rmc)), "nvf": str(len(rvf)),
            "nessuna": str(len(nessuna)), "nessuna_pct": str(round(100 * len(nessuna) / len(rmc))),
            "nessuna4": str(len(nessuna4)), "since": str(len(since)), "nessuna4_pct": str(round(100 * len(nessuna4) / len(since))),
            "pat_n": str(len(pat_days)), "streak": str(streak), "nguide": str(len(guides)), "nconc": str(len(concepts)),
            "nrules": str(sum(len(c["rules"]) for c in concepts)), "nsec": str(len(SECS))}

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
        return [(o if isinstance(o, str) else gens[o[1]]()) for o in out]

    apertura = "".join(editorial("apertura.md"))
    finale = "".join(editorial("finale.md"))
    kit_rows = [[c.strip() for c in l.strip().strip("|").split("|")]
                for l in (ROOT / "manuale" / "content" / "kit.md").read_text(encoding="utf-8").split("\n") if l.startswith("|")][2:]
    assert all(len(r) == 2 for r in kit_rows)
    kit = [[il(a), il(b)] for a, b in kit_rows]

    # ---- render delle formule (math.js, una sola corsa) e ritocchi finali
    gd = A.render_keys(ctx.keys)
    assert gd["tokens"] == tok, "i token di math.js sono cambiati tra portale e libro"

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
            return nolink(re.sub(r"\x00M([\s\S]+?)\x00", one, obj))
        if isinstance(obj, list):
            return [inject(v) for v in obj]
        if isinstance(obj, dict):
            return {k: inject(v) for k, v in obj.items()}
        return obj

    # contenuti scritti per il libro e dai portali: qui le formule sono ancora segnaposto \x00M...\x00
    chap_out = [{"n": c["n"], "t": c["title"], "short": c["short"], "lead": c["lead"], "intro": c["intro"], "secs": [s["n"] for s in c["secs"]],
                 "sheet": [[a, b] for a, b in sheet.get(c["n"], [])], "st": chstat[c["n"]]} for c in chapters]
    data_pre = {"chap": chap_out, "sec": secs_out, "con": {c["id"]: c for c in concepts}, "gd": guides, "met": meths, "der": ders, "kit": kit,
                "apertura": apertura, "finale": finale}
    data = inject(data_pre)
    data.update({"vf": vf_out, "ex": ex_out, "cs": cs_out, "op": open_out})
    data["cards"] = cards_out
    # sezione (n) -> concetti, per le carte: le regole puntano a [id quesito, concetto, indice regola]

    # ---- parole e minuti
    items = T.items

    def words(x):
        if isinstance(x, str):
            plain = re.sub(r"<!--m(\d+)-->", lambda m: " formula " * (3 if items[int(m.group(1))][0] == "d" else 1), x)
            plain = re.sub(r"<svg[\s\S]*?</svg>", " ", plain)
            plain = re.sub(r"<[^>]+>", " ", plain)
            return len(plain.split())
        if isinstance(x, list):
            return sum(words(v) for v in x)
        if isinstance(x, dict):
            return sum(words(v) for v in x.values())
        return 0

    def sec_words(n, collapsed):
        s = data["sec"][n]
        w = words(s["b"])
        if collapsed:
            return w
        w += words(s["h"]) + (words(s["ex"]) if s["ex"] else 0)
        for cid in s["con"]:
            c = data["con"][cid]
            w += words(c["key"]) + words(c["how"])
            for r in c["rules"]:
                w += words(r["v"]) + words(r["f"]) + words(r["w"]) + sum(words(vf_out[i]["q"]) + words(vf_out[i]["r"]) for i in r["q"]) // 2
        for g in s["gd"]:
            w += words(data["gd"][g]) + words(ex_out[g])
            w += sum(words(data["der"][st["o"]]) for st in data["gd"][g]["s"] if st["o"]) // 2
        for i in s["cs"]:
            w += words(cs_out[i])
        for m in s["met"]:
            w += words(data["met"][m])
        for oi in s["op"]:
            w += words(open_out[oi]) // 2
        w += 40 * len(cards_out[n])
        return w

    for n in SECS:
        s = data["sec"][n]
        s["m"] = max(1, round(sec_words(n, False) / WPM))
        s["ms"] = max(1, round(sec_words(n, True) / WPM))
    for c in data["chap"]:
        c["m"] = round((words(c["intro"]) + words(c["lead"]) + words(c["sheet"])) / WPM)
    data["fm"] = T.items
    data["tok"] = tok
    data["ndays"] = ndays
    data["pat"] = {"n": len(pat_days), "streak": streak, "days": [day_label(d) for d in pat_days]}
    data["rules"] = {k: {"modi": v["modi"], "righe": v["righe"]} for k, v in rules_json["regole"].items()}
    data["am"] = max(1, round(words(data["apertura"]) / WPM))
    data["fim"] = max(1, round((words(data["finale"]) + words(data["kit"])) / WPM))
    blob = json.dumps(data, ensure_ascii=True, separators=(",", ":")).replace("<", "\\u003c")

    paths = "".join(f'<path id="{k}" d="{v}"/>' for k, v in sorted(T.paths.items()))
    glyphs = ('<svg id="mj-glyphs" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false" '
              'style="position:absolute;width:0;height:0;overflow:hidden"><defs>' + paths + "</defs></svg>")
    page = (HERE / "page.html").read_text(encoding="utf-8")
    css = (ROOT / "guida" / "style.css").read_text(encoding="utf-8") + "\n" + (HERE / "style.css").read_text(encoding="utf-8")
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
    (dist / "libro.html").write_text(page)
    full = ('<!doctype html>\n<html lang="it">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n</head>\n<body>\n' + page + "\n</body>\n</html>\n")
    (dist / "index.html").write_text(full)
    wtot = sum(sec_words(n, False) for n in SECS)
    print(f"libro/dist: {len(page) // 1024} KB, {len(SECS)} sezioni, {len(concepts)} concetti ({sum(len(c['rules']) for c in concepts)} regole), "
          f"{len(guides)} guide, {sum(len(v) for v in [data['cs']])} casi del portale, {len(ders)} derivazioni, {len(open_out)} domande aperte, "
          f"{sum(len(v) for v in cards_out.values())} carte, {len(T.items)} formule, ~{wtot} parole")
    low = lambda n: data["sec"][n]["pr"] in ("occasionale", "base")  # noqa: E731
    full = sum(data["sec"][n]["m"] for n in SECS) + sum(c["m"] for c in data["chap"]) + data["am"] + data["fim"]
    ess = sum(data["sec"][n]["ms"] if low(n) else data["sec"][n]["m"] for n in SECS) + sum(c["m"] for c in data["chap"]) + data["am"] + data["fim"]
    print(f"[tempi] lettura completa ~{full} min, essenziale ~{ess} min, apertura {data['am']} min, ultimo giorno {data['fim']} min")
    for c in data["chap"]:
        print(f"   cap {c['n']}: {sum(data['sec'][n]['m'] for n in c['secs']) + c['m']} min")


if __name__ == "__main__":
    main()
