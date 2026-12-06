"""Chapter 6: parametric curves, length, line integrals of the first kind."""
import random

import sympy as sp

from common import KEEP, bank, mc, tex, t

CH = 6
pi = sp.pi
tp = sp.Symbol("t", positive=True)


def speed(g):
    d = [sp.diff(c, tp) for c in g]
    return sp.simplify(sp.sqrt(sp.expand(sum(c**2 for c in d)))), d


def vec(g):
    return "(" + ",\\ ".join(tex(c) for c in g) + ")"


# ---------------------------------------------------------------- lengths
def lengths():
    specs = [
        ((2 * sp.cos(tp), 2 * sp.sin(tp), 3 * tp), (0, 2 * pi)),
        ((tp - sp.sin(tp), 1 - sp.cos(tp)), (0, 2 * pi)),
        ((tp**2, tp**3), (0, 1)),
        ((sp.exp(tp) * sp.cos(tp), sp.exp(tp) * sp.sin(tp)), (0, 1)),
        ((sp.cos(tp)**3, sp.sin(tp)**3), (0, pi / 2)),
        ((tp, sp.cosh(tp)), (0, 1)),
        ((3 * tp**2, 2 * tp**3), (0, 1)),
        ((tp * sp.cos(tp), tp * sp.sin(tp), sp.Rational(2, 3) * sp.sqrt(2) * tp**sp.Rational(3, 2)), (0, 2)),
    ]
    out = []
    rng = random.Random(601)
    for i, (g, (a, b)) in enumerate(specs, 1):
        sp_, d = speed(g)
        # simplifications for the known cases
        if i == 2:
            sp_ = 2 * sp.sin(tp / 2)
        if i == 5:
            sp_ = 3 * sp.sin(tp) * sp.cos(tp)
        L = sp.simplify(sp.integrate(sp_, (tp, a, b)))
        Lnum = float(sp.N(sp.Integral(sp.sqrt(sum(c**2 for c in d)), (tp, a, b))))
        assert abs(float(L) - Lnum) < 1e-9, (g, L, Lnum)
        wrong = [2 * L, L / 2, sp.simplify(L * pi), L + 1, sp.simplify(b - a), sp.simplify(sp.integrate(sum(c**2 for c in d), (tp, a, b)))]
        dim = len(g)
        Q = f"La lunghezza della curva $\\gamma(t)={vec(g)}$, $t\\in[{tex(a)},{tex(b)}]$, vale"
        steps = [f"**Formula.** $\\ell(\\gamma)=\\int_a^b\\|\\gamma'(t)\\|\\,dt$ [[lunghezza]].",
                 f"**Velocità.** $\\gamma'(t)={vec(d)}$.",
                 f"**Modulo.** $\\|\\gamma'(t)\\|={tex(sp_)}$" + (" (con le formule di bisezione o di duplicazione, e il segno giusto sull'intervallo)" if i in (2, 5) else "") + ".",
                 f"**Integrale.** $\\int_{{{tex(a)}}}^{{{tex(b)}}}{tex(sp_)}\\,dt={tex(L)}$."]
        out.append(mc(rng, f"g06l{i:02d}", CH, "6.2", "Lunghezza di una curva", Q, L, wrong,
                      "Si deriva, si calcola il modulo della velocità (spesso diventa un quadrato perfetto o una costante) e si integra.",
                      steps, f"$\\ell={tex(L)}$", "Integrare $\\|\\gamma'\\|^2$ invece di $\\|\\gamma'\\|$, o dimenticare la radice."))
    return out


