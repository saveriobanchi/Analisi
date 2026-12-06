"""Chapter 5: double and triple integrals. Every value is computed with SymPy."""
import random

import sympy as sp

from common import bank, mc, tex, vf, x, y, z, r, th

CH = 5
pi = sp.pi


def I2(f, xr, yr):
    """Iterated integral: inner over y in yr (may depend on x), outer over x in xr."""
    return sp.simplify(sp.integrate(sp.integrate(f, (y, *yr)), (x, *xr)))


# ---------------------------------------------------------------- polynomials on triangles
def triangles():
    specs = [("A", 1, 2, x**2 * y), ("B", 2, 1, x * y**2), ("A", 2, 2, x * y), ("C", 2, 1, x), ("B", 1, 3, x**2),
             ("C", 1, 2, y**2), ("A", 1, 1, x**3 * y), ("B", 2, 2, y)]
    out = []
    rng = random.Random(501)
    for i, (kind, p, q, f) in enumerate(specs, 1):
        if kind == "A":
            V = "(0,0)$, $(%s,0)$ e $(%s,%s)" % (p, p, q)
            lo, hi = 0, sp.Rational(q, p) * x
            val = I2(f, (0, p), (lo, hi))
            other = I2(f, (0, p), (hi, q))
            desc = f"$0\\le x\\le{p}$, $0\\le y\\le {tex(hi)}$"
            setup = f"$\\displaystyle\\int_0^{{{p}}}\\int_0^{{{tex(hi)}}}{tex(f)}\\,dy\\,dx$"
        elif kind == "B":
            V = "(0,0)$, $(0,%s)$ e $(%s,%s)" % (q, p, q)
            hi = sp.Rational(p, q) * y
            val = sp.simplify(sp.integrate(sp.integrate(f, (x, 0, hi)), (y, 0, q)))
            other = sp.simplify(sp.integrate(sp.integrate(f, (x, hi, p)), (y, 0, q)))
            desc = f"$0\\le y\\le{q}$, $0\\le x\\le {tex(hi)}$"
            setup = f"$\\displaystyle\\int_0^{{{q}}}\\int_0^{{{tex(hi)}}}{tex(f)}\\,dx\\,dy$"
        else:
            V = "(0,0)$, $(%s,0)$ e $(0,%s)" % (p, q)
            hi = q - sp.Rational(q, p) * x
            val = I2(f, (0, p), (0, hi))
            other = I2(f, (0, p), (hi, q))
            desc = f"$0\\le x\\le{p}$, $0\\le y\\le {tex(hi)}$"
            setup = f"$\\displaystyle\\int_0^{{{p}}}\\int_0^{{{tex(hi)}}}{tex(f)}\\,dy\\,dx$"
        rect = I2(f, (0, p), (0, q))
        assert sp.simplify(val + other - rect) == 0
        Q = f"Sia $T$ il triangolo di vertici ${V}$. Allora $\\displaystyle\\iint_T{tex(f)}\\,dx\\,dy$ vale"
        steps = [f"**Disegna $T$ e scrivilo come dominio normale.** {desc} [[normali]].",
                 f"**Integrale iterato.** $I=${setup}.",
                 f"**Calcolo.** L'integrale interno è un polinomio nella variabile esterna; integrando ancora si ottiene $I={tex(val)}$."]
        out.append(mc(rng, f"g05t{i:02d}", CH, "5.2", "Integrale su un triangolo", Q, val, [other, rect, rect / 2, 2 * val, val / 2, 3 * val / 2, val + 1],
                      "Si disegna il triangolo, si sceglie la variabile esterna e si leggono gli estremi della variabile interna dai lati.",
                      steps, f"$I={tex(val)}$", "Scambiare i due triangoli in cui la diagonale divide il rettangolo: il lato obliquo va scritto come funzione della variabile esterna."))
    return out


