"""Chapter 7: work, conservative fields and potentials, Green's formula."""
import random

import sympy as sp

from common import KEEP, bank, mc, pt, r, tex, th, x, y, z, t

CH = 7
pi = sp.pi


def vec(*c):
    return "\\big(" + ",\\ ".join(tex(w) for w in c) + "\\big)"


# ---------------------------------------------------------------- value of a potential
def potentials():
    specs = [
        (x * y**2 + z * sp.exp(x), (x, y, z), (1, 2, 1), 2),
        (x**2 * z + sp.sin(y * z), (x, y, z), (1, pi, 1), 1),
        (sp.exp(x * y) + y * z**2, (x, y, z), (0, 2, 3), 0),
        (x * y * z + x**2, (x, y, z), (2, 1, 3), -1),
        (x**3 * y**2 - sp.cos(x), (x, y), (pi, 1), 3),
        (sp.log(1 + x**2) + x * y, (x, y), (1, 2), 1),
    ]
    out = []
    rng = random.Random(701)
    for i, (U, vars_, P, c0) in enumerate(specs, 1):
        F = [sp.diff(U, v) for v in vars_]
        O = tuple(0 for _ in vars_)
        U0 = U.subs(dict(zip(vars_, O)))
        UP = U.subs(dict(zip(vars_, P)))
        val = sp.simplify(UP - U0 + c0)
        dims = "\\mathbb R^3" if len(vars_) == 3 else "\\mathbb R^2"
        Q = (f"Sia $U:{dims}\\to\\mathbb R$ un potenziale del campo $F{('(x,y,z)' if len(vars_) == 3 else '(x,y)')}={vec(*F)}$ "
             f"tale che $U{pt(*O)}={c0}$. Quanto vale $U{pt(*P)}$?")
        steps = [f"**Integra la prima componente.** $U=\\int F_1\\,dx$ a meno di una funzione delle altre variabili [[potenziale-metodo]].",
                 f"**Confronta le altre.** Derivando e confrontando con $F_2$" + (" e $F_3$" if len(vars_) == 3 else "") + f" si trova $U={tex(U)}+c$.",
                 f"**Costante.** $U{pt(*O)}={tex(U0)}+c={c0}$, quindi $c={tex(c0 - U0)}$.",
                 f"**Valore.** $U{pt(*P)}={tex(UP)}{'+' if c0 - U0 >= 0 else ''}{tex(c0 - U0)}={tex(val)}$."]
        wrong = [sp.simplify(UP), sp.simplify(UP - c0), sp.simplify(UP + U0), sp.simplify(val + 1), sp.simplify(-val), sp.simplify(val - 2)]
        out.append(mc(rng, f"g07u{i:02d}", CH, "7.2", "Valore di un potenziale", Q, val, wrong,
                      "Si ricostruisce un potenziale integrando una componente alla volta, poi si fissa la costante con la condizione data.",
                      steps, f"$U{pt(*P)}={tex(val)}$", "Dimenticare la costante: il potenziale è definito a meno di una costante, che va fissata con $U(0)$."))
    return out


