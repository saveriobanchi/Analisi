"""Costruisce strategia/dist/strategia.html: la pagina del piano di studio per lo scritto.

Unisce le statistiche sugli appelli reali (analisi.py), i testi delle ricette e il kit dei controesempi (ricette.py)
e i casi svolti del portale (esercizi/dist, tramite casi.py), che entrano nella pagina ricetta per ricetta.
"""
import json
import re
from pathlib import Path

import analisi
import casi
import ricette

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def portal_meta():
    html = (ROOT / "esercizi" / "dist" / "esercizi.html").read_text(encoding="utf-8")
    m = re.search(r'"meta":(\[.*?\])', html)
    return json.loads(m.group(1))


def main():
    d = analisi.compute()
    meta = portal_meta()
    real = {q["id"] for sh in d["sheets"] for q in [{"id": x[2]} for x in sh["q"]]}
    ids = {e["i"] for e in meta}
    missing = real - ids
    assert not missing, f"quesiti reali assenti dal portale: {sorted(missing)[:5]}"

    secs_of = {st["id"]: st["secs"] for st in d["recipes"]}
    cases, formulas, theory, tok, sprite = casi.assemble(secs_of)
    nreal = {rid: sum(1 + len(c["ti"]) for r in rows for c in r["c"]) for rid, rows in cases.items()}
    assert sum(nreal.values()) == len(real), (sum(nreal.values()), len(real))
    covered = {i for rows in cases.values() for r in rows for c in r["c"] for i in [c["i"], *c["ti"]]}
    assert covered == real, f"quesiti reali senza caso svolto: {sorted(real - covered)[:5]}"
    recipes = []
    for i, st in enumerate(d["recipes"]):
        secs = st["secs"]
        txt = ricette.TEXT[st["id"]]
        assert len(txt["passi"]) >= 3, st["id"]
        recipes.append({
            **{k: st[k] for k in ("id", "n", "app", "per", "vf", "mc")},
            "ch": int(secs[0].split(".")[0]),
            "sec": cases[st["id"]], "nCase": sum(len(r["c"]) for r in cases[st["id"]]), "nReal": nreal[st["id"]],
            "seg": txt["seg"], "passi": txt["passi"], "trap": txt["trap"], "sblocco": txt["sblocco"],
        })

    data = {"recipes": recipes, "order": d["order"], "sheets": [{k: sh[k] for k in ("id", "l", "q")} for sh in d["sheets"]],
            "answers": d["answers"], "days": d["days"], "kit": [list(k) for k in ricette.KIT],
            "fm": formulas, "th": theory, "tok": tok}
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    page = (HERE / "page.html").read_text(encoding="utf-8")
    assert page.count("/*DATA*/null") == 1
    page = page.replace("/*DATA*/null", blob)
    assert page.count("<!--@GLYPHS@-->") == 1
    page = page.replace("<!--@GLYPHS@-->", sprite)
    out = HERE / "dist" / "strategia.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(page, encoding="utf-8")
    print(f"{out.relative_to(ROOT)}: {len(page) / 1024:.0f} KB, {len(recipes)} ricette, {len(data['sheets'])} fogli")
    for k, ri in enumerate(d["order"]):
        r = recipes[ri]
        print(f"{k + 1:2d}. {r['id']:12s} {r['nCase']:2d} casi, {r['nReal']:2d} quesiti reali")

if __name__ == "__main__":
    main()
