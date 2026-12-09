"""Analisi dei 33 fogli reali per sezione del programma.

Per ogni sezione (1.1 ... 10.5): quanti quesiti reali, Vero/Falso e multiple, in quante delle 19 prove compare,
l'ultima volta che è uscita, quanti quesiti per prova pesa. Poi i pesi per capitolo, la posizione dei quesiti nel
foglio e la mappa dei 16 punti. Riusa strategia/analisi.py per leggere i quesiti reali.
"""
import collections
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "strategia"))
import analisi  # noqa: E402


def sezioni():
    qs = analisi.load()
    prove = {}                                   # id prova -> quesiti
    for q in qs:
        pid, label, n = analisi.paper_of(q["src"])
        prove.setdefault(pid, {"l": label, "q": []})["q"].append((n, q))
    giorni = collections.OrderedDict()
    for pid in sorted(prove):
        giorni.setdefault(pid[:10], []).append(pid)
    ndays = len(giorni)
    out = {}
    for q in qs:
        s = q["sec"]
        pid, label, n = analisi.paper_of(q["src"])
        r = out.setdefault(s, {"n": 0, "vf": 0, "mc": 0, "giorni": set(), "pos": []})
        r["n"] += 1
        r[q["k"]] += 1
        r["giorni"].add(pid[:10])
        r["pos"].append(n)
    for s, r in out.items():
        # quesiti per prova: le file dello stesso giorno contano una volta (media tra le file)
        per = 0.0
        for d, ps in giorni.items():
            for p in ps:
                per += sum(1 for _, q in prove[p]["q"] if q["sec"] == s) / len(ps)
        r["per"] = round(per / ndays, 3)
        r["prove"] = len(r["giorni"])
        r["ultima"] = max(r["giorni"])
        r["giorni"] = sorted(r["giorni"])
    return out, ndays, giorni


def capitoli(sez, ndays, giorni):
    ch = collections.defaultdict(lambda: {"n": 0, "per": 0.0, "giorni": set()})
    for s, r in sez.items():
        c = ch[int(s.split(".")[0])]
        c["n"] += r["n"]
        c["per"] += r["per"]
        c["giorni"].update(r["giorni"])
    return {c: {"n": v["n"], "per": round(v["per"], 2), "prove": len(v["giorni"])} for c, v in sorted(ch.items())}


def priorita(r, ndays):
    """Etichetta di priorità dalla frequenza (in quante prove compare, su 19) e dalla recenza."""
    if not r:
        return "base"
    p = r["prove"] / ndays
    if p >= 0.7 or r["per"] >= 0.6:
        return "fondamentale"
    if p >= 0.4 or r["per"] >= 0.25:
        return "frequente"
    return "occasionale"


def mappa16():
    """Quante multiple (3 punti) servono, dato un certo numero di Vero/Falso giusti (2 punti), per arrivare a 16
    senza errori; e il margine: ogni errore costa un punto in più del guadagno mancato."""
    rows = []
    for v in range(0, 7):
        for m in range(0, 8):
            if 2 * v + 3 * m >= 16:
                rows.append((v, m))
                break
    return rows


if __name__ == "__main__":
    sez, nd, giorni = sezioni()
    ch = capitoli(sez, nd, giorni)
    print(nd, "giorni;", sum(r["n"] for r in sez.values()), "quesiti")
    print("capitoli:", json.dumps(ch))
    for s in sorted(sez, key=lambda s: tuple(map(int, s.split(".")))):
        r = sez[s]
        print(f"{s:5s} n={r['n']:2d} vf={r['vf']:2d} mc={r['mc']:2d} prove={r['prove']:2d}/{nd} per={r['per']:.2f} ultima={r['ultima']} {priorita(r, nd)}")
    # posizione nel foglio: capitolo per numero di domanda
    pos = collections.defaultdict(collections.Counter)
    for s, r in sez.items():
        for n in r["pos"]:
            pos[n][int(s.split(".")[0])] += 1
    for n in sorted(pos):
        print("domanda", n, dict(sorted(pos[n].items())))
