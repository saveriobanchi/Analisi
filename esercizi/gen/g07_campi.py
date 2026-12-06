"""Chapter 7: work, conservative fields and potentials, Green's formula."""
import random

import sympy as sp

from common import KEEP, bank, mc, pt, tex, x, y, z, t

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


def exercises():
    return potentials() + ugly_work() + direct_work() + green() + params() + bank("g07v", CH, BANK)