# ---------------------------------------------------------------- work of a gradient along an ugly curve
def ugly_work():
    specs = [
        (x**2 * y**3 + 3 * x * y, (t**2 + sp.sin(pi * t), t**3 + t * sp.cos(pi * t)**2)),
        (sp.exp(x * y) + x**2, (sp.cos(2 * pi * t) * (1 + t), t * sp.exp(t - 1))),
        (x * sp.sin(pi * y / 2) + y**2, (t * sp.exp(t**2 - 1), sp.sin(pi * t / 2) + t * (1 - t))),
        (x**3 + x * y**2 - y, (t**4 - t**2 * sp.cos(2 * pi * t) + 2 * t * sp.exp(t - 1), t**5 - t + 2 * t * sp.cos(pi * t / 3))),
        (x**2 * y + y**3 * x, (sp.sin(pi * t / 2) + t**3 * (t - 1), 2 * t + sp.sin(pi * t))),
    ]
    out = []
    rng = random.Random(702)
    for i, (U, g) in enumerate(specs, 1):
        P = [sp.expand(sp.diff(U, x)), sp.expand(sp.diff(U, y))]
        A = tuple(sp.simplify(c.subs(t, 0)) for c in g)
        B = tuple(sp.simplify(c.subs(t, 1)) for c in g)
        val = sp.simplify(U.subs({x: B[0], y: B[1]}) - U.subs({x: A[0], y: A[1]}))
        # numeric check of the line integral
        integrand = sum(Pi.subs({x: g[0], y: g[1]}) * sp.diff(gi, t) for Pi, gi in zip(P, g))
        num = sp.N(sp.Integral(integrand, (t, 0, 1)))
        assert abs(float(num) - float(val)) < 1e-8, (U, num, val)
        Q = (f"Il lavoro del campo $F(x,y)={vec(*P)}$ lungo la curva $\\gamma(t)={vec(*g)}$, $t\\in[0,1]$, vale")
        steps = [f"**Non parametrizzare.** La curva è proibitiva; si controlla se il campo è conservativo: $\\partial_yF_1={tex(sp.diff(P[0], y))}=\\partial_xF_2$ su tutto $\\mathbb R^2$, semplicemente connesso [[sempl-conn]].",
                 f"**Potenziale.** $U={tex(U)}$ [[potenziale-metodo]].",
                 f"**Estremi della curva.** $\\gamma(0)={pt(*A)}$ e $\\gamma(1)={pt(*B)}$.",
                 f"**Lavoro.** $U(\\gamma(1))-U(\\gamma(0))={tex(val)}$ [[lavoro-potenziale]]."]
        wrong = [-val, sp.simplify(U.subs({x: B[0], y: B[1]})) + 1, 2 * val, val + 2, 0]
        out.append(mc(rng, f"g07w{i:02d}", CH, "7.2", "Lavoro lungo una curva complicata", Q, val, wrong,
                      "Una curva così brutta è un segnale: il campo è conservativo e il lavoro dipende solo dagli estremi.",
                      steps, f"il lavoro vale ${tex(val)}$", "Sbagliare gli estremi: $\\gamma(0)$ e $\\gamma(1)$ vanno calcolati con cura (seni e coseni in $0$ e $1$)."))
    return out


# ---------------------------------------------------------------- work by direct parametrisation
def direct_work():
    specs = [
        ((-y, x), (2 * sp.cos(t), 2 * sp.sin(t)), (0, pi), "la semicirconferenza $x^2+y^2=4$, $y\\ge0$, da $(2,0)$ a $(-2,0)$"),
        ((y, 0), (t, t**2), (0, 1), "l'arco di parabola $y=x^2$ da $(0,0)$ a $(1,1)$"),
        ((x * y, x), (t, 2 * t), (0, 1), "il segmento da $(0,0)$ a $(1,2)$"),
        ((y**2, x), (sp.cos(t), sp.sin(t)), (0, 2 * pi), "la circonferenza unitaria in senso antiorario"),
        ((x + y, x - y), (t, t**3), (0, 1), "l'arco $y=x^3$ da $(0,0)$ a $(1,1)$"),
        ((-y, x), (sp.cos(t), sp.sin(t)), (0, -2 * pi), "la circonferenza unitaria in senso orario"),
    ]
    out = []
    rng = random.Random(703)
    for i, (F, g, (a, b), desc) in enumerate(specs, 1):
        Fg = [sp.sympify(c).subs({x: g[0], y: g[1]}) for c in F]
        dg = [sp.diff(c, t) for c in g]
        integrand = sp.simplify(sum(f * d for f, d in zip(Fg, dg)))
        val = sp.simplify(sp.integrate(integrand, (t, a, b)))
        speed = sp.sqrt(sum(d**2 for d in dg))
        wrong = [-val, 2 * val, val / 2, val + 1, sp.simplify(val * pi) if not val.has(pi) else val / pi, 1]
        Q = f"Il lavoro del campo $F(x,y)={vec(*F)}$ lungo {desc} vale"
        par = f"$\\gamma(t)={vec(*g)}$, $t$ da ${tex(a)}$ a ${tex(b)}$"
        steps = [f"**Parametrizzazione.** {par} [[curve]].",
                 f"**Formula.** $L=\\int_a^bF(\\gamma(t))\\cdot\\gamma'(t)\\,dt$ [[lavoro]].",
                 f"**Prodotto scalare.** $F(\\gamma(t))\\cdot\\gamma'(t)={tex(integrand)}$.",
                 f"**Integrale.** $L={tex(val)}$."]
        if b < a:
            steps[0] = f"**Parametrizzazione.** Senso orario: $\\gamma(t)=(\\cos t,\\sin t)$ con $t$ da $0$ a $-2\\pi$ (oppure il verso antiorario e poi si cambia segno) [[curve]]."
        out.append(mc(rng, f"g07l{i:02d}", CH, "7.1", "Lavoro di un campo", Q, val, wrong,
                      "Si parametrizza la curva nel verso indicato e si integra $F(\\gamma(t))\\cdot\\gamma'(t)$.",
                      steps, f"il lavoro vale ${tex(val)}$", "Ignorare il verso di percorrenza: invertendolo il lavoro cambia segno."))
    return out


