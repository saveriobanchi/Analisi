"""Chapter 3: free and absolute extrema. Answers verified with SymPy."""
import random

import sympy as sp

from common import KEEP, bank, matrix_tex, mc, mc_fixed, pt, tex, vf, x, y

CH = 3
NAT = ["minimo relativo", "massimo relativo", "sella"]


def co(a):
    """Coefficient in front of a parenthesis: 1 -> '', -1 -> '-'."""
    return "" if a == 1 else ("-" if a == -1 else str(a))


def hess(f):
    return sp.hessian(f, (x, y))


def nature(H):
    d = H.det()
    if d > 0:
        return "minimo relativo" if H[0, 0] > 0 else "massimo relativo"
    if d < 0:
        return "sella"
    return None


# ---------------------------------------------------------------- nature of the origin
def origin():
    """(0,0) for quadratic part + higher terms; fixed options min / max / sella."""
    specs = [
        (x**2 + x * y + 2 * y**2 - 5 * x**2 * y**2, None),
        (3 * x**2 * y**2 - 2 * x * y - 2 * x**2 - y**2, None),
        (x**2 + 4 * x * y + y**2 + x**3, None),
        (2 * x**2 - 2 * x * y + y**2 - y**4, None),
        (-x**2 + 3 * x * y - 3 * y**2 + x * y**3, None),
        (x**2 + 3 * x * y + 2 * y**2 + x**2 * y, None),
        (sp.exp(x * y) - x**2 - y**2, None),
        (sp.cos(x) + sp.cos(y) + 2 * x * y, None),
        (x**2 + y**4, "deg"),
        (x**2 - y**4, "deg"),
        (x**2 + y**3, "deg"),
        (-(x**2) - x**4 - y**4, "deg"),
        (x**2 + x * y + y**2 + 2 * x, "nc"),
        (sp.sin(x + 2 * y) - x**2, "nc"),
    ]
    out = []
    for i, (f, kind) in enumerate(specs, 1):
        gx, gy = sp.diff(f, x), sp.diff(f, y)
        g0 = (gx.subs({x: 0, y: 0}), gy.subs({x: 0, y: 0}))
        H = sp.simplify(hess(f).subs({x: 0, y: 0}))
        Q = f"Il punto $(0,0)$ per la funzione $f(x,y)={tex(f)}$ è di"
        grad_step = f"**Gradiente.** $f_x={tex(gx)}$ e $f_y={tex(gy)}$; in $(0,0)$ valgono ${tex(g0[0])}$ e ${tex(g0[1])}$."
        if kind == "nc":
            assert g0 != (0, 0)
            idea = "Prima di qualunque test: il punto deve essere critico. Se il gradiente non si annulla, non è né massimo né minimo [[fermat]]."
            steps = [grad_step, "**Conclusione.** $\\nabla f(0,0)\\ne(0,0)$: $(0,0)$ non è un punto critico, quindi non è un estremo e nemmeno una sella (una sella è, per definizione, un punto critico) [[estremi-def]]."]
            out.append(mc_fixed(f"g03o{i:02d}", CH, "3.3", "Natura di un punto", Q, NAT, 4, idea, steps,
                                "$(0,0)$ non è nemmeno un punto critico", "Calcolare subito l'Hessiana senza controllare che il gradiente sia nullo."))
            continue
        assert g0 == (0, 0)
        d = H.det()
        if kind is None:
            nat = nature(H)
            a = NAT.index(nat) + 1
            idea = "Il gradiente è nullo; i termini di grado alto non contano, decide l'Hessiana in $(0,0)$ [[hessiana]]."
            if nat == "sella":
                why = f"$\\det H={tex(d)}<0$: sella."
            else:
                why = f"$\\det H={tex(d)}>0$ e $f_{{xx}}={tex(H[0, 0])}{'>' if H[0, 0] > 0 else '<'}0$: {nat}."
            steps = [grad_step, f"**Hessiana in $(0,0)$.** $H={matrix_tex(H)}$.", f"**Test.** {why}"]
            trap = "Lasciarsi spaventare dai termini di grado 4 o dalle funzioni trascendenti: vicino a $(0,0)$ conta solo la parte quadratica, finché $\\det H\\ne0$."
            out.append(mc_fixed(f"g03o{i:02d}", CH, "3.3", "Natura di un punto", Q, NAT, a, idea, steps, f"$(0,0)$ è di {nat}", trap))
        else:
            assert d == 0
            if f == x**2 + y**4:
                nat, sign = "minimo relativo", "$f=x^2+y^4\\ge0=f(0,0)$, con uguaglianza solo nell'origine: minimo (anzi assoluto)."
            elif f == x**2 - y**4:
                nat, sign = "sella", "$f(x,0)=x^2>0$ ma $f(0,y)=-y^4<0$: in ogni intorno $f$ prende valori di entrambi i segni, quindi sella."
            elif f == x**2 + y**3:
                nat, sign = "sella", "$f(0,y)=y^3$ cambia segno con $y$: in ogni intorno ci sono valori positivi e negativi, quindi sella."
            else:
                nat, sign = "massimo relativo", "$f=-(x^2+x^4+y^4)\\le0=f(0,0)$: massimo (anzi assoluto)."
            a = NAT.index(nat) + 1
            idea = "L'Hessiana è degenere: il test tace e si studia il segno di $f-f(0,0)$ vicino all'origine [[caso-dubbio]]."
            steps = [grad_step, f"**Hessiana.** $H={matrix_tex(H)}$, $\\det H=0$: il test non decide [[hessiana]].",
                     f"**Segno.** {sign}"]
            trap = "Concludere «sella» (o «niente») solo perché $\\det H=0$. Con l'Hessiana degenere può succedere di tutto."
            out.append(mc_fixed(f"g03o{i:02d}", CH, "3.4", "Natura di un punto", Q, NAT, a, idea, steps, f"$(0,0)$ è di {nat}", trap))
    return out


