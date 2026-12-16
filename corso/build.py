#!/usr/bin/env python3
"""Verso il 13 gennaio: un portale che cresce un giorno alla volta.

Ogni giorno del piano ha due cose:
  - una simulazione di 13 quesiti reali, con la forma e il punteggio del compito (6 Vero/Falso, 7 multiple, massimo 27);
  - una lezione di teoria su un solo argomento, a passi.
Piu' la lettura del compito del 16 dicembre 2026 (analisi-1612.md) e il piano dei 27 giorni (piano.txt).

Come si aggiunge un giorno: si crea corso/content/gNN/ con sim.txt e teoria.md e si rilancia questo script.
I giorni senza cartella restano nel calendario come «in arrivo», senza fingere che esistano.

Non inventa dati: i quesiti e le soluzioni vengono dal banco dei quesiti reali (esercizi/dist), le formule da tools/math.js.
Uscita: corso/dist, tutto ASCII.
"""
import importlib.util
import json
import math
import re
import sys
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "strategia"))
sys.path.insert(0, str(ROOT / "manuale"))

START = date(2026, 12, 17)      # giorno 1
EXAM = date(2027, 1, 13)        # lo scritto
NDAYS = 27                      # dal 17 dicembre al 12 gennaio
THRESHOLD = 16
PTS = {"vf": (1, -1), "mc": (3, -1)}


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


A = _load("allenamento_build", ROOT / "allenamento" / "build.py")
G, analisi, DIST = A.G, A.analisi, A.DIST
GI = _load("giorno_build", ROOT / "giorno" / "build.py")          # solo per boot(): token e glifi del portale degli esercizi


def score(kind, tua, giusta):
    """Punteggio del compito: V/F +1 / -1 / 0, multiple +3 / -1 / 0."""
    if tua in ("", None):
        return 0
    return PTS[kind][0] if str(tua) == str(giusta) else PTS[kind][1]


# ------------------------------------------------------------------ figura: il dominio della domanda 11 e la sua immagine in polari
def fig_polari():
    ox, oy, r1, r2 = 44, 198, 56, 150
    P = lambda r, a: (ox + r * math.cos(a), oy - r * math.sin(a))  # noqa: E731
    a1, a2 = math.pi / 4, math.pi / 2
    i1, o1, o2, i2 = P(r1, a1), P(r2, a1), P(r2, a2), P(r1, a2)
    f = lambda p: f"{p[0]:.1f} {p[1]:.1f}"  # noqa: E731
    sector = f"M{f(i1)}L{f(o1)}A{r2} {r2} 0 0 0 {f(o2)}L{f(i2)}A{r1} {r1} 0 0 1 {f(i1)}Z"
    rx0, ry0 = 360, oy                     # origine del piano (rho, theta)
    x1, x2 = rx0 + 40, rx0 + 130           # rho = 1 e rho = e^2
    y1, y2 = ry0 - 62, ry0 - 124           # theta = pi/4 e pi/2
    return (
        '<svg class="fgs" viewBox="0 0 540 236" role="img" aria-label="Il settore di corona della domanda 11 nel piano x y e il rettangolo corrispondente nel piano rho theta">'
        f'<path class="f-ax" d="M{ox} {oy}H{ox + 168}M{ox} {oy}V{oy - 176}"/>'
        f'<path class="f-ah" d="M{ox + 168} {oy - 4}L{ox + 176} {oy}L{ox + 168} {oy + 4}ZM{ox - 4} {oy - 168}L{ox} {oy - 176}L{ox + 4} {oy - 168}Z"/>'
        f'<path class="f-sec" d="{sector}"/>'
        f'<path class="f-dash" d="M{ox} {oy}L{o1[0]:.1f} {o1[1]:.1f}"/>'
        f'<text x="{ox + 184}" y="{oy + 5}">x</text><text x="{ox - 4}" y="{oy - 184}" text-anchor="end">y</text>'
        f'<text x="{ox - 8}" y="{oy - r1 + 5}" text-anchor="end">1</text><text x="{ox - 8}" y="{oy - r2 + 5}" text-anchor="end">e²</text>'
        f'<text x="{o1[0] + 8:.1f}" y="{o1[1] + 5:.1f}">θ = π/4</text>'
        f'<text class="f-d" x="{P(100, math.radians(67))[0]:.1f}" y="{P(100, math.radians(67))[1] + 5:.1f}" text-anchor="middle">D</text>'
        '<path class="f-arr" d="M236 120H318M310 114L318 120L310 126"/><text x="277" y="108" text-anchor="middle">polari</text>'
        f'<path class="f-ax" d="M{rx0} {ry0}H{rx0 + 170}M{rx0} {ry0}V{ry0 - 176}"/>'
        f'<path class="f-ah" d="M{rx0 + 162} {ry0 - 4}L{rx0 + 170} {ry0}L{rx0 + 162} {ry0 + 4}ZM{rx0 - 4} {ry0 - 168}L{rx0} {ry0 - 176}L{rx0 + 4} {ry0 - 168}Z"/>'
        f'<rect class="f-sec" x="{x1}" y="{y2}" width="{x2 - x1}" height="{y1 - y2}"/>'
        f'<path class="f-dash" d="M{x1} {ry0}V{y1}M{rx0} {y1}H{x1}M{x2} {ry0}V{y2}M{rx0} {y2}H{x2}"/>'
        f'<text x="{x1}" y="{ry0 + 20}" text-anchor="middle">1</text><text x="{x2}" y="{ry0 + 20}" text-anchor="middle">e²</text>'
        f'<text x="{rx0 - 8}" y="{y1 + 5}" text-anchor="end">π/4</text><text x="{rx0 - 8}" y="{y2 + 5}" text-anchor="end">π/2</text>'
        f'<text x="{rx0 + 188}" y="{ry0 + 5}">ρ</text><text x="{rx0 - 4}" y="{ry0 - 184}" text-anchor="end">θ</text>'
        '</svg>'
    )