# ---------------------------------------------------------------- Green
def green():
    specs = [
        ((-y**3, x**3), "disc", 1, "il bordo del disco $x^2+y^2\\le1$ (verso antiorario)", 1),
        ((x**2 - y, x + y**2), "ellipse", (2, 3), "l'ellisse $\\frac{x^2}{4}+\\frac{y^2}{9}=1$ (verso antiorario)", 1),
        ((x * y, x**2), "square", 1, "il bordo del quadrato $[0,1]^2$ (verso antiorario)", 1),
        ((sp.exp(x) - y**3, sp.cos(y) + x**3), "disc", 2, "la circonferenza $x^2+y^2=4$ (verso antiorario)", 1),
        ((y**2, 3 * x), "tri", 1, "il bordo del triangolo di vertici $(0,0)$, $(1,0)$, $(0,1)$ (verso antiorario)", 1),
        ((2 * y + sp.exp(x**2), 5 * x + sp.sin(y**2)), "disc", 3, "la circonferenza $x^2+y^2=9$ (verso orario)", -1),
    ]
    out = []
    rng = random.Random(704)
    for i, ((P, Qf), kind, size, desc, orient) in enumerate(specs, 1):
        rot = sp.simplify(sp.diff(Qf, x) - sp.diff(P, y))
        if kind == "disc":
            R = size
            dbl = sp.integrate(sp.integrate(rot.subs({x: sp.Symbol("r") * sp.cos(sp.Symbol("q")), y: sp.Symbol("r") * sp.sin(sp.Symbol("q"))}) * sp.Symbol("r"), (sp.Symbol("r"), 0, R)), (sp.Symbol("q"), 0, 2 * pi))
            how = f"in polari sul disco di raggio ${R}$"
        elif kind == "ellipse":
            a, b = size
            rr, qq = sp.symbols("r q", nonnegative=True)
            dbl = sp.integrate(sp.integrate(rot.subs({x: a * rr * sp.cos(qq), y: b * rr * sp.sin(qq)}) * a * b * rr, (rr, 0, 1)), (qq, 0, 2 * pi))
            how = f"l'area dell'ellisse è $\\pi\\cdot{a}\\cdot{b}$"
        elif kind == "square":
            dbl = sp.integrate(sp.integrate(rot, (y, 0, 1)), (x, 0, 1))
            how = "sul quadrato"
        else:
            dbl = sp.integrate(sp.integrate(rot, (y, 0, 1 - x)), (x, 0, 1))
            how = "sul triangolo $0\\le y\\le1-x$"
        dbl = sp.simplify(dbl)
        val = orient * dbl
        Q = f"Il lavoro del campo $F(x,y)={vec(P, Qf)}$ lungo {desc} vale"
        steps = [f"**Gauss–Green.** Per una curva che è il bordo orientato positivamente di $D$: $\\oint_{{\\partial^+D}}F\\cdot d\\gamma=\\iint_D(\\partial_xF_2-\\partial_yF_1)\\,dx\\,dy$ [[green]].",
                 f"**Integranda.** $\\partial_xF_2-\\partial_yF_1={tex(rot)}$: i termini difficili spariscono.",
                 f"**Integrale doppio.** Calcolato {how}: ${tex(dbl)}$."]
        if orient < 0:
            steps.append("**Verso.** La curva è percorsa in senso orario, cioè negativo: il lavoro è l'opposto.")
        wrong = [-val, 2 * val, val / 2, sp.simplify(val / pi) if val.has(pi) else val * pi, 0, val + 1]
        out.append(mc(rng, f"g07g{i:02d}", CH, "7.4", "Formula di Green", Q, val, wrong,
                      "Curva chiusa che borda un dominio semplice: la formula di Green trasforma il lavoro in un integrale doppio, spesso molto più facile.",
                      steps, f"il lavoro vale ${tex(val)}$", "Usare $\\partial_xF_1+\\partial_yF_2$ (la divergenza) al posto di $\\partial_xF_2-\\partial_yF_1$, o ignorare il verso."))
    return out


