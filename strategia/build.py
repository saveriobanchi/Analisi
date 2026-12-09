"""Costruisce strategia/dist/strategia.html: la pagina del piano di studio per lo scritto.

Unisce le statistiche sugli appelli reali (analisi.py), i testi delle ricette e il kit dei controesempi (ricette.py)
e gli identificativi degli esercizi del portale (esercizi/dist/esercizi.html, per i collegamenti #es-<id>).
"""
import json
import re
from pathlib import Path

import analisi
import ricette

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def portal_meta():
    html = (ROOT / "esercizi" / "dist" / "esercizi.html").read_text(encoding="utf-8")
    m = re.search(r'"meta":(\[.*?\])', html)
    return json.loads(m.group(1))


def portal_sections():
    """Nome di ogni punto e numero di casi guidati (percorso di studio) letti dal portale."""
    html = (ROOT / "esercizi" / "dist" / "esercizi.html").read_text(encoding="utf-8")
    dec = json.JSONDecoder()
    names, _ = dec.raw_decode(html[html.index('"st":') + 5:])
    paths, _ = dec.raw_decode(html[html.index('"pt":') + 5:])
    return names, {k: (len(v["c"]), len(v.get("u", []))) for k, v in paths.items()}


def main():
    d = analisi.compute()
    meta = portal_meta()
    names, ncase = portal_sections()
    real_by_sec = {}
    for q in analisi.load():
        real_by_sec[q["sec"]] = real_by_sec.get(q["sec"], 0) + 1
    real = {q["id"] for sh in d["sheets"] for q in [{"id": x[2]} for x in sh["q"]]}
    ids = {e["i"] for e in meta}
    missing = real - ids
    assert not missing, f"quesiti reali assenti dal portale: {sorted(missing)[:5]}"

    sheet_of = {}
    for sh in d["sheets"]:
        for k, r, i in sh["q"]:
            sheet_of[i] = sh
    recipes = []
    for i, st in enumerate(d["recipes"]):
        secs = st["secs"]
        new = [e for e in meta if e["s"] in secs and e["i"] not in real and e["k"] in ("vf", "mc")]
        new.sort(key=lambda e: (secs.index(e["s"]), e["i"]))
        # un quesito vero del 2023 o del 2024, il più vecchio: i fogli dal 2025 restano per la fase a tempo
        olds = sorted((sh["id"], n, x[2]) for sh in d["sheets"] for n, x in enumerate(sh["q"])
                      if x[1] == i and sh["id"] < "2025")
        old = olds[0][2] if olds else None
        perc = [{"s": sec, "n": names[sec], "c": ncase[sec][0], "u": ncase[sec][1], "r": real_by_sec.get(sec, 0)} for sec in secs]
        txt = ricette.TEXT[st["id"]]
        assert len(txt["passi"]) >= 3, st["id"]
        recipes.append({
            **{k: st[k] for k in ("id", "n", "app", "per", "vf", "mc")},
            "ch": int(secs[0].split(".")[0]),
            "gen": new[0]["i"] if new else None, "nGen": len(new),
            "perc": perc, "nCase": sum(x["c"] for x in perc), "nReal": sum(x["r"] for x in perc),
            "old": old, "oldL": sheet_of[old]["l"].replace(", fila ", ", fila ") if old else "",
            "seg": txt["seg"], "passi": txt["passi"], "trap": txt["trap"], "sblocco": txt["sblocco"],
        })
        assert recipes[-1]["gen"], f"nessun esercizio nuovo per {st['id']}"

    data = {"recipes": recipes, "order": d["order"], "sheets": [{k: sh[k] for k in ("id", "l", "q")} for sh in d["sheets"]],
            "answers": d["answers"], "days": d["days"], "kit": [list(k) for k in ricette.KIT]}
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    page = (HERE / "page.html").read_text(encoding="utf-8")
    assert page.count("/*DATA*/null") == 1
    page = page.replace("/*DATA*/null", blob)
    out = HERE / "dist" / "strategia.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(page, encoding="utf-8")
    print(f"{out.relative_to(ROOT)}: {len(page) / 1024:.0f} KB, {len(recipes)} ricette, {len(data['sheets'])} fogli")
    for k, ri in enumerate(d["order"]):
        r = recipes[ri]
        print(f"{k + 1:2d}. {r['id']:12s} nuovo {r['gen']:8s} ({r['nGen']:2d})  vero {r['old'] or '-':10s} {r['oldL']}")


if __name__ == "__main__":
    main()
