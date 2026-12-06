"""Shared helpers for the exercise generators.

Every generator module exposes exercises() -> list of dicts with the keys
build.compile_ex expects: id, ch, sec, k, t, Q, opts, A, idea, steps, res, trap, src.
Answers are computed with SymPy; options are shuffled with a seeded RNG so that ids
and contents stay the same from one build to the next (saved progress refers to ids).
"""
import random
import re

import sympy as sp
from sympy import latex

NONE_OPT = "Nessuna delle precedenti"
x, y, z, t, r, th = sp.symbols("x y z t r theta", real=True)


def tex(e):
    """LaTeX for a SymPy expression, in the conventions used in the course."""
    e = sp.sympify(e)
    # constants read better with the number last: e - 1 rather than -1 + e
    s = latex(e, ln_notation=True, order="rev-lex" if not e.free_symbols else None)
    s = s.replace(r"\left(", "(").replace(r"\right)", ")")
    s = s.replace(r"\operatorname{asin}", r"\arcsin").replace(r"\operatorname{atan}", r"\arctan")
    return unbrace(s)


FUNC_RE = re.compile(r"\\(ln|arcsin|arctan|sinh|cosh|tanh|cot|sin|cos|tan|log)(\^\{\d+\})?\{\(")


def unbrace(s):
    """\\sin{(x + 1 )} -> \\sin(x + 1), with balanced parentheses (arguments may nest)."""
    pos = 0
    while True:
        mt = FUNC_RE.search(s, pos)
        if not mt:
            return s
        i = mt.end()  # just after "{("
        depth = 1
        j = i
        while j < len(s) and depth:
            if s[j] == "(":
                depth += 1
            elif s[j] == ")":
                depth -= 1
            j += 1
        # s[j-1] is the matching ")", expect "}" right after
        if j < len(s) and s[j] == "}":
            inner = s[i:j - 1].strip()
            s = s[:mt.start()] + "\\" + mt.group(1) + (mt.group(2) or "") + "(" + inner + ")" + s[j + 1:]
            pos = mt.start()
        else:
            pos = mt.end()


def m(e):
    """Inline math for a SymPy expression or a raw TeX string."""
    return "$" + (e if isinstance(e, str) else tex(e)) + "$"


def same(a, b):
    """True if two values are equal (numbers or expressions)."""
    if isinstance(a, str) or isinstance(b, str):
        return a == b
    try:
        d = sp.simplify(sp.sympify(a) - sp.sympify(b))
        if d == 0:
            return True
        fs = d.free_symbols
        if not fs:
            return abs(complex(sp.N(d))) < 1e-12
        for v in (0.3, 0.71, 1.37):
            if abs(complex(sp.N(d.subs({s: v for s in fs})))) > 1e-9:
                return False
        return True
    except Exception:
        return False


UGLY = (sp.erf, sp.erfi, sp.erfc, sp.uppergamma, sp.lowergamma, sp.Integral, sp.Si, sp.Ci, sp.li, sp.polylog, sp.zeta)


def ugly(c):
    """True for values no student would write: non-elementary functions or complex numbers."""
    return isinstance(c, sp.Basic) and (c.has(*UGLY) or c.has(sp.I))


def pick_distinct(right, cands, n=3):
    """First n candidates that differ from right and from each other (non-elementary ones are skipped)."""
    out = []
    for c in cands:
        if ugly(c) or same(c, right) or any(same(c, o) for o in out):
            continue
        out.append(c)
        if len(out) == n:
            return out
    raise ValueError(f"not enough distractors for {right}: {cands}")


def mc(rng, id, ch, sec, t, Q, right, wrong, idea, steps, res, trap=None, none=None, fmt=m):
    """Multiple choice. right/wrong are values (SymPy) or option strings.

    none=True puts the right value off the sheet (answer 4); None decides at random (p=0.2).
    res is the sentence after 'Risposta N:' and states the correct value.
    """
    wrong = pick_distinct(right, wrong, 3)
    if none is None:
        none = rng.random() < 0.2
    if none:
        opts = [fmt(w) for w in wrong]
        a = 4
    else:
        opts = [fmt(w) for w in wrong[:2]]
        pos = rng.randrange(3)
        opts.insert(pos, fmt(right))
        a = pos + 1
    if none:
        res_line = f"Risposta **4**: {res}, e nessuna delle prime tre opzioni lo dice."
    else:
        res_line = f"Risposta **{a}**: {res}."
    return {"id": id, "ch": ch, "sec": sec, "k": "mc", "t": t, "Q": Q, "opts": opts + [NONE_OPT],
            "A": str(a), "idea": idea, "steps": steps, "res": res_line, "trap": trap, "src": ""}


def vf(id, ch, sec, t, Q, ans, idea, steps, res=None, trap=None):
    """True/false. ans is True or False; res defaults to Vero/Falso."""
    word = "**Vero**" if ans else "**Falso**"
    res_line = word + (f": {res}" if res else ".")
    return {"id": id, "ch": ch, "sec": sec, "k": "vf", "t": t, "Q": Q, "A": "V" if ans else "F",
            "idea": idea, "steps": steps, "res": res_line, "trap": trap, "src": ""}


def bank(prefix, ch, items):
    """Hand-written true/false statements: (sec, t, Q, ans, idea, steps, res, trap) tuples."""
    out = []
    for i, it in enumerate(items, 1):
        sec, tt, q, ans, idea, steps, res, trap = it
        out.append(vf(f"{prefix}{i:02d}", ch, sec, tt, q, ans, idea, steps, res, trap))
    return out


def frac_tex(q):
    """TeX of a rational, with \\frac for non-integers."""
    q = sp.nsimplify(q)
    return tex(q)


def poly_tex(coeffs, var="x"):
    """TeX of a polynomial from (coeff, exponent) pairs, highest first, skipping zeros."""
    v = sp.Symbol(var)
    return tex(sp.Add(*[c * v ** e for c, e in coeffs]))


KEEP = lambda s: s  # noqa: E731  (fmt for options that are already formatted strings)


def pt(*c):
    """TeX of a point, e.g. (1,-\\frac{1}{2})."""
    return "(" + ",".join(tex(sp.nsimplify(v)) for v in c) + ")"


def mc_fixed(id, ch, sec, t, Q, opts3, a, idea, steps, res, trap=None):
    """Multiple choice whose three options keep a fixed order (a = 1..4)."""
    return {"id": id, "ch": ch, "sec": sec, "k": "mc", "t": t, "Q": Q, "opts": list(opts3) + [NONE_OPT],
            "A": str(a), "idea": idea, "steps": steps, "res": f"Risposta **{a}**: {res}.", "trap": trap, "src": ""}


def matrix_tex(M):
    """TeX of a SymPy matrix as pmatrix."""
    rows = [" & ".join(tex(M[i, j]) for j in range(M.cols)) for i in range(M.rows)]
    return r"\begin{pmatrix}" + r"\\".join(rows) + r"\end{pmatrix}"