# ---------------------------------------------------------------- parameters for a conservative field
def params():
    al = sp.Symbol("alpha", real=True)
    specs = [
        ((al * x * y + y**2, x**2 + 2 * x * y), 2),
        ((3 * x**2 * y + al * y**3, x**3 + 6 * x * y**2), 2),
        ((2 * x * sp.cos(y), al * x**2 * sp.sin(y)), -1),
        ((al * y * sp.exp(x * y) + 1, 3 * x * sp.exp(x * y)), 3),
        ((y**2 + al * x * y, 2 * x * y + 4 * x**2), 8),
    ]
    out = []
    rng = random.Random(705)
    for i, ((P, Qf), a0) in enumerate(specs, 1):
        rot = sp.simplify(sp.diff(Qf, x) - sp.diff(P, y))
        eqs = [rot.subs({x: px, y: py}) for px, py in ((1, 1), (2, 1), (1, 3), (sp.Rational(1, 2), 2))]
        sols = sp.solve(eqs, al)
        sols = [sols[al]] if isinstance(sols, dict) else list(sols)
        assert sp.simplify(rot.subs(al, a0)) == 0
        assert sols == [a0], (P, Qf, sol)
        Q = f"Il campo $F(x,y)={vec(P, Qf)}$ è conservativo su $\\mathbb R^2$ se e solo se"
        steps = [f"**Condizione necessaria.** $F$ conservativo implica $\\partial_yF_1=\\partial_xF_2$ [[irrot]].",
                 f"**Calcolo.** $\\partial_xF_2-\\partial_yF_1={tex(sp.factor(rot))}$, identicamente nullo solo per $\\alpha={a0}$.",
                 f"**Sufficienza.** $\\mathbb R^2$ è semplicemente connesso: per $\\alpha={a0}$ il campo irrotazionale è conservativo [[sempl-conn]]."]
        fm = lambda v: f"$\\alpha={tex(v)}$"  # noqa: E731
        out.append(mc(rng, f"g07p{i:02d}", CH, "7.3", "Campo conservativo con un parametro", Q, a0, [-a0, a0 + 1, a0 - 1, 2 * a0, 0, 1],
                      "Si impone l'uguaglianza delle derivate incrociate; su $\\mathbb R^2$ basta.", steps, f"serve $\\alpha={a0}$",
                      "Confrontare le componenti invece delle derivate incrociate.", fmt=fm))
    return out