# ---------------------------------------------------------------- critical points of e^{ax+by}(x^2+y^2-c)
def exp_critical():
    specs = [(2, -2, 6), (2, 4, 6), (-2, 2, 3), (4, -2, 4), (2, 1, 3), (-2, -4, 4), (2, 6, 3), (1, 1, 4)]
    out = []
    rng = random.Random(301)
    for i, (a, b, c) in enumerate(specs, 1):
        f = sp.exp(a * x + b * y) * (x**2 + y**2 - c)
        sols = sp.solve([a * (x**2 + y**2 - c) + 2 * x, b * (x**2 + y**2 - c) + 2 * y], [x, y], dict=True)
        pts = sorted([(s[x], s[y]) for s in sols], key=lambda p: float(p[0]))
        assert len(pts) == 2 and all(v.is_rational for p in pts for v in p), (a, b, c, pts)
        for p in pts:
            assert sp.simplify(sp.diff(f, x).subs({x: p[0], y: p[1]})) == 0
        def pair(P):
            return f"${pt(*P[0])}$ e ${pt(*P[1])}$"
        right = pair(pts)
        neg = [(-p[0], -p[1]) for p in pts]
        sw = [(p[1], p[0]) for p in pts]
        mix1 = [neg[0], pts[1]]
        mix2 = [pts[0], neg[1]]
        wrong = [pair(sorted(neg, key=lambda p: float(p[0]))), pair(mix1), pair(mix2), pair(sorted(sw, key=lambda p: float(p[0])))]
        k = sp.Rational(b, a)
        ex = tex(a * x + b * y)
        Q = f"I punti critici di $f(x,y)=e^{{{ex}}}(x^2+y^2-{c})$ sono"
        quad = sp.expand(a * ((1 + k**2) * x**2 - c) + 2 * x)
        steps = [f"**Gradiente.** $f_x=e^{{{ex}}}\\big({co(a)}(x^2+y^2-{c})+2x\\big)$ e $f_y=e^{{{ex}}}\\big({co(b)}(x^2+y^2-{c})+2y\\big)$ [[fermat]].",
                 "**Semplifica.** L'esponenziale non si annulla mai: restano $"
                 f"{co(a)}(x^2+y^2-{c})+2x=0$ e ${co(b)}(x^2+y^2-{c})+2y=0$.",
                 "ELIM",
                 f"**Sostituisci.** Nella prima: ${tex(quad)}=0$, con radici $x={tex(pts[0][0])}$ e $x={tex(pts[1][0])}$.",
                 f"**Punti.** {right}."]
        steps[2] = ("**Elimina il termine quadratico.** Sottraendo le due equazioni resta" if a == b == 1 else f"**Elimina il termine quadratico.** Moltiplicando la prima per ${b}$ e la seconda per ${a}$ e sottraendo resta") + f" ${tex(2 * b * x - 2 * a * y)}=0$, cioè $y={tex(k * x)}$."
        trap = f"Dimenticare il fattore che esce derivando l'esponenziale: $\\partial_x e^{{{ex}}}={co(a) or ''}e^{{{ex}}}$ e $\\partial_y e^{{{ex}}}={co(b)}e^{{{ex}}}$."
        out.append(mc(rng, f"g03e{i:02d}", CH, "3.1", "Punti critici", Q, right, wrong,
                      "L'esponenziale è sempre positivo: si raccoglie e si semplifica. Combinando le due equazioni sparisce $x^2+y^2$.",
                      steps, f"i punti critici sono {right}", trap, fmt=KEEP))
    return out