# ---------------------------------------------------------------- integrals of the first kind
def first_kind():
    x_, y_, z_ = sp.symbols("x y z", real=True)
    specs = [
        (x_ + y_, (tp, 2 * tp), (0, 1), "il segmento da $(0,0)$ a $(1,2)$", "\\gamma(t)=(t,2t),\\ t\\in[0,1]"),
        (x_**2, (2 * sp.cos(tp), 2 * sp.sin(tp)), (0, 2 * pi), "la circonferenza $x^2+y^2=4$", "\\gamma(t)=(2\\cos t,2\\sin t),\\ t\\in[0,2\\pi]"),
        (y_, (sp.cos(tp), sp.sin(tp)), (0, pi), "la semicirconferenza $\\{x^2+y^2=1,\\ y\\ge0\\}$", "\\gamma(t)=(\\cos t,\\sin t),\\ t\\in[0,\\pi]"),
        (z_, (sp.cos(tp), sp.sin(tp), tp), (0, 2 * pi), "l'elica $\\gamma(t)=(\\cos t,\\sin t,t)$, $t\\in[0,2\\pi]$", None),
        (x_ * y_, (3 * sp.cos(tp), 3 * sp.sin(tp)), (0, pi / 2), "l'arco $\\{x^2+y^2=9,\\ x\\ge0,\\ y\\ge0\\}$", "\\gamma(t)=(3\\cos t,3\\sin t),\\ t\\in[0,\\frac\\pi2]"),
        (sp.sqrt(x_**2 + y_**2), (tp * sp.cos(tp), tp * sp.sin(tp)), (0, 1), "la spirale $\\gamma(t)=(t\\cos t,t\\sin t)$, $t\\in[0,1]$", None),
        (x_, (tp, tp**2), (0, 1), "l'arco di parabola $y=x^2$, $0\\le x\\le1$", "\\gamma(t)=(t,t^2),\\ t\\in[0,1]"),
    ]
    out = []
    rng = random.Random(602)
    for i, (f, g, (a, b), desc, par) in enumerate(specs, 1):
        sp_, d = speed(g)
        vars_ = [x_, y_, z_][:len(g)]
        fg = sp.simplify(f.subs(dict(zip(vars_, g))))
        val = sp.simplify(sp.integrate(sp.simplify(fg * sp_), (tp, a, b)))
        nos = sp.simplify(sp.integrate(fg, (tp, a, b)))
        wrong = [nos, 2 * val, val / 2, -val, val + 1, sp.simplify(val * pi)]
        ft = f"({tex(f)})" if f.is_Add else tex(f)
        Q = f"L'integrale $\\displaystyle\\int_\\gamma {ft}\\,ds$, dove $\\gamma$ è {desc}, vale"
        steps = []
        if par:
            steps.append(f"**Parametrizzazione.** ${par}$ [[curve]].")
        steps += [f"**Formula.** $\\int_\\gamma f\\,ds=\\int_a^bf(\\gamma(t))\\,\\|\\gamma'(t)\\|\\,dt$ [[prima-specie]].",
                  f"**Ingredienti.** $f(\\gamma(t))={tex(fg)}$ e $\\|\\gamma'(t)\\|={tex(sp_)}$.",
                  f"**Integrale.** $\\int_{{{tex(a)}}}^{{{tex(b)}}}{tex(sp.simplify(fg * sp_))}\\,dt={tex(val)}$."]
        out.append(mc(rng, f"g06i{i:02d}", CH, "6.3", "Integrale curvilineo di prima specie", Q, val, wrong,
                      "Si parametrizza la curva e si integra $f(\\gamma(t))$ per il modulo della velocità.",
                      steps, f"l'integrale vale ${tex(val)}$", "Dimenticare il fattore $\\|\\gamma'(t)\\|$: senza di esso il risultato dipende dalla parametrizzazione."))
    return out


# ---------------------------------------------------------------- centroids of wires
def wires():
    specs = [(3, (0, pi), "y", "\\{x^2+y^2=9,\\ y\\ge0\\}"), (2, (0, pi / 2), "x", "\\{x^2+y^2=4,\\ x\\ge0,\\ y\\ge0\\}"),
             (1, (pi / 4, 3 * pi / 4), "y", "\\{x^2+y^2=1,\\ y\\ge|x|\\}"), (4, (-pi / 2, pi / 2), "x", "\\{x^2+y^2=16,\\ x\\ge0\\}")]
    out = []
    rng = random.Random(603)
    for i, (R, (a, b), c, D) in enumerate(specs, 1):
        L = R * (b - a)
        g = R * sp.cos(tp) if c == "x" else R * sp.sin(tp)
        mom = sp.integrate(g * R, (tp, a, b))
        val = sp.simplify(mom / L)
        lam = sp.simplify(4 * R / (3 * pi) * (2 if b - a == pi / 2 else 1)) if False else None
        wrong = [sp.simplify(mom), sp.simplify(4 * val / 3), sp.simplify(val / 2), sp.simplify(2 * val), sp.Rational(R, 2)]
        Q = f"Il filo omogeneo $\\Gamma={D}$ ha baricentro con coordinata ${c}_\\Gamma$ uguale a"
        steps = [f"**Formula.** ${c}_\\Gamma=\\dfrac{{\\int_\\Gamma {c}\\,ds}}{{\\ell(\\Gamma)}}$, la densità costante si semplifica [[baricentro]].",
                 f"**Parametrizzazione.** $\\gamma(t)=({R}\\cos t,{R}\\sin t)$, $t\\in[{tex(a)},{tex(b)}]$, con $\\|\\gamma'\\|={R}$ [[prima-specie]].",
                 f"**Lunghezza.** $\\ell={tex(L)}$. **Momento.** $\\int {tex(g)}\\cdot{R}\\,dt={tex(sp.simplify(mom))}$.",
                 f"**Rapporto.** ${c}_\\Gamma={tex(val)}$."]
        if "|x|" in D or (c == "y" and "y\\ge0" in D) or (c == "x" and "x\\ge0\\}" in D):
            steps.insert(1, "**Simmetria.** L'altra coordinata è nulla per simmetria [[simmetria]].")
        out.append(mc(rng, f"g06b{i:02d}", CH, "6.3", "Baricentro di un filo", Q, val, wrong,
                      "Come per le lamine, ma con integrali di prima specie: momento diviso lunghezza.",
                      steps, f"${c}_\\Gamma={tex(val)}$", "Usare la formula della lamina ($\\frac{4R}{3\\pi}$): per un filo è diversa."))
    return out