BANK = [
    ("7.3", "Il vortice", "Il campo $F(x,y)=\\left(\\frac{-y}{x^2+y^2},\\frac{x}{x^2+y^2}\\right)$ è conservativo su $\\mathbb R^2\\setminus\\{(0,0)\\}$.", False,
     "È irrotazionale, ma il dominio ha un buco: il lavoro lungo la circonferenza unitaria vale $2\\pi\\ne0$.",
     ["**Circuitazione.** Con $\\gamma(t)=(\\cos t,\\sin t)$: $F(\\gamma)\\cdot\\gamma'=1$, quindi $\\oint F\\cdot d\\gamma=2\\pi$ [[vortice]].",
      "**Conclusione.** Un campo conservativo ha lavoro nullo su ogni curva chiusa: non lo è [[conservativo]]."], None,
     "Pensare che irrotazionale basti sempre: serve un dominio semplicemente connesso."),
    ("7.3", "Il vortice su un semipiano", "Il campo $F(x,y)=\\left(\\frac{-y}{x^2+y^2},\\frac{x}{x^2+y^2}\\right)$ è conservativo su $\\{x>0\\}$.", True,
     "Sul semipiano (semplicemente connesso) il vortice è irrotazionale, quindi conservativo; un potenziale è $\\arctan\\frac yx$.",
     ["**Dominio.** $\\{x>0\\}$ è convesso, quindi semplicemente connesso [[sempl-conn]].",
      "**Potenziale.** $\\nabla\\arctan\\frac yx=F$ [[vortice]]."], None, None),
    ("7.3", "Irrotazionale sul piano", "Sia $F\\in C^1(\\mathbb R^2,\\mathbb R^2)$ irrotazionale su tutto $\\mathbb R^2$. Allora $\\oint_\\gamma F\\cdot d\\gamma=0$ per ogni curva chiusa regolare $\\gamma$.", True,
     "$\\mathbb R^2$ è semplicemente connesso: irrotazionale equivale a conservativo.",
     ["**Teorema.** Su un aperto semplicemente connesso un campo irrotazionale è conservativo [[sempl-conn]].",
      "**Conseguenza.** Il lavoro su ogni curva chiusa è nullo [[lavoro-potenziale]]."], None, None),
    ("7.2", "Una sola curva chiusa", "Se $\\oint_\\gamma F\\cdot d\\gamma=0$ per una curva chiusa $\\gamma$, allora $F$ è conservativo.", False,
     "Serve lavoro nullo su **ogni** curva chiusa, non su una.",
     ["**Controesempio.** $F=(0,x)$ e $\\gamma$ il segmento da $(0,0)$ a $(0,1)$ e ritorno: lavoro nullo, ma $\\partial_xF_2=1\\ne0=\\partial_yF_1$ [[conservativo]]."], None, None),
    ("7.2", "Irrotazionale e conservativo", "Un campo $F$ di classe $C^1$ è irrotazionale in $D\\subseteq\\mathbb R^3$ se e solo se è conservativo in $D$.", False,
     "Conservativo implica irrotazionale; il viceversa richiede ipotesi sul dominio.",
     ["**Una freccia.** Se $F=\\nabla U$ allora $\\operatorname{rot}F=0$ [[irrot]].",
      "**L'altra no.** Il vortice (pensato in $\\mathbb R^3$ fuori dall'asse $z$) è irrotazionale ma non conservativo [[vortice]]."], None, None),
    ("7.1", "Verso di percorrenza", "Se $\\psi$ è equivalente a $\\gamma$ con verso opposto, allora $\\displaystyle\\int_\\psi F\\cdot d\\psi=-\\int_\\gamma F\\cdot d\\gamma$.", True,
     "Il lavoro dipende dal verso: invertendolo cambia segno.",
     ["**Cambio di variabile.** Con $\\varphi'<0$ gli estremi si scambiano e compare un segno meno [[lavoro]]."], None, None),
    ("7.4", "Green con la divergenza", "Se $\\gamma=\\partial^+D$ e $F\\in C^1$, allora $\\oint_\\gamma F\\cdot d\\gamma=\\iint_D\\operatorname{div}F\\,dx\\,dy$.", False,
     "Nella formula di Green compare $\\partial_xF_2-\\partial_yF_1$, la terza componente del rotore, non la divergenza.",
     ["**Formula corretta.** $\\oint_{\\partial^+D}F\\cdot d\\gamma=\\iint_D(\\partial_xF_2-\\partial_yF_1)$ [[green]].",
      "**Controesempio.** $F=(x,0)$ sul disco unitario: lavoro $0$, ma $\\iint\\operatorname{div}F=\\pi$."], None, None),
    ("7.4", "Area con Green", "Se $\\gamma=\\partial^+D$, allora $\\operatorname{Area}(D)=\\oint_\\gamma x\\,dy$.", True,
     "È Green con $F=(0,x)$: $\\partial_xF_2-\\partial_yF_1=1$.",
     ["**Green.** $\\oint_{\\partial^+D}(0,x)\\cdot d\\gamma=\\iint_D1=\\operatorname{Area}(D)$ [[green]]."], None, None),
    ("7.2", "Potenziale unico", "Se $U$ e $V$ sono potenziali dello stesso campo su un aperto connesso, allora $U-V$ è costante.", True,
     "$\\nabla(U-V)=0$ su un connesso implica $U-V$ costante.",
     ["**Gradiente nullo.** $\\nabla(U-V)=F-F=0$, e su un aperto connesso questo forza $U-V$ costante [[conservativo]]."], None, None),
    ("7.2", "Lavoro e cammino", "Se $F$ è conservativo su $D$, il lavoro da $p$ a $q$ è lo stesso lungo ogni curva regolare contenuta in $D$ che va da $p$ a $q$.", True,
     "È la caratterizzazione dei campi conservativi: il lavoro dipende solo dagli estremi.",
     ["**Formula.** $\\int_\\gamma F\\cdot d\\gamma=U(q)-U(p)$ [[lavoro-potenziale]]."], None, None),
]



