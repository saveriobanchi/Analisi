"""Statistiche sugli appelli reali per la pagina della strategia.

Legge i quesiti reali da esercizi/content (quelli con 'src: <data>, fila X, n. N'), li raggruppa per foglio e per
ricetta (gruppi di sezioni che si risolvono con lo stesso procedimento) e calcola frequenze, distribuzione delle
risposte e l'ordine in cui conviene imparare le ricette.
"""
import collections
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MONTHS = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto", "settembre",
          "ottobre", "novembre", "dicembre"]

# ricetta: (id, nome, sezioni)
RECIPES = [
    ("potenze", "Insieme di convergenza di una serie di potenze", ["10.4"]),
    ("potenziale", "Potenziale e lavoro di un campo conservativo", ["7.1", "7.2"]),
    ("somiglianza", "Equazioni del secondo ordine e risonanza", ["9.4", "9.5"]),
    ("hessiana", "Punti critici e test dell'Hessiana", ["3.2", "3.3"]),
    ("irrot", "Irrotazionale, parametri e domini", ["7.3"]),
    ("normali", "Domini normali e integrali doppi", ["5.1", "5.2"]),
    ("polari", "Integrali in coordinate polari", ["5.3"]),
    ("implicazioni", "Continua, derivabile, differenziabile", ["2.3", "2.4"]),
    ("tratti", "Funzione definita a tratti nell'origine", ["2.6"]),
    ("direzionali", "Derivate direzionali e piano tangente", ["2.1", "2.2", "2.5"]),
    ("curve", "Curve: lunghezza, prima specie, baricentro", ["6.1", "6.2", "6.3"]),
    ("primo", "Equazioni del primo ordine", ["9.1", "9.2", "9.3"]),
    ("fermat", "Estremi: definizioni e punti critici senza Hessiana", ["3.1"]),
    ("limiti", "Limiti e continuità", ["1.1", "1.2", "1.3", "1.4", "1.5", "1.6", "1.7"]),
    ("numeriche", "Serie numeriche", ["10.1", "10.2", "10.3", "10.5"]),
    ("dubbi", "Casi dubbi, valori assoluti, estremi assoluti", ["3.4", "3.5"]),
    ("superfici", "Superfici, integrali di superficie e flussi", ["8.1", "8.2", "8.3", "8.4", "8.5"]),
    ("composte", "Composte, derivate lungo curve, operatori", ["2.7", "4.1", "4.2", "4.3", "4.4", "4.5"]),
    ("simmetrie", "Simmetrie, baricentri, integrali tripli", ["5.4", "5.5", "5.6"]),
    ("green", "Green e flusso nel piano", ["7.4"]),
]
SEC2R = {s: i for i, (_, _, secs) in enumerate(RECIPES) for s in secs}


def paper_of(src):
    m = re.match(r"(esempio )?(\d+ )?(\w+) (\d{4})(?:, fila ([A-Z0-9]))?, n\. (\d+)", src or "")
    if not m:
        return None
    day = int(m.group(2) or 28)
    mon = MONTHS.index(m.group(3)) + 1
    fila = (m.group(5) or "").lower()
    pid = f"{m.group(4)}-{mon:02d}-{day:02d}" + (f"-{fila}" if fila else "")
    label = src.rsplit(", n.", 1)[0]
    return pid, label[0].upper() + label[1:], int(m.group(6))


def load():
    out = []
    for f in sorted((ROOT / "esercizi" / "content").glob("*.txt")):
        if f.name in ("teoria.txt", "aperte.txt"):
            continue
        cur = None
        for line in f.read_text(encoding="utf-8").split("\n"):
            if line.startswith("#"):
                continue
            m = re.match(r"^@ex\s+(\S+)", line)
            if m:
                cur = {"id": m.group(1), "O": []}
                out.append(cur)
                continue
            if cur is None:
                continue
            m = re.match(r"^(ch|sec|src|t|k|A|O):\s*(.*)$", line)
            if m:
                if m.group(1) == "O":
                    cur["O"].append(m.group(2).strip())
                elif m.group(1) not in cur:
                    cur[m.group(1)] = m.group(2).strip()
    return [q for q in out if paper_of(q.get("src"))]