# ------------------------------------------------------------------ figura: un punto interno, uno di frontiera e uno esterno
def fig_topologia():
    cx, cy, R = 150, 115, 85                         # il disco E
    ang = math.radians(20)
    qx, qy = cx + R * math.cos(ang), cy - R * math.sin(ang)   # punto di frontiera sulla circonferenza
    return (
        '<svg class="fgs" viewBox="0 0 400 240" role="img" aria-label="Un disco con un punto interno, uno di frontiera e uno esterno, ciascuno con la sua palla">'
        f'<circle class="f-sec" cx="{cx}" cy="{cy}" r="{R}"/>'
        f'<circle class="f-dash" cx="125" cy="105" r="32"/><circle class="f-pt" cx="125" cy="105" r="3.6"/>'
        '<text x="125" y="160" text-anchor="middle">interno</text>'
        f'<circle class="f-dash" cx="{qx:.1f}" cy="{qy:.1f}" r="34"/><circle class="f-pt" cx="{qx:.1f}" cy="{qy:.1f}" r="3.6"/>'
        f'<text x="{qx + 42:.1f}" y="{qy - 28:.1f}">di frontiera</text>'
        '<circle class="f-dash" cx="320" cy="180" r="30"/><circle class="f-pt" cx="320" cy="180" r="3.6"/>'
        '<text x="320" y="226" text-anchor="middle">esterno</text>'
        '<text class="f-d" x="176" y="76" text-anchor="middle">E</text>'
        '</svg>'
    )


FIGURES = {"polari": fig_polari, "topologia": fig_topologia}


# ------------------------------------------------------------------ lettura dei file di contenuto
def read_fields(lines, allowed=None):
    """Righe 'chiave: valore' in testa a un blocco. Restituisce (campi, righe rimaste)."""
    out, i = {}, 0
    while i < len(lines):
        m = re.match(r"^([a-z0-9]+):\s?(.*)$", lines[i])
        if not m:
            break
        if allowed is not None and m.group(1) not in allowed:
            sys.exit(f"campo sconosciuto '{m.group(1)}'")
        out[m.group(1)] = m.group(2).strip()
        i += 1
    return out, lines[i:]


CUSTOM = {"perche": "Perché", "attenzione": "Attenzione", "ricorda": "Da ricordare", "controllo": "Controllo", "esame": "All’esame"}
G_BOX = {"def", "thm", "ex", "exam"}