# ---------------------------------------------------------------- outward flux in the plane via the divergence
def flux2d():
    """Outward flux of F across the boundary of D, checked against the boundary integral of P dy - Q dx."""
    def poly_flux(P, Q, verts):
        tot = 0
        for (a, b), (c, d) in zip(verts, verts[1:] + verts[:1]):
            X, Yv = a + (c - a) * t, b + (d - b) * t
            tot += sp.integrate((P.subs({x: X, y: Yv}) * sp.diff(Yv, t) - Q.subs({x: X, y: Yv}) * sp.diff(X, t)), (t, 0, 1))
        return sp.simplify(tot)

    def circ_flux(P, Q, R):
        X, Yv = R * sp.cos(t), R * sp.sin(t)
        return sp.simplify(sp.integrate(P.subs({x: X, y: Yv}) * sp.diff(Yv, t) - Q.subs({x: X, y: Yv}) * sp.diff(X, t), (t, 0, 2 * pi)))

    specs = [  # P, Q, domain kind, data, text of D
        (x ** 3, y ** 3, "disc", 2, "il disco $x^2+y^2\\le4$"),
        (x * y ** 2, x ** 2 * y, "poly", [(0, 0), (1, 0), (1, 2), (0, 2)], "il rettangolo $[0,1]\\times[0,2]$"),
        (x + sp.sin(y), y + sp.exp(x), "poly", [(0, 0), (2, 0), (0, 2)], "il triangolo di vertici $(0,0)$, $(2,0)$, $(0,2)$"),
        (x * sp.exp(y), y - sp.exp(y), "disc", 1, "il disco $x^2+y^2\\le1$"),
        (x ** 2, y ** 2, "poly", [(-1, -1), (1, -1), (1, 1), (-1, 1)], "il quadrato $[-1,1]\\times[-1,1]$"),
        (x ** 2 * y, x - y ** 3, "poly", [(0, 0), (1, 0), (1, 1), (0, 1)], "il quadrato $[0,1]\\times[0,1]$"),
        (x * (x ** 2 + y ** 2), y * (x ** 2 + y ** 2), "disc", 1, "il disco $x^2+y^2\\le1$"),
    ]
    out = []
    rng = random.Random(706)
    for i, (P, Qf, kind, data, Dtxt) in enumerate(specs, 1):
        div = sp.simplify(sp.diff(P, x) + sp.diff(Qf, y))
        if kind == "disc":
            val = sp.simplify(sp.integrate(sp.integrate(div.subs({x: r * sp.cos(th), y: r * sp.sin(th)}) * r, (r, 0, data)), (th, 0, 2 * pi)))
            direct = circ_flux(P, Qf, data)
            how = f"In polari: $\\displaystyle\\int_0^{{2\\pi}}\\!\\!\\int_0^{{{data}}}{tex(sp.simplify(div.subs({x: r * sp.cos(th), y: r * sp.sin(th)})))}\\,r\\,dr\\,d\\theta={tex(val)}$ [[polari-int]]."
        else:
            xs = [p[0] for p in data]
            if len(data) == 4:
                val = sp.integrate(sp.integrate(div, (y, min(p[1] for p in data), max(p[1] for p in data))), (x, min(xs), max(xs)))
                how = f"Su un rettangolo si integra prima in $y$ e poi in $x$: il risultato è ${tex(val)}$ [[fubini]]."
            else:
                val = sp.integrate(sp.integrate(div, (y, 0, 2 - x)), (x, 0, 2))
                how = f"La divergenza è costante: il flusso è ${tex(div)}$ per l'area del triangolo, cioè ${tex(val)}$."
            direct = poly_flux(P, Qf, data)
        assert abs(sp.N(val - direct, 30)) < 1e-12, (i, val, direct)  # the boundary integral may stay unevaluated: compare numerically
        if div == 0 or (kind == "poly" and len(data) == 4 and data[0] == (-1, -1)):
            how += " La simmetria del quadrato annulla i termini dispari [[simmetria]]."
        Q = (f"Sia $F(x,y)={vec(P, Qf)}$ e sia $D$ {Dtxt}. Il flusso di $F$ uscente dal bordo di $D$, cioè "
             f"$\\displaystyle\\oint_{{\\partial D}}F\\cdot n\\,ds$ con $n$ normale esterna, vale")
        steps = [f"**Divergenza.** $\\operatorname{{div}}F=\\partial_xF_1+\\partial_yF_2={tex(div)}$.",
                 "**Teorema della divergenza nel piano.** Il flusso uscente è l'integrale doppio della divergenza: niente parametrizzazioni del bordo [[div-piano]].",
                 f"**Integrale.** {how}"]
        rot = sp.simplify(sp.diff(Qf, x) - sp.diff(P, y))
        if kind == "disc":
            rot_val = sp.integrate(sp.integrate(rot.subs({x: r * sp.cos(th), y: r * sp.sin(th)}) * r, (r, 0, data)), (th, 0, 2 * pi))
        elif len(data) == 4:
            rot_val = sp.integrate(sp.integrate(rot, (y, min(p[1] for p in data), max(p[1] for p in data))), (x, min(xs), max(xs)))
        else:
            rot_val = sp.integrate(sp.integrate(rot, (y, 0, 2 - x)), (x, 0, 2))
        wrong = [sp.simplify(rot_val), -val, 2 * val, val / 2 if val != 0 else 1, val + pi, sp.Integer(0) if val != 0 else pi, 4 * val if val else 2]
        out.append(mc(rng, f"g07f{i:02d}", CH, "7.4", "Flusso uscente nel piano", Q, val, wrong,
                      "Flusso uscente da un dominio del piano: integrale doppio della divergenza.", steps,
                      f"il flusso vale ${tex(val)}$",
                      "Usare il rotore $\\partial_xF_2-\\partial_yF_1$ (che dà la circuitazione, formula di Green) al posto della divergenza." if sp.simplify(rot_val - val) != 0
                      else "Mettersi a parametrizzare i lati uno per uno: il teorema della divergenza evita tutti quei conti."))
    return out