# ---------------------------------------------------------------- cubic with min and saddle
def cubic():
    """f = s[(x-my-n)^2 + y^3 - 3k^2 y] + const, optionally with x and y swapped."""
    R = sp.Rational
    specs = [(3, R(-3, 2), 1, 1, False, -10), (2, 0, 1, 1, False, 0), (-1, 2, 2, 1, False, 0), (3, -1, 1, -1, False, 0),
             (1, -2, 2, 1, True, 0), (-2, 1, 1, -1, True, 0), (2, 1, 2, 1, False, 3), (-1, -1, 1, -1, True, 0)]
    out = []
    rng = random.Random(302)
    for i, (mm, n, k, s, swap, c0) in enumerate(specs, 1):
        u, v = (y, x) if swap else (x, y)  # u appears squared, v cubed
        f = sp.expand(s * ((u - mm * v - n)**2 + v**3 - 3 * k**2 * v - n**2)) + c0
        sols = sp.solve([sp.diff(f, x), sp.diff(f, y)], [x, y], dict=True)
        P = [(q[x], q[y]) for q in sols if q[x].is_real and q[y].is_real]
        assert len(P) == 2 and all(w.is_rational for p in P for w in p), (mm, n, k, P)
        H = hess(f)
        Hs = [H.subs({x: p[0], y: p[1]}) for p in P]
        nats = [nature(h) for h in Hs]
        assert "sella" in nats and None not in nats and len(set(nats)) == 2, nats
        if nats[0] == "sella":
            P, nats, Hs = P[::-1], nats[::-1], Hs[::-1]
        ext = nats[0].split()[0]  # minimo / massimo
        other = "massimo" if ext == "minimo" else "minimo"
        right = f"$f$ ha un {ext} in ${pt(*P[0])}$ e una sella in ${pt(*P[1])}$"
        wrong = [f"$f$ ha un {other} in ${pt(*P[0])}$ e una sella in ${pt(*P[1])}$",
                 f"$f$ ha un {ext} in ${pt(*P[1])}$ e una sella in ${pt(*P[0])}$",
                 f"$f$ ammette {ext} assoluto", f"$f$ è limitata {'inferiormente' if ext == 'minimo' else 'superiormente'}"]
        fu = sp.diff(f, u)
        lin = sp.solve(fu, u)[0]
        other_eq = sp.factor(sp.expand(sp.diff(f, v).subs(u, lin)))
        un, vn = ("y", "x") if swap else ("x", "y")
        restr = f.subs(u, 0)
        steps = [f"**Punti critici.** $f_{un}={tex(fu)}=0$ è lineare: ${un}={tex(lin)}$. Sostituendo in $f_{vn}=0$ resta ${tex(other_eq)}=0$, "
                 f"da cui i punti ${pt(*P[0])}$ e ${pt(*P[1])}$ [[fermat]].",
                 f"**Hessiana.** $H={matrix_tex(H)}$, $\\det H={tex(sp.expand(H.det()))}$.",
                 f"**Natura.** In ${pt(*P[1])}$: $\\det H={tex(Hs[1].det())}<0$, sella. In ${pt(*P[0])}$: $\\det H={tex(Hs[0].det())}>0$ e $f_{{xx}}={tex(Hs[0][0, 0])}$: {nats[0]} [[hessiana]].",
                 f"**Niente estremi assoluti.** $f$ ristretta alla retta ${un}=0$ è ${tex(restr)}$, un polinomio di terzo grado in ${vn}$: "
                 "tende a $+\\infty$ da una parte e a $-\\infty$ dall'altra. $f$ non è limitata né sopra né sotto."]
        Q = f"Sia $f(x,y)={tex(f)}$. Allora"
        out.append(mc(rng, f"g03c{i:02d}", CH, "3.3", "Punti critici e natura", Q, right, wrong,
                      "Una delle due equazioni del gradiente è lineare: si ricava una variabile e si sostituisce. Natura con l'Hessiana; per gli estremi assoluti basta una restrizione a una retta.",
                      steps, right, "Scambiare i ruoli: il segno di $\\det H$ distingue estremo e sella, il segno di $f_{xx}$ distingue minimo e massimo.", fmt=KEEP))
    return out