def compute(verbose=False):
    rules = json.loads((ROOT / "esercizi" / "content" / "prove.json").read_text(encoding="utf-8"))
    qs = load()
    papers = collections.OrderedDict()
    for q in sorted(qs, key=lambda q: (paper_of(q["src"])[0], paper_of(q["src"])[2])):
        pid, label, n = paper_of(q["src"])
        p = papers.setdefault(pid, {"id": pid, "l": label, "q": []})
        assert n == len(p["q"]) + 1, (pid, n)
        r = SEC2R[q["sec"]]
        p["q"].append({"id": q["id"], "k": q["k"], "r": r, "t": q["t"]})
    for pid, p in papers.items():
        key = rules["date"].get(pid) or rules["date"].get(pid[:10])
        p["era"] = key
    day = lambda pid: pid[:10]  # noqa: E731
    days = collections.OrderedDict()
    for pid in papers:
        days.setdefault(day(pid), []).append(pid)

    # frequenza per ricetta: in quanti appelli compare, quanti quesiti per appello (file dello stesso giorno mediate)
    stats = []
    for i, (rid, name, secs) in enumerate(RECIPES):
        app = sum(1 for d, ps in days.items() if any(q["r"] == i for p in ps for q in papers[p]["q"]))
        per = sum(sum(1 for q in papers[p]["q"] if q["r"] == i) / len(ps) for d, ps in days.items() for p in ps) / len(days)
        vf = sum(1 for q in qs if SEC2R[q["sec"]] == i and q["k"] == "vf")
        mc = sum(1 for q in qs if SEC2R[q["sec"]] == i and q["k"] == "mc")
        stats.append({"id": rid, "n": name, "secs": secs, "app": app, "per": round(per, 2), "vf": vf, "mc": mc})

    # risposte giuste: Vero/Falso e posizione nelle multiple
    vf_true = sum(1 for q in qs if q["k"] == "vf" and q["A"] == "V")
    vf_all = sum(1 for q in qs if q["k"] == "vf")
    mcs = [q for q in qs if q["k"] == "mc"]
    none_right = sum(1 for q in mcs if int(q["A"]) == len(q["O"]))
    pos = collections.Counter((len(q["O"]), int(q["A"])) for q in mcs)

    def score(sel, p, acc=1.0, pts=((2, -1), (3, -1))):
        s = 0.0
        for q in papers[p]["q"]:
            if q["r"] in sel:
                plus, minus = pts[0] if q["k"] == "vf" else pts[1]
                s += acc * plus + (1 - acc) * minus
        return s

    def passed(sel, acc):
        return sum(1 for p in papers if score(sel, p, acc) >= 16)

    # ordine goloso: a ogni passo la ricetta che fa superare più fogli (precisione 85%), a parità i punti medi
    order, sel = [], set()
    while len(order) < len(RECIPES):
        best = max((i for i in range(len(RECIPES)) if i not in sel),
                   key=lambda i: (passed(sel | {i}, 0.85), sum(score(sel | {i}, p, 0.85) for p in papers)))
        sel.add(best)
        order.append(best)
        if verbose:
            print(f"{len(order):2d} {RECIPES[best][1]:52s} fogli superati {passed(sel, 1.0):2d} (100%) {passed(sel, 0.85):2d} (85%)"
                  f"  media {sum(score(sel, p) for p in papers) / len(papers):.1f}")
    four = [q for q in mcs if len(q["O"]) == 4]
    five = [q for q in mcs if len(q["O"]) == 5]
    answers = {"vfTrue": vf_true, "vf": vf_all,
               "four": len(four), "fourNone": sum(1 for q in four if q["A"] == "4"),
               "five": len(five), "fiveNone": sum(1 for q in five if q["A"] == "5")}
    sheets = [{"id": p["id"], "l": p["l"], "era": p["era"], "q": [[q["k"], q["r"], q["id"]] for q in p["q"]]}
              for p in sorted(papers.values(), key=lambda p: p["id"], reverse=True)]
    return {"recipes": stats, "order": order, "sheets": sheets, "answers": answers, "days": len(days)}


if __name__ == "__main__":
    d = compute(verbose=True)
    print(json.dumps(d["answers"]), d["days"], "appelli,", len(d["sheets"]), "fogli")