SC3 = [
    ("7.3", "Guscio sferico", "Sia $D=\\{(x,y,z):\\ 1<x^2+y^2+z^2<4\\}$ e sia $F:D\\to\\mathbb R^3$ un campo $C^1$ irrotazionale. Allora $F$ è conservativo.", True,
     "Nello spazio un buco «chiuso», una cavità interna, non impedisce di contrarre le curve.",
     ["**Forma.** $D$ è la palla di raggio $2$ senza la palla chiusa di raggio $1$: una cavità interna, come lo spazio senza un punto.",
      "**Curve chiuse.** Una curva che gira attorno alla cavità si sfila passando sopra o sotto di essa e si contrae: $D$ è semplicemente connesso [[sempl-conn]]."], None,
     "Trattare la cavità come il buco di una corona nel piano: nello spazio le curve possono girarle attorno passando dall'altra parte."),
    ("7.3", "Spazio senza l'asse z", "Sia $D=\\{(x,y,z):\\ x^2+y^2>0\\}$ e sia $F:D\\to\\mathbb R^3$ un campo $C^1$ irrotazionale. Allora $F$ è conservativo.", False,
     "Togliere una retta intera crea un buco che nessuna curva può aggirare.",
     ["**Forma.** $D$ è lo spazio senza l'asse $z$: una circonferenza attorno all'asse non si contrae senza attraversarlo.",
      "**Controesempio.** $F=\\left(\\frac{-y}{x^2+y^2},\\frac{x}{x^2+y^2},0\\right)$ è irrotazionale su $D$ ma ha lavoro $2\\pi$ sulla circonferenza $x^2+y^2=1$, $z=0$ [[vortice]]."], None, None),
    ("7.3", "Cilindro con un tunnel", "Sia $D=\\{(x,y,z):\\ -1<z<1,\\ 1<x^2+y^2<4\\}$ e sia $F:D\\to\\mathbb R^3$ un campo $C^1$ irrotazionale. Allora $F$ è conservativo.", False,
     "Ogni strato orizzontale è una corona, e il buco attraversa tutto il solido: è un tubo spesso.",
     ["**Strati.** Per ogni $z\\in(-1,1)$ lo strato è la corona $1<\\rho<2$: il buco va dal fondo al coperchio.",
      "**Controesempio.** Il campo vortice $\\left(\\frac{-y}{x^2+y^2},\\frac{x}{x^2+y^2},0\\right)$ è irrotazionale su $D$ e ha lavoro $2\\pi$ lungo $\\rho=\\frac32$, $z=0$: non è conservativo [[vortice]] [[sempl-conn]]."], None, None),
    ("7.3", "Palla trafitta da un cilindro", "Sia $D=\\{(x,y,z):\\ x^2+y^2+z^2<4,\\ x^2+y^2>1\\}$ e sia $F:D\\to\\mathbb R^3$ un campo $C^1$ irrotazionale. Allora $F$ è conservativo.", False,
     "Il cilindro $x^2+y^2\\le1$ è illimitato: esce dalla palla sopra e sotto e ci scava un tunnel.",
     ["**Forma.** Si toglie alla palla tutto ciò che sta entro distanza $1$ dall'asse $z$: resta un anello spesso, forato da parte a parte.",
      "**Controesempio.** Il campo vortice attorno all'asse $z$ è irrotazionale su $D$ e ha lavoro $2\\pi$ lungo $\\rho=\\frac32$, $z=0$ [[vortice]] [[sempl-conn]]."], None, None),
    ("7.3", "Ellissoide dentro la sfera", "Sia $D=\\{(x,y,z):\\ x^2+y^2+z^2<9,\\ x^2+\\frac{y^2}{4}+\\frac{z^2}{4}>1\\}$ e sia $F:D\\to\\mathbb R^3$ un campo $C^1$ irrotazionale. Allora $F$ è conservativo.", True,
     "Si controlla se l'ellissoide tolto sta tutto dentro la palla.",
     ["**Ellissoide.** I semiassi sono $1,2,2$: il punto più lontano dall'origine dista $2<3$, quindi l'ellissoide chiuso è interno alla palla.",
      "**Forma.** $D$ è una palla con una cavità interna: semplicemente connesso, quindi irrotazionale implica conservativo [[sempl-conn]]."], None, None),
    ("7.3", "Ellissoide che buca la sfera", "Sia $D=\\{(x,y,z):\\ x^2+y^2+z^2<9,\\ x^2+y^2+\\frac{z^2}{16}>1\\}$ e sia $F:D\\to\\mathbb R^3$ un campo $C^1$ irrotazionale. Allora $F$ è conservativo.", False,
     "Il semiasse lungo $z$ è $4>3$: l'ellissoide sporge dalla sfera sopra e sotto.",
     ["**Ellissoide.** Tocca l'asse $z$ in $z=\\pm4$, fuori dalla palla di raggio $3$: dentro la palla l'ellissoide è un «tappo» che la attraversa da parte a parte.",
      "**Forma.** $D$ è una palla forata lungo l'asse $z$: una curva attorno al foro non si contrae. Il campo vortice attorno all'asse $z$ è irrotazionale su $D$ e non conservativo [[vortice]] [[sempl-conn]]."], None,
     "Guardare solo l'equatore, dove l'ellissoide sta dentro la sfera: conta se esce in alto e in basso."),
    ("7.3", "Una punta che non chiude il buco", "Sia $D=\\{(x,y,z):\\ 0<z<1,\\ z^2<x^2+y^2<4\\}$ e sia $F:D\\to\\mathbb R^3$ un campo $C^1$ irrotazionale. Allora $F$ è conservativo.", False,
     "Il buco è un cono con la punta in basso, ma la quota $z=0$ non fa parte di $D$: ogni strato è una corona.",
     ["**Strati.** Per ogni $z\\in(0,1)$ lo strato è la corona $z<\\rho<2$; il disco pieno, che servirebbe per contrarre le curve, non c'è mai.",
      "**Controesempio.** Il campo vortice attorno all'asse $z$ è irrotazionale su $D$ e ha lavoro $2\\pi$ lungo $\\rho=1$, $z=\\frac12$ [[vortice]] [[sempl-conn]]."], None,
     "Pensare che la punta del cono chiuda il buco: la punta sta sul piano $z=0$, escluso dal dominio."),
    ("7.3", "Una coppa scavata dall'alto", "Sia $D=\\{(x,y,z):\\ -1<z<1,\\ x^2+y^2<4,\\ x^2+y^2>z\\}$ e sia $F:D\\to\\mathbb R^3$ un campo $C^1$ irrotazionale. Allora $F$ è conservativo.", True,
     "Per $z<0$ la condizione $\\rho^2>z$ è sempre vera: sotto il piano $z=0$ gli strati sono dischi pieni.",
     ["**Strati.** Per $z<0$ disco pieno; per $z\\ge0$ si toglie il disco $\\rho\\le\\sqrt z$: una coppa a forma di paraboloide aperta verso l'alto.",
      "**Curve chiuse.** Una curva attorno alla coppa si abbassa sotto $z=0$ e lì si contrae: $D$ è semplicemente connesso [[sempl-conn]]."], None,
     "Vedere un buco attorno all'asse e concludere subito di no: il buco non attraversa il solido."),
    ("7.4", "Divergenza nulla fuori dall'origine", "Sia $F(x,y)=\\left(\\frac{x}{x^2+y^2},\\frac{y}{x^2+y^2}\\right)$. Poiché $\\operatorname{div}F=0$ su $\\mathbb R^2\\setminus\\{(0,0)\\}$, il flusso di $F$ uscente dalla circonferenza $x^2+y^2=1$ è $0$.", False,
     "Il teorema della divergenza vale su un dominio dove $F$ è $C^1$: il disco contiene l'origine.",
     ["**Ipotesi mancante.** $F$ non è definito in $(0,0)$, che sta dentro il disco: il teorema della divergenza non si applica [[div-piano]].",
      "**Calcolo diretto.** Sulla circonferenza $n=(x,y)$ e $F\\cdot n=\\frac{x^2+y^2}{x^2+y^2}=1$: il flusso è la lunghezza, $2\\pi$."], None, None),
]


def exercises():
    return potentials() + ugly_work() + direct_work() + green() + params() + flux2d() + bank("g07v", CH, BANK) + bank("g07k", CH, SC3)