# ---------------------------------------------------------------- 2x2 definiteness
def definite():
    out = []
    # statements about a12 given a11, a22
    specs = [
        (9, 16, "pos-iff-lt", False), (4, 9, "pos-iff-abs", True), (-16, -9, "ind-only-gt", False),
        (-25, -4, "ind-iff-abs", True), (1, 16, "pos-iff-abs", True), (-9, -1, "neg-iff-abs", True),
        (9, 4, "ind-iff-gt", False), (-4, -16, "pos-never", True),
    ]
    for i, (a, d, kind, ans) in enumerate(specs, 1):
        k = sp.sqrt(a * d)
        assert k.is_integer
        sgn = "positiva" if a > 0 else "negativa"
        base = f"Sia $A$ simmetrica $2\\times2$ con $a_{{11}}={a}$, $a_{{22}}={d}$ e $\\det A\\ne0$."
        if kind == "pos-iff-lt":
            stmt = f"$A$ è definita positiva se e solo se $a_{{12}}<{k}$."
        elif kind == "pos-iff-abs":
            stmt = f"$A$ è definita positiva se e solo se $|a_{{12}}|<{k}$."
        elif kind == "neg-iff-abs":
            stmt = f"$A$ è definita negativa se e solo se $|a_{{12}}|<{k}$."
        elif kind == "ind-only-gt":
            stmt = f"$A$ è indefinita solo se $a_{{12}}>{k}$."
        elif kind == "ind-iff-abs":
            stmt = f"$A$ è indefinita se e solo se $|a_{{12}}|>{k}$."
        elif kind == "ind-iff-gt":
            stmt = f"$A$ è indefinita se e solo se $a_{{12}}>{k}$."
        else:
            stmt = "$A$ non è mai definita positiva, qualunque sia $a_{12}$."
        steps = [f"**Determinante.** $\\det A={a * d}-a_{{12}}^2$ [[forme-quad]].",
                 f"**Casi.** Se $|a_{{12}}|<{k}$: $\\det A>0$ e $a_{{11}}={a}$, quindi $A$ è definita {sgn}. Se $|a_{{12}}|>{k}$: $\\det A<0$, indefinita."]
        if kind == "pos-iff-lt":
            steps.append(f"**L'enunciato.** Per $a_{{12}}=-{k + 1}$ si ha $a_{{12}}<{k}$ ma $\\det A<0$: indefinita. La condizione giusta è $|a_{{12}}|<{k}$.")
        elif kind in ("ind-only-gt", "ind-iff-gt"):
            steps.append(f"**L'enunciato.** Anche $a_{{12}}=-{k + 1}$ rende $A$ indefinita, e $-{k + 1}<{k}$: la condizione sul solo segno è sbagliata.")
        elif kind == "pos-never":
            steps.append(f"**L'enunciato.** $a_{{11}}={a}<0$: una matrice definita positiva ha tutti gli elementi diagonali positivi. Mai definita positiva.")
        else:
            steps.append("**L'enunciato** coincide con la discussione.")
        trap = "Dimenticare il valore assoluto: conta $a_{12}^2$, quindi anche valori negativi grandi di $a_{12}$ rendono $\\det A<0$."
        out.append(vf(f"g03q{i:02d}", CH, "3.2", "Segno di una forma quadratica", base + " " + stmt, ans,
                      "Per una $2\\times2$ simmetrica conta il segno del determinante e, se è positivo, quello di $a_{11}$.", steps, None, trap))
    # explicit matrices
    mats = [((3, -2, 2), "definita negativa", False), ((3, 1, 1), "definita positiva", True), ((-3, 2, -2), "definita negativa", True),
            ((1, 3, 4), "definita positiva", False), ((-1, 1, -1), "semidefinita negativa", True), ((2, 4, 8), "definita positiva", False)]
    for j, ((p, q, s), claim, ans) in enumerate(mats, len(specs) + 1):
        M = sp.Matrix([[p, q], [q, s]])
        dt = M.det()
        if dt > 0:
            truth = "definita positiva" if p > 0 else "definita negativa"
        elif dt < 0:
            truth = "indefinita"
        else:
            truth = "semidefinita positiva" if p + s > 0 else "semidefinita negativa"
        assert (truth == claim) == ans, (M, truth, claim)
        steps = [f"**Determinante.** $\\det={p}\\cdot{s if s >= 0 else f'({s})'}-{q if q >= 0 else f'({q})'}^2={tex(dt)}$.",
                 f"**Segno.** " + (f"$\\det>0$ e $a_{{11}}={p}$: {truth}" if dt > 0 else ("$\\det<0$: autovalori di segno opposto, indefinita" if dt < 0 else f"$\\det=0$ e traccia ${p + s}$: un autovalore nullo e uno {'positivo' if p + s > 0 else 'negativo'}, {truth}")) + " [[forme-quad]]."]
        out.append(vf(f"g03q{j:02d}", CH, "3.2", "Segno di una matrice", f"La matrice ${matrix_tex(M)}$ è {claim}.", ans,
                      "Determinante e primo elemento diagonale bastano per una $2\\times2$.", steps,
                      None if ans else f"è {truth}.", "Guardare solo la diagonale: decide anche il termine misto, attraverso il determinante."))
    return out