# ---------------------------------------------------------------- order swap with e^{y^2}-type integrands
def swaps():
    specs = [(sp.exp(y**2), 1, 3, "e^{y^2}"), (sp.sin(y**2), 2, 3, "\\sin(y^2)"), (sp.cos(y**2), 1, 1, "\\cos(y^2)"),
             (sp.exp(y**2), 2, 1, "e^{y^2}"), (y * sp.exp(y**3), 1, 3, "y\\,e^{y^3}"), (sp.sin(y**2), 1, 4, "\\sin(y^2)")]
    out = []
    rng = random.Random(502)
    for i, (g, b, c, gt) in enumerate(specs, 1):
        # T: vertices (0,0), (0,b), (c,b)  ->  0<=y<=b, 0<=x<=(c/b) y
        k = sp.Rational(c, b)
        inner = k * y * g
        val = sp.simplify(sp.integrate(inner, (y, 0, b)))
        prim = sp.simplify(sp.integrate(inner, y))
        wrong = [sp.simplify(val / k), 2 * val, val / 2, -val, sp.simplify(val * b), sp.simplify(val * k)]
        Q = f"L'integrale doppio $I=\\displaystyle\\iint_T {gt}\\,dx\\,dy$, dove $T$ è il triangolo di vertici $(0,0)$, $(0,{b})$ e $({c},{b})$, vale"
        steps = [f"**Il problema.** ${gt}$ non ha primitiva elementare in $y$: non si può integrare prima in $y$ [[scambio]].",
                 f"**Integra prima in $x$.** $T=\\{{0\\le y\\le{b},\\ 0\\le x\\le {tex(k * y)}\\}}$: l'integrale interno vale $\\int_0^{{{tex(k * y)}}}{gt}\\,dx={tex(inner)}$ [[normali]].",
                 f"**Ora la primitiva c'è.** Accanto alla funzione compare la derivata del suo argomento (a meno di costanti): una primitiva è ${tex(prim)}$.",
                 f"**Valore.** $I={tex(val)}$."]
        out.append(mc(rng, f"g05s{i:02d}", CH, "5.2", "Scambio dell'ordine di integrazione", Q, val, wrong,
                      "Con integrandi del tipo $e^{y^2}$ si integra prima in $x$: la lunghezza del segmento orizzontale porta un fattore $y$ che rende elementare la primitiva.",
                      steps, f"$I={tex(val)}$", "Partire dall'integrale in $dy$: si resta bloccati, oppure si sbaglia la lunghezza del segmento orizzontale."))
    return out


def swap_vf():
    items = [
        ("D=\\{0\\le x\\le1,\\ x^2\\le y\\le x\\}", "\\int_0^1\\left(\\int_y^{\\sqrt y}f\\,dx\\right)dy", True,
         ["**Dominio.** Per ogni $y\\in[0,1]$, $x$ va da $y$ (retta $y=x$) a $\\sqrt y$ (parabola $y=x^2$)."]),
        ("D=\\{0\\le x\\le1,\\ x^2\\le y\\le x\\}", "\\int_0^1\\left(\\int_{\\sqrt y}^{y}f\\,dx\\right)dy", False,
         ["**Dominio.** Per $y\\in(0,1)$ si ha $y<\\sqrt y$: gli estremi corretti sono $x$ da $y$ a $\\sqrt y$. Scritti al contrario, l'integrale cambia segno."]),
        ("D=\\{0\\le x\\le2,\\ 0\\le y\\le x\\}", "\\int_0^2\\left(\\int_y^{2}f\\,dx\\right)dy", True,
         ["**Dominio.** Fissato $y\\in[0,2]$, $x$ va dalla retta $x=y$ fino a $x=2$."]),
        ("D=\\{0\\le x\\le1,\\ 0\\le y\\le 1-x\\}", "\\int_0^1\\left(\\int_0^{1+y}f\\,dx\\right)dy", False,
         ["**Dominio.** $y\\le1-x$ equivale a $x\\le1-y$: l'estremo giusto è $1-y$."]),
        ("D=\\{0\\le y\\le4,\\ 0\\le x\\le\\sqrt y\\}", "\\int_0^2\\left(\\int_{x^2}^{4}f\\,dy\\right)dx", True,
         ["**Dominio.** $x\\le\\sqrt y$ equivale a $y\\ge x^2$ (con $x\\ge0$); $x$ varia in $[0,2]$."]),
        ("D=\\{1\\le x\\le e,\\ 0\\le y\\le\\ln x\\}", "\\int_0^1\\left(\\int_1^{e^y}f\\,dx\\right)dy", False,
         ["**Dominio.** $y\\le\\ln x$ equivale a $x\\ge e^y$: per $y\\in[0,1]$, $x$ va da $e^y$ a $e$."]),
    ]
    out = []
    for i, (D, rhs, ans, st) in enumerate(items, 1):
        Q = f"Sia $f$ continua su ${D}$. Allora $\\displaystyle\\iint_Df\\,dx\\,dy={rhs}$."
        out.append(vf(f"g05w{i:02d}", CH, "5.2", "Scambio dell'ordine", Q, ans,
                      "Si disegna il dominio e lo si rilegge come normale rispetto all'altro asse.",
                      st + ["**Regola.** Nel nuovo ordine gli estremi esterni sono numeri, quelli interni funzioni della variabile esterna [[scambio]]."],
                      None, "Invertire le curve: «da sinistra a destra» significa dalla curva con $x$ più piccola a quella con $x$ più grande."))
    return out