def main():
    tok, _pt, sprite = GI.boot()
    ctx = G.Ctx()
    il = lambda s: G.inline(s, ctx)  # noqa: E731
    md = lambda s: G.blocks(s.split("\n"), ctx)  # noqa: E731
    T = A.Table()
    pg = lambda obj, table: T.portal(obj, table, sprite)  # noqa: E731

    # ---------------------------------------------------------------- il banco dei quesiti reali
    ex, tabs = {}, {}
    for c in range(1, 11):
        d = json.loads((DIST / "data" / f"c{c:02d}.json").read_text(encoding="utf-8"))
        for e in d["x"]:
            ex[e["id"]] = e
            tabs[e["id"]] = d["m"]
    real = analisi.load()
    real_ids = {q["id"] for q in real}
    assert len(real) == 417

    # statistiche vere sul programma, usate dalla pagina del 16 dicembre
    sheets = {}
    for q in real:
        sheets.setdefault(q["id"][1:7], {}).setdefault(q["id"][7], []).append(q)
    days_all = sorted(sheets)
    PAT = {2, 3, 5, 7, 8, 9, 10}
    mc_chs = lambda v: [int(q["sec"].split(".")[0]) for q in v if q["k"] == "mc"]  # noqa: E731
    pat = [d for d in days_all if all(len(mc_chs(v)) == 7 and set(mc_chs(v)) == PAT for v in sheets[d].values())]
    streak = 0
    for d in reversed(days_all):
        if d in pat:
            streak += 1
        else:
            break
    mc_tripli = sum(1 for q in real if q["k"] == "mc" and q["sec"] in ("5.4", "5.5"))
    mc_curve_recent = sum(1 for d in days_all[-streak:] for v in sheets[d].values() for q in v if q["k"] == "mc" and q["sec"].startswith("6."))
    assert streak >= 5 and mc_tripli == 0 and mc_curve_recent == 0, (streak, mc_tripli, mc_curve_recent)

    # le sezioni del programma (per controllare il piano)
    prog_list = [m.group(1) for p in sorted((ROOT / "guida" / "content").glob("[0-9][0-9]-*.md"))
                 for m in re.finditer(r"^##\s+(\d+\.\d+)\s", p.read_text(encoding="utf-8"), re.M)]
    prog = set(prog_list)
    assert len(prog_list) == len(prog) == 52, len(prog_list)

    bank_ids = []

    def bank_need(i):
        assert i in ex and i in real_ids, f"{i} non e' un quesito reale"
        if i not in bank_ids:
            bank_ids.append(i)

    def bank_item(i):
        e = ex[i]
        sd = e["sd"]
        obj = {"id": i, "k": e["k"], "ch": int(e["sec"].split(".")[0]), "sec": e["sec"], "src": e["src"], "t": sd["t"], "q": e["q"],
               "o": e.get("o", []), "a": e["a"], "idea": e.get("idea", ""), "st": e["st"], "n": sd["n"], "res": e["res"], "r": sd["r"],
               "rec": sd["q"], "tr": e.get("trap", "")}
        assert len(obj["st"]) == len(obj["n"]), i
        return pg(obj, tabs[i])

    # ---------------------------------------------------------------- blocchi di testo con riquadri propri
    def body_html(text):
        """Markdown del manuale, piu' i riquadri :::perche :::attenzione :::ricorda :::controllo :::esame :::figura :::quesito :::prova/:::risposta."""
        lines, out, chunk, i = text.split("\n"), [], [], 0
        pending = None

        def flush():
            nonlocal chunk
            if "".join(chunk).strip():
                out.append(md("\n".join(chunk)))
            chunk = []

        while i < len(lines):
            m = re.match(r"^:::(\w+)\s*(.*)$", lines[i])
            if not m:
                chunk.append(lines[i])
                i += 1
                continue
            kind, arg = m.group(1), m.group(2).strip()
            depth, j, body = 1, i + 1, []
            while j < len(lines):
                if re.match(r"^:::\w", lines[j]):
                    depth += 1
                elif lines[j].strip() == ":::":
                    depth -= 1
                    if depth == 0:
                        break
                body.append(lines[j])
                j += 1
            assert j < len(lines), f"riquadro :::{kind} non chiuso"
            if kind in G_BOX:                                  # riquadri del manuale: restano nel blocco
                chunk.extend(lines[i:j + 1])
            elif kind in CUSTOM:
                flush()
                out.append(f'<div class="bx {kind}"><p class="bxh">{CUSTOM[kind]}</p>{md(chr(10).join(body))}</div>')
            elif kind == "figura":
                flush()
                assert arg in FIGURES, arg
                cap = md("\n".join(body)) if body else ""
                out.append(f'<figure class="fig">{FIGURES[arg]()}<figcaption>{cap}</figcaption></figure>')
            elif kind == "quesito":
                flush()
                bank_need(arg)
                out.append(f'<div class="rq" data-q="{arg}"></div>')
            elif kind == "prova":
                flush()
                pending = md("\n".join(body))
            elif kind == "risposta":
                flush()
                assert pending is not None, ":::risposta senza :::prova"
                out.append(f'<div class="prova"><div class="pq">{pending}</div><details class="rv"><summary>Mostra la risposta</summary><div class="pa">{md(chr(10).join(body))}</div></details></div>')
                pending = None
            else:
                sys.exit(f"riquadro sconosciuto :::{kind}")
            i = j + 1
        assert pending is None, ":::prova senza :::risposta"
        flush()
        return "".join(out)

    # ---------------------------------------------------------------- il piano
    plan = []
    for ln, line in enumerate((HERE / "content" / "piano.txt").read_text(encoding="utf-8").split("\n"), 1):
        if not line.strip() or line.startswith("#"):
            continue
        n, tp, title, secs, note = [x.strip() for x in line.split("|", 4)]
        n = int(n)
        assert n == len(plan) + 1 and tp in ("t", "r"), f"piano.txt:{ln}"
        secs = secs.split()
        assert all(s in prog for s in secs), f"piano.txt:{ln}: sezione inesistente in {secs}"
        plan.append({"n": n, "tp": tp, "t": il(title), "secs": secs, "note": il(note), "d": (START + timedelta(days=n - 1)).isoformat()})
    assert len(plan) == NDAYS and plan[-1]["d"] == "2027-01-12"
    # il primo giro: i giorni con una lezione nuova, messi in fila, sono le 52 sezioni del manuale una volta sola e nell'ordine del programma
    first_round = [s for d in plan if d["tp"] == "t" for s in d["secs"]]
    assert first_round == prog_list, "il piano non segue l'ordine del programma"
    assert [d["tp"] for d in plan] == ["t"] * 21 + ["r"] * 6, "ventuno giorni di lezione e sei di ripasso"
    assert (EXAM - START).days == NDAYS

    # ---------------------------------------------------------------- il compito del 16 dicembre
    qs = []
    text = (HERE / "content" / "analisi-1612.md").read_text(encoding="utf-8")
    for chunk in re.split(r"^@q ", text, flags=re.M)[1:]:
        head, _, rest = chunk.partition("\n")
        n = int(head.strip())
        hdr, body = rest.split("\n---\n", 1)
        f, left = read_fields(hdr.split("\n"))
        assert not "".join(left).strip(), f"domanda {n}: righe non riconosciute"
        kind = f["tipo"]
        giusta = f["giusta"]
        tua = f.get("tua", "")
        o = [il(f[f"o{k}"]) for k in range(1, 5) if f.get(f"o{k}")] if kind == "mc" else []
        assert kind in ("vf", "mc") and (kind == "vf" or len(o) == 4), n
        assert giusta in (("V", "F") if kind == "vf" else ("1", "2", "3", "4")), n
        assert tua in ("", "V", "F", "1", "2", "3", "4"), n
        p = score(kind, tua, giusta)
        qs.append({"n": n, "k": kind, "ch": int(f["cap"]), "tema": il(f["tema"]), "q": il(f["testo"]), "o": o, "tua": tua, "giusta": giusta,
                   "p": p, "st": "nd" if tua == "" else ("ok" if p > 0 else "ko"), "day": int(f["giorno"]), "h": body_html(body.strip())})
    assert [q["n"] for q in qs] == list(range(1, 14))
    assert [q["k"] for q in qs] == ["vf"] * 6 + ["mc"] * 7
    tot = sum(q["p"] for q in qs)
    cnt = {s: sum(1 for q in qs if q["st"] == s) for s in ("ok", "ko", "nd")}
    assert (tot, cnt) == (13, {"ok": 8, "ko": 3, "nd": 2}), (tot, cnt)         # 4 V/F giusti + 4 multiple giuste x3 - 3 sbagliate
    # con la 11 giusta (da -1 a +3) e la 3 lasciata in bianco (da -1 a 0): 13 + 4 + 1
    what_if = tot + (PTS["mc"][0] - PTS["mc"][1]) + (0 - PTS["vf"][1])
    assert what_if == 18
    assert all(1 <= q["day"] <= NDAYS for q in qs)
    ana = {"q": qs, "tot": tot, "cnt": cnt, "whatif": what_if, "max": 27, "thr": THRESHOLD}

    # ---------------------------------------------------------------- i giorni costruiti
    days = {}
    for gd in sorted((HERE / "content").glob("g[0-9][0-9]")):
        n = int(gd.name[1:])
        assert 1 <= n <= NDAYS, gd.name
        d = {"n": n}
        sp = gd / "sim.txt"
        if sp.exists():
            f, left = read_fields(sp.read_text(encoding="utf-8").split("\n"), {"titolo", "forma", "vf", "mc"})
            vf, mc = f["vf"].split(), f["mc"].split()
            assert len(vf) == 6 and len(mc) == 7 and len(set(vf + mc)) == 13, f"{gd.name}/sim.txt: servono 6 Vero/Falso e 7 multiple diverse"
            for i in vf:
                bank_need(i)
                assert ex[i]["k"] == "vf", i
            for i in mc:
                bank_need(i)
                assert ex[i]["k"] == "mc" and len(ex[i]["o"]) == 4, i      # quattro opzioni, come i fogli recenti
            d["sim"] = {"t": il(f["titolo"]), "forma": il(f["forma"]), "ids": vf + mc}
        tp = gd / "teoria.md"
        if tp.exists():
            txt = tp.read_text(encoding="utf-8")
            head, _, rest = txt.partition("\n## ")
            f, left = read_fields(head.split("\n"), {"titolo", "sezioni", "minuti", "dopo", "parte"})
            assert not "".join(left).strip(), f"{gd.name}/teoria.md: righe non riconosciute in testa"
            steps = []
            for chunk in re.split(r"^## ", "## " + rest, flags=re.M)[1:]:
                t, _, b = chunk.partition("\n")
                steps.append({"t": il(t.strip()), "h": body_html(b.strip())})
            assert 6 <= len(steps) <= 12, f"{gd.name}: {len(steps)} passi"
            secs = f["sezioni"].split()
            assert all(s in prog for s in secs) and secs == plan[n - 1]["secs"][:len(secs)], (gd.name, secs)
            d["th"] = {"t": il(f["titolo"]), "secs": secs, "min": int(f["minuti"]), "dopo": il(f["dopo"]), "parte": il(f["parte"]), "steps": steps}
        days[str(n)] = d
    assert "1" in days and "sim" in days["1"] and "th" in days["1"]

    bank = {i: bank_item(i) for i in bank_ids}

    # ---------------------------------------------------------------- formule: una sola corsa di math.js
    pre = {"plan": plan, "ana": ana, "days": days, "bank": bank}
    gd_ = A.render_keys(ctx.keys)
    assert gd_["tokens"] == tok, "i token di math.js sono cambiati"

    def inject(obj):
        if isinstance(obj, str):
            def one(m):
                sv = gd_["items"][m.group(1)]
                if m.group(1).startswith("D:"):
                    e = ["d", sv]
                else:
                    va = re.match(r"^<svg style='vertical-align:([-\d.]+ex)'", sv)
                    e = ["i", va.group(1) if va else "0", sv]
                return f"<!--m{T.put(e, gd_['glyphs'])}-->"
            return re.sub(r"\x00M([\s\S]+?)\x00", one, obj)
        if isinstance(obj, list):
            return [inject(v) for v in obj]
        if isinstance(obj, dict):
            return {k: inject(v) for k, v in obj.items()}
        return obj
    data = inject(pre)
    data["fm"] = T.items
    data["tok"] = tok
    data["start"], data["exam"] = START.isoformat(), EXAM.isoformat()
    data["st"] = {"streak": streak, "thr": THRESHOLD, "ndays": NDAYS, "pts": PTS}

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
    (dist / "corso.html").write_text(page)
    full = ('<!doctype html>\n<html lang="it">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n</head>\n<body>\n' + page + "\n</body>\n</html>\n")
    (dist / "index.html").write_text(full)
    nsol = sum(len(b["st"]) for b in bank.values())
    print(f"corso/dist: {len(page) // 1024} KB, {len(plan)} giorni nel piano, {len(days)} costruiti, {len(bank)} quesiti reali nel banco ({nsol} passi), "
          f"{len(T.items)} formule")
    print(f"16 dicembre: {tot}/27 ({cnt}), con due correzioni {what_if}; ultimi {streak} appelli con lo schema 2-3-5-7-8-9-10; multiple sui tripli: {mc_tripli}")


if __name__ == "__main__":
    main()