# ---------------------------------------------------------------- absolute extrema on a compact set
def edges_of(dom):
    if dom[0] == "tri":
        L = dom[1]
        return [((0, 0), (L, 0), f"y=0,\\ 0\\le x\\le{L}", "x", lambda s: (s, 0)),
                ((0, 0), (0, L), f"x=0,\\ 0\\le y\\le{L}", "y", lambda s: (0, s)),
                ((L, 0), (0, L), f"y={L}-x,\\ 0\\le x\\le{L}", "x", lambda s: (s, L - s))]
    a1, b1, a2, b2 = dom[1:]
    return [((a1, a2), (b1, a2), f"y={tex(a2)},\\ {tex(a1)}\\le x\\le {tex(b1)}", "x", lambda s: (s, a2)),
            ((a1, b2), (b1, b2), f"y={tex(b2)},\\ {tex(a1)}\\le x\\le {tex(b1)}", "x", lambda s: (s, b2)),
            ((a1, a2), (a1, b2), f"x={tex(a1)},\\ {tex(a2)}\\le y\\le {tex(b2)}", "y", lambda s: (a1, s)),
            ((b1, a2), (b1, b2), f"x={tex(b1)},\\ {tex(a2)}\\le y\\le {tex(b2)}", "y", lambda s: (b1, s))]


def inside(dom, P):
    px, py = P
    if dom[0] == "tri":
        return px > 0 and py > 0 and px + py < dom[1]
    a1, b1, a2, b2 = dom[1:]
    return a1 < px < b1 and a2 < py < b2