# ---------------------------------------------------------------- polar coordinates
def polars():
    s3 = sp.sqrt(3)
    specs = [
        (sp.log((x**2 + y**2)**2), 4 * sp.log(r), 1, 3, [(-pi / 4, pi / 4), (3 * pi / 4, 5 * pi / 4)], "|y|<|x|", "\\ln\\big((x^2+y^2)^2\\big)"),
        (x * y**2 / (x**2 + y**2), r * sp.cos(th) * sp.sin(th)**2, 1, 2, [(pi / 4, 5 * pi / 4)], "y\\ge x", "\\frac{xy^2}{x^2+y^2}"),
        (x**2 / (x**2 + y**2), sp.cos(th)**2, 1, 2, [(0, pi / 2)], "x\\ge0,\\ y\\ge0", "\\frac{x^2}{x^2+y^2}"),
        (sp.exp(x**2 + y**2), sp.exp(r**2), 0, 1, [(pi / 4, 3 * pi / 4)], "y\\ge|x|", "e^{x^2+y^2}"),
        (1 / sp.sqrt(x**2 + y**2), 1 / r, 1, 3, [(-pi / 2, pi / 2)], "x\\ge0", "\\frac{1}{\\sqrt{x^2+y^2}}"),
        (y / sp.sqrt(x**2 + y**2), sp.sin(th), 0, 2, [(0, pi)], "y\\ge0", "\\frac{y}{\\sqrt{x^2+y^2}}"),
        (sp.log(x**2 + y**2), 2 * sp.log(r), sp.E, sp.E**3, [(0, pi / 6)], "0\\le y\\le\\frac{x}{\\sqrt3}", "\\ln(x^2+y^2)"),
        ((x**2 + y**2)**2, r**4, 0, 1, [(0, 2 * pi / 3)], "y\\ge0,\\ y\\ge-\\sqrt3\\,x", "(x^2+y^2)^2"),
    ]
    out = []
    rng = random.Random(503)
    for i, (f, fp, R1, R2, ang, angtxt, ftex) in enumerate(specs, 1):
        rp = sp.Symbol("rp", positive=True)
        chk = sp.simplify(f.subs({x: rp * sp.cos(th), y: rp * sp.sin(th)}, simultaneous=True) - fp.subs(r, rp))
        assert chk == 0 or sp.simplify(sp.expand_log(chk, force=True)) == 0, (f, chk)
        val = sp.expand_log(sp.simplify(sum(sp.integrate(sp.integrate(fp * r, (r, R1, R2)), (th, a, b)) for a, b in ang)), force=True)
        nojac = sp.expand_log(sp.simplify(sum(sp.integrate(sp.integrate(fp, (r, R1, R2)), (th, a, b)) for a, b in ang)), force=True)
        full = sp.expand_log(sp.simplify(sp.integrate(sp.integrate(fp * r, (r, R1, R2)), (th, 0, 2 * pi))), force=True)
        wrong = [nojac, full, 2 * val, val / 2, -val, val + 1]
        ring = f"{tex(R1**2)}\\le x^2+y^2\\le {tex(R2**2)}" if R1 != 0 else f"x^2+y^2\\le {tex(R2**2)}"
        D = f"\\{{(x,y):{ring},\\ {angtxt}\\}}"
        angles = " \\cup ".join(f"[{tex(a)},{tex(b)}]" for a, b in ang)
        Q = f"L'integrale $I=\\displaystyle\\iint_D{ftex}\\,dx\\,dy$, con $D={D}$, vale"
        steps = [f"**Polari.** $x=r\\cos\\theta$, $y=r\\sin\\theta$, $dx\\,dy=r\\,dr\\,d\\theta$ [[polari-int]].",
                 f"**Dominio.** $r\\in[{tex(R1)},{tex(R2)}]$, $\\theta\\in{angles}$.",
                 f"**Integranda.** ${ftex}={tex(fp)}$; con lo jacobiano: ${tex(sp.expand(fp * r))}$.",
                 f"**Separazione.** Raggio e angolo si separano: l'integrale è il prodotto di un integrale in $r$ e uno in $\\theta$ [[fubini]].",
                 f"**Valore.** $I={tex(val)}$."]
        out.append(mc(rng, f"g05p{i:02d}", CH, "5.3", "Integrale in coordinate polari", Q, val, wrong,
                      "Corona circolare e settori: le polari trasformano il dominio in un rettangolo in $(r,\\theta)$.",
                      steps, f"$I={tex(val)}$", "Dimenticare il fattore $r$ dello jacobiano, o leggere male gli angoli del settore."))
    return out