BANK = [
    ("6.1", "Curva regolare", "La curva $\\gamma(t)=(t^2,t^3)$, $t\\in[-1,1]$, è regolare.", False,
     "Regolare vuol dire $\\gamma\\in C^1$ con $\\gamma'(t)\\ne0$ per ogni $t$.",
     ["**Velocità.** $\\gamma'(t)=(2t,3t^2)$ si annulla in $t=0$: lì la curva ha una cuspide [[curve]]."], None, None),
    ("6.1", "Curva chiusa e semplice", "La curva $\\gamma(t)=(\\cos t,\\sin t)$, $t\\in[0,4\\pi]$, è chiusa e semplice.", False,
     "È chiusa, ma percorre la circonferenza due volte: non è semplice.",
     ["**Chiusa.** $\\gamma(0)=\\gamma(4\\pi)$.", "**Non semplice.** $\\gamma(t)=\\gamma(t+2\\pi)$ per $t\\in(0,2\\pi)$: punti ripetuti all'interno [[curve]]."], None, None),
    ("6.2", "Lunghezza e giri", "La lunghezza di $\\gamma(t)=(\\cos t,\\sin t)$, $t\\in[0,4\\pi]$, è $4\\pi$.", True,
     "La formula della lunghezza conta i giri: due giri della circonferenza unitaria.",
     ["**Calcolo.** $\\|\\gamma'\\|=1$, quindi $\\ell=\\int_0^{4\\pi}1\\,dt=4\\pi$ [[lunghezza]]."], None, None),
    ("6.2", "Lunghezza di un grafico", "Sia $f\\in C^1([a,b])$ e $\\gamma(t)=(t,f(t))$. Allora $\\ell(\\gamma)=\\displaystyle\\int_a^b\\sqrt{1+f'(t)^2}\\,dt$.", True,
     "È la formula della lunghezza con $\\gamma'(t)=(1,f'(t))$.",
     ["**Velocità.** $\\|\\gamma'(t)\\|=\\sqrt{1+f'(t)^2}$ [[lunghezza]]."], None, None),
    ("6.2", "Lunghezza e riparametrizzazione", "Se $\\psi$ è una riparametrizzazione di $\\gamma$ (anche con verso opposto), allora $\\ell(\\psi)=\\ell(\\gamma)$.", True,
     "La lunghezza non dipende né dalla parametrizzazione né dal verso.",
     ["**Cambio di variabile.** Con $t=\\varphi(s)$ si ha $\\|\\psi'(s)\\|=\\|\\gamma'(\\varphi(s))\\|\\,|\\varphi'(s)|$: il valore assoluto assorbe il cambio di verso [[lunghezza]]."], None, None),
    ("6.3", "Prima specie e verso", "Se $\\psi$ è equivalente a $\\gamma$ ma con verso opposto e $\\displaystyle\\int_\\gamma f\\,ds=3$, allora $\\displaystyle\\int_\\psi f\\,ds=-3$.", False,
     "L'integrale di prima specie non dipende dal verso di percorrenza (quello di seconda specie sì).",
     ["**Invarianza.** Come per la lunghezza, nel cambio di variabile compare $|\\varphi'|$: $\\int_\\psi f\\,ds=3$ [[prima-specie]]."], "vale ancora $3$.",
     "Confondere prima e seconda specie: cambia segno il lavoro, non l'integrale rispetto a $ds$."),
    ("6.3", "Integrale di 1", "Per ogni curva regolare $\\gamma$ si ha $\\displaystyle\\int_\\gamma1\\,ds=\\ell(\\gamma)$.", True,
     "Integrare la costante 1 rispetto all'ascissa curvilinea dà la lunghezza.",
     ["**Formula.** $\\int_a^b\\|\\gamma'(t)\\|\\,dt=\\ell(\\gamma)$ [[prima-specie]] [[lunghezza]]."], None, None),
    ("6.1", "Vettore tangente", "Per $\\gamma(t)=(\\cos t,\\sin t,t)$ il versore tangente in $t=0$ è $\\frac{1}{\\sqrt2}(0,1,1)$.", True,
     "Versore tangente $=\\gamma'(t)/\\|\\gamma'(t)\\|$.",
     ["**Velocità.** $\\gamma'(0)=(0,1,1)$, $\\|\\gamma'(0)\\|=\\sqrt2$ [[curve]]."], None, None),
]


def exercises():
    return lengths() + first_kind() + wires() + bank("g06v", CH, BANK)