def absolute():
    specs = [
        (x**2 - y**2 + x * y - 2 * x, ("tri", 3)),
        (x**2 + y**2 - 2 * x - 2 * y, ("tri", 3)),
        (x * y - x - y, ("tri", 4)),
        (x**2 + x * y + y**2 - 3 * x, ("tri", 3)),
        (2 * x**2 - y**2 + 2 * y, ("tri", 2)),
        (x**2 + y**2 - x * y - y, ("rect", 0, 2, 0, 2)),
        (x * y - 2 * x, ("rect", -1, 1, 0, 3)),
        (x**2 - 2 * x * y + 2 * y, ("rect", 0, 3, 0, 2)),
        (x**2 + 2 * y**2 - 4 * x, ("rect", 0, 3, -1, 1)),
        (x**2 - y**2 - 2 * x + 4 * y, ("rect", 0, 2, 0, 3)),
    ]
    out = []
    rng = random.Random(303)
    for i, (f, dom) in enumerate(specs, 1):
        cand = []  # (value, point, where)
        crit = sp.solve([sp.diff(f, x), sp.diff(f, y)], [x, y], dict=True)
        steps = []
        int_txt = []
        for c in crit:
            P = (c[x], c[y])
            if inside(dom, P):
                v = f.subs({x: P[0], y: P[1]})
                cand.append((v, P, "int"))
                int_txt.append(f"${pt(*P)}$, interno, con $f={tex(v)}$")
            else:
                int_txt.append(f"${pt(*P)}$, che però è fuori dal dominio")
        steps.append("**Interno.** $f_x=" + tex(sp.diff(f, x)) + "=0$ e $f_y=" + tex(sp.diff(f, y)) + "=0$: " +
                     ("; ".join(int_txt) if int_txt else "nessuna soluzione") + ".")
        for A, B, lab, var, par in edges_of(dom):
            s = sp.Symbol(var, real=True)
            g = sp.expand(f.subs({x: par(s)[0], y: par(s)[1]}, simultaneous=True))
            lo, hi = (A[0], B[0]) if var == "x" else (A[1], B[1])
            vals = [(g.subs(s, lo), par(lo)), (g.subs(s, hi), par(hi))]
            inner = [r for r in sp.solve(sp.diff(g, s), s) if r.is_real and lo < r < hi]
            txt = f"**Lato ${lab}$.** $f={tex(g)}$"
            if inner:
                r0 = inner[0]
                v0 = g.subs(s, r0)
                vals.append((v0, par(r0)))
                txt += f": punto critico in ${var}={tex(r0)}$ con valore ${tex(v0)}$"
            txt += f"; agli estremi ${tex(vals[0][0])}$ e ${tex(vals[1][0])}$."
            steps.append(txt)
            for v, P in vals:
                cand.append((sp.nsimplify(v), tuple(sp.nsimplify(c) for c in P), "bd"))
        vs = [c[0] for c in cand]
        mn, mx = min(vs), max(vs)
        Pmn = next(c[1] for c in cand if c[0] == mn)
        Pmx = next(c[1] for c in cand if c[0] == mx)
        distinct = sorted(set(vs), key=float)
        steps.append(f"**Confronto.** Valori candidati: {', '.join('$' + tex(v) + '$' for v in distinct)}. Massimo ${tex(mx)}$ in ${pt(*Pmx)}$, minimo ${tex(mn)}$ in ${pt(*Pmn)}$ [[max-assoluti]].")

        def opt(a, b):
            return f"$\\min f={tex(a)}$ e $\\max f={tex(b)}$" if a < b else None
        right = opt(mn, mx)
        intv = [c[0] for c in cand if c[2] == "int"]
        wrong = []
        if intv:
            wrong.append(opt(intv[0], mx) if intv[0] != mn else opt(mn, intv[0]))
        mids = [v for v in distinct if v not in (mn, mx)]
        if mids:
            wrong.append(opt(mn, mids[-1]))
            wrong.append(opt(mids[0], mx))
        wrong += [opt(mn, mx + 1), opt(mn - 1, mx), opt(-mx, -mn), opt(mn, 2 * mx)]
        if dom[0] == "tri":
            L = dom[1]
            D = f"T=\\{{x\\ge0,\\ y\\ge0,\\ x+y\\le{L}\\}}"
            Q = f"Sia $f(x,y)={tex(f)}$ sul triangolo ${D}$. Allora"
        else:
            D = f"R=[{tex(dom[1])},{tex(dom[2])}]\\times[{tex(dom[3])},{tex(dom[4])}]"
            Q = f"Sia $f(x,y)={tex(f)}$ sul rettangolo ${D}$. Allora"
        wrong = [w for w in wrong if w]
        out.append(mc(rng, f"g03a{i:02d}", CH, "3.5", "Estremi assoluti su un compatto", Q, right, wrong,
                      "Il dominio è compatto e $f$ è continua: massimo e minimo esistono (Weierstrass). Si confrontano punti critici interni, punti critici sui lati e vertici [[weierstrass]].",
                      steps, f"$\\min f={tex(mn)}$ e $\\max f={tex(mx)}$", "Fermarsi al punto critico interno: su un compatto i valori di frontiera, vertici compresi, vanno sempre confrontati.", fmt=KEEP))
    return out


def disc():
    """f = a x^2 + b y^2 + c x on the closed disc x^2+y^2 <= R^2."""
    specs = [(1, 2, -2, 2), (2, 1, 2, 2), (1, -1, 0, 1), (-1, 2, 4, 3), (3, 1, -4, 2)]
    out = []
    rng = random.Random(304)
    for i, (a, b, c, R) in enumerate(specs, 1):
        f = a * x**2 + b * y**2 + c * x
        cand = []
        crit = sp.solve([sp.diff(f, x), sp.diff(f, y)], [x, y], dict=True)
        st_int = []
        for q in crit:
            P = (q[x], q[y])
            if P[0]**2 + P[1]**2 < R**2:
                v = f.subs({x: P[0], y: P[1]})
                cand.append((v, P))
                st_int.append(f"${pt(*P)}$, interno, $f={tex(v)}$")
        g = sp.expand(f.subs(y**2, R**2 - x**2))
        inner = [r for r in sp.solve(sp.diff(g, x), x) if -R < r < R]
        bd = [(g.subs(x, -R), (-R, 0)), (g.subs(x, R), (R, 0))]
        for r0 in inner:
            yy = sp.sqrt(R**2 - r0**2)
            bd.append((g.subs(x, r0), (r0, yy)))
        cand += bd
        vs = [v for v, _ in cand]
        mn, mx = min(vs), max(vs)
        Pmn = next(P for v, P in cand if v == mn)
        Pmx = next(P for v, P in cand if v == mx)
        steps = ["**Interno.** $\\nabla f=(" + tex(sp.diff(f, x)) + ",\\ " + tex(sp.diff(f, y)) + ")=0$: " + ("; ".join(st_int) if st_int else "nessun punto interno") + ".",
                 f"**Frontiera.** Su $x^2+y^2={R**2}$ sostituisci $y^2={R**2}-x^2$: $f={tex(g)}$ con $-{R}\\le x\\le{R}$."
                 + (f" Derivata nulla in $x={tex(inner[0])}$, valore ${tex(g.subs(x, inner[0]))}$." if inner else " Nessun punto critico interno all'intervallo.")
                 + f" Agli estremi $x=\\pm{R}$: ${tex(bd[0][0])}$ e ${tex(bd[1][0])}$.",
                 f"**Confronto.** Massimo ${tex(mx)}$ in ${pt(*Pmx)}$, minimo ${tex(mn)}$ in ${pt(*Pmn)}$ [[max-assoluti]]."]
        if mx == bd[0][0] and mx == bd[1][0]:
            pass

        def opt(p, q):
            return f"$\\min f={tex(p)}$ e $\\max f={tex(q)}$" if p < q else None
        right = opt(mn, mx)
        others = sorted(set(vs) - {mn, mx}, key=float)
        wrong = ([opt(mn, others[-1]), opt(others[0], mx)] if others else []) + [opt(mn, b * R**2), opt(mn, a * R**2), opt(mn - 1, mx), opt(mn, mx + 1)]
        wrong = [w for w in wrong if w]
        Q = f"Sia $f(x,y)={tex(f)}$ sul disco chiuso $x^2+y^2\\le{R**2}$. Allora"
        out.append(mc(rng, f"g03d{i:02d}", CH, "3.5", "Estremi assoluti su un disco", Q, right, wrong,
                      "Disco chiuso: compatto, gli estremi esistono. Punti critici interni, poi la circonferenza: dove $f$ contiene solo $y^2$ conviene sostituire $y^2=R^2-x^2$.",
                      steps, f"$\\min f={tex(mn)}$ e $\\max f={tex(mx)}$", "Dimenticare che sulla circonferenza $x$ varia solo in $[-R,R]$: i punti critici della funzione di una variabile vanno cercati lì dentro.", fmt=KEEP))
    return out