# ---------------------------------------------------------------- centroids
def centroids():
    R = sp.Symbol("R", positive=True)
    specs = [
        ("x", "\\{(x,y):x^2+y^2\\le4,\\ x\\ge0\\}", lambda: (2, (-pi / 2, pi / 2)), "polar"),
        ("y", "\\{(x,y):x^2+y^2\\le9,\\ y\\ge0\\}", lambda: (3, (0, pi)), "polar"),
        ("y", "\\{(x,y):x^2+y^2\\le1,\\ y\\ge|x|\\}", lambda: (1, (pi / 4, 3 * pi / 4)), "polar"),
        ("x", "\\{(x,y):x^2+y^2\\le4,\\ x\\ge0,\\ y\\ge0\\}", lambda: (2, (0, pi / 2)), "polar"),
        ("y", "\\{(x,y):x^2\\le y\\le1\\}", lambda: ((-1, 1), (x**2, 1)), "normal"),
        ("x", "\\{(x,y):0\\le y\\le x\\le2\\}", lambda: ((0, 2), (0, x)), "normal"),
    ]
    out = []
    rng = random.Random(504)
    for i, (coord, Dtxt, geo, kind) in enumerate(specs, 1):
        if kind == "polar":
            Rv, (a, b) = geo()
            area = sp.integrate(sp.integrate(r, (r, 0, Rv)), (th, a, b))
            g = r * sp.cos(th) if coord == "x" else r * sp.sin(th)
            mom = sp.integrate(sp.integrate(g * r, (r, 0, Rv)), (th, a, b))
            how = f"In polari l'area è $\\int\\int r\\,dr\\,d\\theta={tex(area)}$ e il momento è $\\int\\int {tex(g)}\\,r\\,dr\\,d\\theta={tex(sp.simplify(mom))}$."
        else:
            (xa, xb), (ya, yb) = geo()
            area = I2(sp.Integer(1), (xa, xb), (ya, yb))
            g = x if coord == "x" else y
            mom = I2(g, (xa, xb), (ya, yb))
            how = f"Area $=\\iint_D1={tex(area)}$, momento $\\iint_D{coord}\\,dx\\,dy={tex(mom)}$."
        val = sp.simplify(mom / area)
        wrong = [sp.simplify(mom), sp.simplify(2 * val), sp.simplify(val / 2), sp.simplify(val * pi / 4), sp.simplify(3 * val / 4) if val != 0 else 1, sp.Rational(1, 2)]
        Q = f"La coordinata ${coord}_D$ del baricentro della lamina omogenea $D={Dtxt}$ vale"
        steps = [f"**Formula.** ${coord}_D=\\dfrac{{\\iint_D {coord}\\,dx\\,dy}}{{\\operatorname{{Area}}(D)}}$; la densità costante si semplifica [[baricentro]].",
                 f"**Calcolo.** {how}",
                 f"**Rapporto.** ${coord}_D={tex(val)}$."]
        if kind == "polar" and coord == "y" and "|x|" in Dtxt or "y\\ge0\\}" in Dtxt and coord == "y":
            steps.insert(1, "**Simmetria.** $D$ è simmetrico rispetto all'asse $y$: l'altra coordinata del baricentro è $0$ e non serve calcolarla [[simmetria]].")
        out.append(mc(rng, f"g05b{i:02d}", CH, "5.6", "Baricentro di una lamina", Q, val, wrong,
                      "Baricentro = momento diviso area. Simmetrie e polari accorciano i conti.",
                      steps, f"${coord}_D={tex(val)}$", "Dimenticare di dividere per l'area, o perdere il fattore $r$ nel momento."))
    return out


# ---------------------------------------------------------------- triple integrals
def triples():
    out = []
    rng = random.Random(505)
    R = 2
    items = []
    # 1 cone volume by layers
    v1 = sp.integrate(pi * z**2, (z, 0, 3))
    items.append(("Il volume di $E=\\{(x,y,z):\\sqrt{x^2+y^2}\\le z\\le3\\}$ vale", v1, [3 * v1, v1 / 3, 18 * pi, 27 * pi / 2],
                  "5.4", "Per strati: la sezione a quota $z$ è un disco.",
                  ["**Strati.** Per $z\\in[0,3]$ la sezione è $\\{x^2+y^2\\le z^2\\}$, un disco di area $\\pi z^2$ [[fili-strati]].",
                   f"**Volume.** $\\int_0^3\\pi z^2\\,dz={tex(v1)}$."]))
    # 2 paraboloid by layers
    v2 = sp.integrate(pi * z, (z, 0, 4))
    items.append(("Il volume di $E=\\{(x,y,z):x^2+y^2\\le z\\le4\\}$ vale", v2, [16 * pi, 4 * pi, 32 * pi / 3, 2 * pi],
                  "5.4", "Per strati: a quota $z$ la sezione è un disco di raggio $\\sqrt z$.",
                  ["**Strati.** Per $z\\in[0,4]$: $\\{x^2+y^2\\le z\\}$, area $\\pi z$ [[fili-strati]].", f"**Volume.** $\\int_0^4\\pi z\\,dz={tex(v2)}$."]))
    # 3 ball z^2 spherical
    rho, ph = sp.symbols("rho varphi", positive=True)
    v3 = sp.integrate(sp.integrate(sp.integrate((rho * sp.cos(ph))**2 * rho**2 * sp.sin(ph), (rho, 0, 1)), (ph, 0, pi)), (th, 0, 2 * pi))
    items.append(("$\\displaystyle\\iiint_{x^2+y^2+z^2\\le1}z^2\\,dx\\,dy\\,dz$ vale", v3, [4 * pi / 3, 4 * pi / 5, 2 * pi / 15, pi / 5],
                  "5.5", "Sfera: coordinate sferiche, oppure strati (il risultato è lo stesso).",
                  ["**Sferiche.** $z=\\rho\\cos\\varphi$, $dV=\\rho^2\\sin\\varphi\\,d\\rho\\,d\\varphi\\,d\\theta$ [[cil-sfer-int]].",
                   "**Separazione.** $\\int_0^{2\\pi}d\\theta\\int_0^\\pi\\cos^2\\varphi\\sin\\varphi\\,d\\varphi\\int_0^1\\rho^4\\,d\\rho=2\\pi\\cdot\\frac23\\cdot\\frac15$.",
                   f"**Valore.** ${tex(v3)}$."]))
    # 4 cylinder (x^2+y^2)
    v4 = sp.integrate(sp.integrate(sp.integrate(r**2 * r, (r, 0, 2)), (th, 0, 2 * pi)), (z, 0, 3))
    items.append(("$\\displaystyle\\iiint_E(x^2+y^2)\\,dx\\,dy\\,dz$, con $E=\\{x^2+y^2\\le4,\\ 0\\le z\\le3\\}$, vale", v4, [8 * pi, 16 * pi, 12 * pi, 48 * pi],
                  "5.5", "Cilindro: coordinate cilindriche.",
                  ["**Cilindriche.** $x^2+y^2=r^2$, $dV=r\\,dr\\,d\\theta\\,dz$ [[cil-sfer-int]].",
                   "**Separazione.** $\\int_0^3dz\\int_0^{2\\pi}d\\theta\\int_0^2r^3\\,dr=3\\cdot2\\pi\\cdot4$.", f"**Valore.** ${tex(v4)}$."]))
    # 5 tetrahedron x
    v5 = sp.integrate(sp.integrate(sp.integrate(x, (z, 0, 1 - x - y)), (y, 0, 1 - x)), (x, 0, 1))
    items.append(("$\\displaystyle\\iiint_Ex\\,dx\\,dy\\,dz$, con $E=\\{x,y,z\\ge0,\\ x+y+z\\le1\\}$, vale", v5, [sp.Rational(1, 6), sp.Rational(1, 12), sp.Rational(1, 8), sp.Rational(1, 3)],
                  "5.4", "Per fili: $z$ va da $0$ a $1-x-y$ sopra il triangolo $\\{x,y\\ge0,\\ x+y\\le1\\}$.",
                  ["**Fili.** $\\iint_T\\left(\\int_0^{1-x-y}x\\,dz\\right)dx\\,dy=\\iint_Tx(1-x-y)\\,dx\\,dy$ [[fili-strati]].",
                   "**Triangolo.** $\\int_0^1x\\frac{(1-x)^2}{2}\\,dx$.", f"**Valore.** ${tex(v5)}$."]))
    # 6 upper half ball z
    v6 = sp.integrate(pi * (4 - z**2) * z, (z, 0, 2))
    items.append(("$\\displaystyle\\iiint_Ez\\,dx\\,dy\\,dz$, con $E=\\{x^2+y^2+z^2\\le4,\\ z\\ge0\\}$, vale", v6, [16 * pi / 3, 2 * pi, 8 * pi, 0],
                  "5.4", "Per strati: la sezione a quota $z$ è un disco di area $\\pi(4-z^2)$.",
                  ["**Strati.** $\\int_0^2z\\cdot\\pi(4-z^2)\\,dz$ [[fili-strati]].", f"**Valore.** ${tex(v6)}$."]))
    # 7 cone in spherical: volume of {x^2+y^2+z^2<=1, z>=sqrt(x^2+y^2)}
    v7 = sp.integrate(sp.integrate(sp.integrate(rho**2 * sp.sin(ph), (rho, 0, 1)), (ph, 0, pi / 4)), (th, 0, 2 * pi))
    items.append(("Il volume di $E=\\{x^2+y^2+z^2\\le1,\\ z\\ge\\sqrt{x^2+y^2}\\}$ vale", sp.simplify(v7),
                  [2 * pi / 3, pi / 3, sp.sqrt(2) * pi / 3, 4 * pi / 3],
                  "5.5", "Cono gelato: in sferiche il cono è $\\varphi\\le\\frac\\pi4$.",
                  ["**Sferiche.** $\\rho\\in[0,1]$, $\\varphi\\in[0,\\frac\\pi4]$, $\\theta\\in[0,2\\pi]$ [[coord-spazio]] [[cil-sfer-int]].",
                   "**Integrale.** $2\\pi\\cdot\\frac13\\cdot(1-\\cos\\frac\\pi4)$.", f"**Valore.** ${tex(sp.simplify(v7))}$."]))
    for i, (Q, val, wrong, sec, idea, steps) in enumerate(items, 1):
        out.append(mc(rng, f"g05v{i:02d}", CH, sec, "Integrale triplo", Q, sp.simplify(val), wrong, idea, steps,
                      f"il valore è ${tex(sp.simplify(val))}$", "Usare lo jacobiano sbagliato: $r$ per le cilindriche, $\\rho^2\\sin\\varphi$ per le sferiche."))
    return out