# ---------------------------------------------------------------- true/false bank
BANK = [
    ("3.1", "Teorema di Fermat", "Se $f\\in C^1(\\mathbb R^2)$ ha un minimo relativo in $P_0$, allora $\\nabla f(P_0)=(0,0)$.", True,
     "È il teorema di Fermat: $P_0$ è interno al dominio $\\mathbb R^2$.",
     ["**Fermat.** In un punto interno di estremo relativo di una funzione differenziabile il gradiente è nullo [[fermat]].",
      "**Perché.** Le funzioni di una variabile $t\\mapsto f(x_0+t,y_0)$ e $t\\mapsto f(x_0,y_0+t)$ hanno un minimo in $t=0$: derivate nulle."], None, None),
    ("3.1", "Il viceversa di Fermat", "Se $\\nabla f(P_0)=(0,0)$, allora $P_0$ è di massimo o di minimo relativo per $f$.", False,
     "Il gradiente nullo è necessario, non sufficiente.",
     ["**Controesempio.** $f=x^2-y^2$ ha $\\nabla f(0,0)=(0,0)$, ma $f(x,0)>0$ e $f(0,y)<0$: $(0,0)$ è una sella [[estremi-def]]."], None,
     "Confondere condizione necessaria e sufficiente."),
    ("3.1", "Estremi sul bordo", "Sia $f\\in C^1(\\mathbb R^2)$ e $D=[0,1]^2$. Se $P_0\\in\\partial D$ è di massimo assoluto per $f|_D$, allora $\\nabla f(P_0)=(0,0)$.", False,
     "Fermat vale nei punti interni. Sul bordo il massimo può stare dove il gradiente non è nullo.",
     ["**Controesempio.** $f=x$ su $[0,1]^2$: il massimo è $1$, assunto sul lato $x=1$, ma $\\nabla f=(1,0)$ [[fermat]]."], None,
     "Applicare Fermat ai punti di frontiera."),
    ("3.1", "Punto critico e estremo assoluto", "Sia $f\\in C^1(\\mathbb R^2)$ e $D$ il disco chiuso unitario. Se $(0,0)$ è l'unico punto critico di $f$ in $D$, allora $(0,0)$ è di massimo o di minimo assoluto per $f|_D$.", False,
     "Massimo e minimo assoluti esistono, ma possono stare entrambi sulla frontiera.",
     ["**Controesempio.** $f=x^2-y^2$: unico punto critico $(0,0)$, che è una sella. Su $D$ il massimo è $1$ in $(\\pm1,0)$ e il minimo $-1$ in $(0,\\pm1)$ [[max-assoluti]]."], None, None),
    ("3.1", "Definizione di massimo relativo", "$P_0$ è di massimo relativo per $f$ se e solo se esiste $r>0$ tale che $f(x,y)<f(P_0)$ per ogni $(x,y)\\in B_r(P_0)$.", False,
     "Nella definizione la disuguaglianza è larga, e il centro della palla è escluso dal confronto.",
     ["**Definizione.** Massimo relativo: $f(x,y)\\le f(P_0)$ in un intorno [[estremi-def]].",
      "**Perché è falsa.** Per $(x,y)=P_0$ la disuguaglianza stretta $f(P_0)<f(P_0)$ non vale mai; inoltre una funzione costante ha massimi relativi in ogni punto, ma mai con disuguaglianza stretta."], None,
     "Confondere massimo relativo e massimo relativo stretto."),
    ("3.1", "Weierstrass", "Una funzione continua su $\\{x^2+y^2<1\\}$ ammette sempre massimo e minimo.", False,
     "Weierstrass chiede un insieme compatto: chiuso e limitato. Il disco aperto non è chiuso.",
     ["**Controesempio.** $f=x$ sul disco aperto: i valori riempiono $(-1,1)$, senza massimo né minimo [[weierstrass]]."], None, None),
    ("3.1", "Weierstrass su un insieme chiuso", "Una funzione continua su $\\{(x,y):\\ x\\ge0,\\ y\\ge0\\}$ ammette sempre minimo.", False,
     "Il quadrante è chiuso ma non limitato: Weierstrass non si applica.",
     ["**Controesempio.** $f=-x$ è continua e $f(n,0)=-n\\to-\\infty$: nessun minimo [[weierstrass]]."], None, None),
    ("3.3", "Test dell'Hessiana", "Se $(0,0)$ è critico per $f\\in C^2$ e $\\det H_f(0,0)<0$, allora $(0,0)$ è un punto di sella.", True,
     "Determinante negativo: autovalori di segno opposto, la forma quadratica è indefinita.",
     ["**Test.** $\\det H<0$ in un punto critico implica sella [[hessiana]]."], None, None),
    ("3.3", "Il segno di $f_{xx}$", "Se $(0,0)$ è critico per $f\\in C^2$ e $f_{xx}(0,0)>0$, allora $(0,0)$ è di minimo relativo.", False,
     "Il segno di $f_{xx}$ conta solo quando $\\det H>0$.",
     ["**Controesempio.** $f=x^2-y^2$: $f_{xx}=2>0$, ma $\\det H=-4<0$ e l'origine è una sella [[hessiana]]."], None,
     "Guardare $f_{xx}$ prima del determinante."),
    ("3.4", "Hessiana semidefinita", "Se $(0,0)$ è critico per $f\\in C^2$, $f_{xx}(0,0)=2$, $f_{xy}(0,0)=0$ e $f_{yy}(0,0)=0$, allora $(0,0)$ non è di massimo relativo.", True,
     "L'Hessiana è semidefinita positiva: il test non decide tra minimo e sella, ma esclude il massimo.",
     ["**Restrizione.** $t\\mapsto f(t,0)$ ha derivata seconda $f_{xx}(0,0)=2>0$ in $t=0$: è un minimo stretto della restrizione [[caso-dubbio]].",
      "**Conclusione.** Lungo l'asse $x$ i valori vicini sono maggiori di $f(0,0)$: non può essere un massimo."], None,
     "Pensare che con $\\det H=0$ non si possa dire nulla: qualcosa si esclude sempre."),
    ("3.4", "Hessiana nulla", "Se $(0,0)$ è critico per $f\\in C^2$ e $H_f(0,0)$ è la matrice nulla, allora $(0,0)$ è un punto di sella.", False,
     "Con l'Hessiana nulla il test non dà informazioni: tutto è possibile.",
     ["**Esempi.** $x^4+y^4$ ha un minimo, $-(x^4+y^4)$ un massimo, $x^3$ una sella: tutte con Hessiana nulla in $(0,0)$ [[caso-dubbio]]."], None, None),
    ("3.4", "Una retta di punti critici", "La funzione $f(x,y)=x^2y^2$ ha minimo assoluto in ogni punto degli assi coordinati.", True,
     "$f\\ge0$ ovunque e si annulla sugli assi.",
     ["**Segno.** $f=(xy)^2\\ge0=f(P)$ per ogni $P$ sugli assi: sono tutti punti di minimo assoluto [[estremi-def]].",
      "**Nota.** In questi punti l'Hessiana è degenere: il test non lo avrebbe detto."], None, None),
]


def exercises():
    return origin() + exp_critical() + cubic() + definite() + absolute() + disc() + bank("g03v", CH, BANK)