# ---------------------------------------------------------------- Fubini on rectangles
def fubini():
    out = []
    rng = random.Random(506)
    specs = [(x * sp.exp(x * y), (0, 1), (0, 2), "y"), (y * sp.cos(x * y), (0, pi), (0, 1), "x"), (y / (1 + x * y)**2, (0, 1), (0, 1), "x")]
    for i, (f, xr, yr, first) in enumerate(specs, 1):
        val = sp.simplify(sp.integrate(sp.integrate(f, (y, *yr)), (x, *xr)))
        if first == "y":
            inner = sp.simplify(sp.integrate(f, (y, *yr)))
            st = f"**Prima in $y$.** $\\int_{{{tex(yr[0])}}}^{{{tex(yr[1])}}}{tex(f)}\\,dy={tex(inner)}$."
            last = f"**Poi in $x$.** $\\int_{{{tex(xr[0])}}}^{{{tex(xr[1])}}}\\left({tex(inner)}\\right)dx={tex(val)}$."
        else:
            inner = sp.simplify(sp.integrate(f, (x, *xr)))
            st = f"**Prima in $x$.** $\\int_{{{tex(xr[0])}}}^{{{tex(xr[1])}}}{tex(f)}\\,dx={tex(inner)}$."
            last = f"**Poi in $y$.** $\\int_{{{tex(yr[0])}}}^{{{tex(yr[1])}}}{tex(inner)}\\,dy={tex(val)}$."
        Q = f"$\\displaystyle\\iint_{{[{tex(xr[0])},{tex(xr[1])}]\\times[{tex(yr[0])},{tex(yr[1])}]}}{tex(f)}\\,dx\\,dy$ vale"
        out.append(mc(rng, f"g05f{i:02d}", CH, "5.1", "Fubini sul rettangolo", Q, val, [2 * val, val + 1, -val, val / 2, sp.E],
                      "Sul rettangolo si può integrare in qualunque ordine [[fubini]]: si sceglie quello in cui la primitiva interna è immediata.",
                      [st, last], f"il valore è ${tex(val)}$", "Partire dalla variabile «sbagliata»: si arriva a integrali difficili o non elementari."))
    return out


BANK = [
    ("5.6", "Integrale di una funzione dispari", "$\\displaystyle\\iint_{x^2+y^2\\le1}x\\,y^3\\,dx\\,dy=0$.", True,
     "Il disco è simmetrico rispetto all'asse $y$ e l'integranda è dispari in $x$.",
     ["**Simmetria.** $(x,y)\\mapsto(-x,y)$ lascia fisso il disco e cambia segno a $xy^3$: i contributi si cancellano [[simmetria]]."], None, None),
    ("5.6", "Simmetria sbagliata", "$\\displaystyle\\iint_Dy\\,dx\\,dy=0$, con $D=\\{x^2+y^2\\le1,\\ y\\ge0\\}$.", False,
     "Il semidisco superiore non è simmetrico rispetto all'asse $x$: $y\\ge0$ su tutto $D$.",
     ["**Segno.** L'integranda è positiva sull'interno di $D$: l'integrale è positivo (vale $\\frac23$) [[simmetria]]."], "vale $\\frac23$.",
     "Applicare la simmetria rispetto all'asse sbagliato."),
    ("5.6", "Scambio di variabili", "$\\displaystyle\\iint_{x^2+y^2\\le1}x^2\\,dx\\,dy=\\iint_{x^2+y^2\\le1}y^2\\,dx\\,dy$.", True,
     "Il disco è simmetrico rispetto alla bisettrice $y=x$: scambiare $x$ e $y$ non lo cambia.",
     ["**Simmetria.** $(x,y)\\mapsto(y,x)$ manda il disco in sé; l'integrale di $x^2$ diventa quello di $y^2$ [[simmetria]].",
      "**Bonus.** Ciascuno vale metà di $\\iint(x^2+y^2)=\\frac\\pi2$, cioè $\\frac\\pi4$."], None, None),
    ("5.2", "Area con l'integrale", "Se $D=\\{0\\le y\\le1,\\ 0\\le x\\le y\\}$, allora $\\displaystyle\\iint_Dx\\,dx\\,dy=\\frac16$.", True,
     "Dominio normale rispetto a $y$.",
     ["**Calcolo.** $\\int_0^1\\int_0^yx\\,dx\\,dy=\\int_0^1\\frac{y^2}{2}dy=\\frac16$ [[normali]]."], None, None),
    ("5.3", "Jacobiano in polari", "$\\displaystyle\\iint_{x^2+y^2\\le1}dx\\,dy=\\int_0^{2\\pi}\\int_0^1dr\\,d\\theta$.", False,
     "Manca il fattore $r$: il secondo membro vale $2\\pi$, l'area del disco è $\\pi$.",
     ["**Jacobiano.** $dx\\,dy=r\\,dr\\,d\\theta$ [[polari-int]].", "**Verifica.** $\\int_0^{2\\pi}\\int_0^1r\\,dr\\,d\\theta=\\pi$."], None, None),
    ("5.6", "Baricentro e simmetria", "Se una lamina omogenea $D$ è simmetrica rispetto all'asse $y$, allora $x_D=0$.", True,
     "Il momento $\\iint_Dx$ è l'integrale di una funzione dispari su un dominio simmetrico.",
     ["**Momento.** $\\iint_Dx\\,dx\\,dy=0$ per simmetria, quindi $x_D=0$ [[simmetria]] [[baricentro]]."], None, None),
    ("5.4", "Fili e strati", "Sia $E=\\{\\sqrt{x^2+z^2}\\le y\\le2\\}$ e $f$ continua su $E$. Allora $\\displaystyle\\iiint_Ef=\\iint_{x^2+z^2\\le4}\\left(\\int_{\\sqrt{x^2+z^2}}^2f\\,dy\\right)dx\\,dz$.", True,
     "È l'integrazione per fili paralleli all'asse $y$: la proiezione di $E$ sul piano $xz$ è il disco di raggio 2.",
     ["**Proiezione.** Il filo sopra $(x,z)$ è non vuoto se $\\sqrt{x^2+z^2}\\le2$ [[fili-strati]].", "**Filo.** $y$ va da $\\sqrt{x^2+z^2}$ a $2$."], None, None),
    ("5.5", "Volume della sfera", "$\\displaystyle\\iiint_{x^2+y^2+z^2\\le R^2}dx\\,dy\\,dz=\\int_0^{2\\pi}\\int_0^{\\pi}\\int_0^R\\rho^2\\sin\\varphi\\,d\\rho\\,d\\varphi\\,d\\theta$.", True,
     "Sferiche con lo jacobiano corretto; il risultato è $\\frac43\\pi R^3$.",
     ["**Jacobiano.** $\\rho^2\\sin\\varphi$ [[cil-sfer-int]].", "**Verifica.** $2\\pi\\cdot2\\cdot\\frac{R^3}{3}=\\frac43\\pi R^3$."], None, None),
]


def exercises():
    return (triangles() + swaps() + swap_vf() + polars() + centroids() + triples() + fubini() + bank("g05x", CH, BANK))
