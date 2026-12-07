"""Chapter 9: differential equations. Every solution is checked by substitution with SymPy."""
import random

import sympy as sp

from common import KEEP, bank, mc, tex, vf, x

CH = 9
Y = sp.Function("y")
c1, c2 = sp.symbols("c_1 c_2")
A_, B_ = sp.symbols("A B")


def check(sol, ode_lhs_minus_rhs, init):
    """sol: expression in x; ode: function of (y, y', y'') returning an expression that must vanish."""
    d1, d2 = sp.diff(sol, x), sp.diff(sol, x, 2)
    assert sp.simplify(ode_lhs_minus_rhs(sol, d1, d2)) == 0, sol
    for (k, x0, v) in init:
        val = [sol, d1, d2][k].subs(x, x0)
        assert sp.simplify(val - v) == 0, (sol, k, x0, v, val)


def ode_tex(a, b, c):
    """y'' + b y' + c y, written in the usual order."""
    out = ("" if a == 1 else tex(a)) + "y''"
    for k, sym in ((b, "y'"), (c, "y")):
        if k == 0:
            continue
        out += ("+" if k > 0 else "-") + ("" if abs(k) == 1 else str(abs(k))) + sym
    return out


def yf(e):
    return f"$y(x)={tex(e)}$"


# ---------------------------------------------------------------- separable
def separable():
    out = []
    rng = random.Random(901)
    specs = [
        # (ode text, ode residual, x0, y0, solution, wrong list, steps)
        ("y'=2xy^2", lambda s, d, _: d - 2 * x * s**2, 0, sp.Rational(1, 2), 1 / (2 - x**2),
         [1 / (2 + x**2), -1 / (x**2 - sp.Rational(1, 2)), 1 / (2 - 2 * x**2), sp.Rational(1, 2) * sp.exp(x**2)],
         ["**Separa.** $\\frac{dy}{y^2}=2x\\,dx$ (la soluzione costante $y=0$ non soddisfa il dato) [[separabili]].",
          "**Integra.** $-\\frac1y=x^2+c$.", "**Dato.** $y(0)=\\frac12$ dà $c=-2$, quindi $y=\\frac{1}{2-x^2}$."]),
        ("y'=(1+y^2)\\cos x", lambda s, d, _: d - (1 + s**2) * sp.cos(x), 0, 1, sp.tan(sp.sin(x) + sp.pi / 4),
         [sp.tan(sp.sin(x)) + 1, sp.tan(sp.cos(x) + sp.pi / 4), sp.tan(sp.sin(x) - sp.pi / 4), sp.sin(x) + 1],
         ["**Separa.** $\\frac{dy}{1+y^2}=\\cos x\\,dx$ [[separabili]].", "**Integra.** $\\arctan y=\\sin x+c$.",
          "**Dato.** $\\arctan1=\\frac\\pi4=c$, quindi $y=\\tan\\big(\\sin x+\\frac\\pi4\\big)$."]),
        ("y\\,y'=x(1+x^2)^{-1/2}", lambda s, d, _: s * d - x / sp.sqrt(1 + x**2), 0, -2, -sp.sqrt(2 * sp.sqrt(1 + x**2) + 2),
         [sp.sqrt(2 * sp.sqrt(1 + x**2) + 2), -sp.sqrt(2 * sp.sqrt(1 + x**2) - 2 + 4), -sp.sqrt(sp.sqrt(1 + x**2) + 3), -2 * sp.sqrt(1 + x**2)],
         ["**Separa.** $y\\,dy=\\frac{x}{\\sqrt{1+x^2}}dx$ [[separabili]].", "**Integra.** $\\frac{y^2}{2}=\\sqrt{1+x^2}+c$.",
          "**Dato.** $2=1+c$, $c=1$: $y^2=2\\sqrt{1+x^2}+2$.", "**Segno.** $y(0)=-2<0$: si prende la radice negativa."]),
        ("y'=e^{x-y}", lambda s, d, _: d - sp.exp(x - s), 0, 1, sp.log(sp.exp(x) + sp.E - 1),
         [sp.log(sp.exp(x) + sp.E), x + 1, sp.log(sp.exp(x)) + sp.E - 1, sp.log(sp.E - sp.exp(x) + 1)],
         ["**Separa.** $e^y\\,dy=e^x\\,dx$ [[separabili]].", "**Integra.** $e^y=e^x+c$.", "**Dato.** $e=1+c$, quindi $y=\\ln(e^x+e-1)$."]),
        ("y'=\\frac{3x^2}{2y}", lambda s, d, _: 2 * s * d - 3 * x**2, 0, 2, sp.sqrt(x**3 + 4),
         [-sp.sqrt(x**3 + 4), sp.sqrt(x**3) + 2, sp.sqrt(x**3 / 2 + 4), sp.sqrt(3 * x**3 + 4)],
         ["**Separa.** $2y\\,dy=3x^2\\,dx$ [[separabili]].", "**Integra.** $y^2=x^3+c$.", "**Dato.** $c=4$, e $y(0)=2>0$: $y=\\sqrt{x^3+4}$."]),
        ("y'=y(1-y)", lambda s, d, _: d - s * (1 - s), 0, sp.Rational(1, 2), 1 / (1 + sp.exp(-x)),
         [1 / (1 + sp.exp(x)), sp.exp(x) / 2, 1 / (2 + sp.exp(-x)), 1 - sp.exp(-x) / 2],
         ["**Soluzioni costanti.** $y=0$ e $y=1$; il dato $\\frac12$ sta in mezzo, quindi $0<y<1$ sempre [[autonome]].",
          "**Separa.** $\\frac{dy}{y(1-y)}=dx$ e $\\frac{1}{y(1-y)}=\\frac1y+\\frac{1}{1-y}$ [[separabili]].",
          "**Integra.** $\\ln\\frac{y}{1-y}=x+c$, con $c=0$ dal dato.", "**Esplicita.** $y=\\frac{1}{1+e^{-x}}$."]),
        ("y'=(2+8y^2)(x-1)", lambda s, d, _: d - (2 + 8 * s**2) * (x - 1), 0, 0, sp.tan(2 * x**2 - 4 * x) / 2,
         [sp.tan(x**2 - 2 * x) / 2, 2 * sp.tan(2 * x**2 - 4 * x), sp.tan(2 * x**2 - 4 * x) / 4, sp.atan(2 * x**2 - 4 * x) / 2],
         ["**Separa.** $\\frac{dy}{2+8y^2}=(x-1)\\,dx$ [[separabili]].",
          "**Integra.** $\\int\\frac{dy}{2(1+4y^2)}=\\frac14\\arctan(2y)$, quindi $\\frac14\\arctan(2y)=\\frac{x^2}{2}-x+c$.",
          "**Dato.** $c=0$: $\\arctan(2y)=2x^2-4x$, $y=\\frac12\\tan(2x^2-4x)$ (vicino a $x=0$, dove l'argomento della tangente resta in $(-\\frac\\pi2,\\frac\\pi2)$)."]),
        ("y'=-\\frac{y}{x}\\ \\ (x>0)", lambda s, d, _: x * d + s, 1, 3, 3 / x,
         [3 * x, 3 - sp.log(x), 3 * sp.exp(1 - x), 3 / x**2],
         ["**Separa.** $\\frac{dy}{y}=-\\frac{dx}{x}$ [[separabili]].", "**Integra.** $\\ln|y|=-\\ln x+c$, cioè $y=\\frac{K}{x}$.", "**Dato.** $K=3$."]),
    ]
    for i, (ot, res, x0, y0, sol, wrong, steps) in enumerate(specs, 1):
        check(sol, res, [(0, x0, y0)])
        Q = f"La soluzione del problema di Cauchy ${ot}$, $y({x0})={tex(y0)}$, è"
        out.append(mc(rng, f"g09s{i:02d}", CH, "9.2", "Equazione a variabili separabili", Q, sol, wrong,
                      "Variabili separabili: si separano $y$ e $x$, si integra, si impone il dato e si esplicita con il segno giusto.",
                      steps, f"la soluzione è {yf(sol)}", "Dimenticare la costante prima di esplicitare, o scegliere il segno della radice senza guardare il dato.", fmt=yf))
    return out


# ---------------------------------------------------------------- linear first order
def linear1():
    out = []
    rng = random.Random(902)
    specs = [
        ("y'+2y=e^x", lambda s, d, _: d + 2 * s - sp.exp(x), 0, 1, sp.exp(x) / 3 + sp.Rational(2, 3) * sp.exp(-2 * x),
         [sp.exp(x) / 3 + sp.exp(-2 * x), sp.exp(x) - sp.exp(-2 * x) + sp.exp(-2 * x), sp.exp(x) / 3 + sp.Rational(2, 3) * sp.exp(2 * x), sp.exp(-2 * x)],
         "a(x)=2", "A(x)=2x", "e^{2x}", "\\int e^{3x}\\,dx=\\frac{e^{3x}}{3}"),
        ("y'+\\frac{y}{x}=x^2\\ \\ (x>0)", lambda s, d, _: d + s / x - x**2, 1, 1, x**3 / 4 + sp.Rational(3, 4) / x,
         [x**3 / 4 + 1 / x, x**3 / 3 + sp.Rational(2, 3) / x, x**3 / 4 + sp.Rational(3, 4) * x, x**2],
         "a(x)=\\frac1x", "A(x)=\\ln x", "x", "\\int x^3\\,dx=\\frac{x^4}{4}"),
        ("y'-2xy=x", lambda s, d, _: d - 2 * x * s - x, 0, 0, (sp.exp(x**2) - 1) / 2,
         [(1 - sp.exp(-x**2)) / 2, sp.exp(x**2) - 1, (sp.exp(x**2) + 1) / 2, x**2 / 2],
         "a(x)=-2x", "A(x)=-x^2", "e^{-x^2}", "\\int xe^{-x^2}\\,dx=-\\frac{e^{-x^2}}{2}"),
        ("y'+y\\cos x=\\cos x", lambda s, d, _: d + s * sp.cos(x) - sp.cos(x), 0, 3, 1 + 2 * sp.exp(-sp.sin(x)),
         [3 * sp.exp(-sp.sin(x)), 1 + 2 * sp.exp(sp.sin(x)), 3 + sp.sin(x), 1 + 2 * sp.exp(-sp.cos(x))],
         "a(x)=\\cos x", "A(x)=\\sin x", "e^{\\sin x}", "\\int\\cos x\\,e^{\\sin x}\\,dx=e^{\\sin x}"),
        ("y'-y=x", lambda s, d, _: d - s - x, 0, 0, sp.exp(x) - x - 1,
         [sp.exp(x) - x, -x - 1, sp.exp(-x) + x - 1, x * sp.exp(x)],
         "a(x)=-1", "A(x)=-x", "e^{-x}", "\\int xe^{-x}\\,dx=-(x+1)e^{-x}"),
        ("y'+\\frac{2y}{x}=\\frac{1}{x}\\ \\ (x>0)", lambda s, d, _: d + 2 * s / x - 1 / x, 1, 1, sp.Rational(1, 2) + 1 / (2 * x**2),
         [sp.Rational(1, 2) + 1 / (2 * x), 1 / x**2, sp.Rational(1, 2) + x**2 / 2, 1 - sp.log(x)],
         "a(x)=\\frac2x", "A(x)=2\\ln x", "x^2", "\\int x\\,dx=\\frac{x^2}{2}"),
    ]
    for i, (ot, res, x0, y0, sol, wrong, a, Aa, mu, intg) in enumerate(specs, 1):
        check(sol, res, [(0, x0, y0)])
        Q = f"La soluzione del problema di Cauchy ${ot}$, $y({x0})={tex(y0)}$, è"
        steps = [f"**Forma.** $y'+a(x)y=b(x)$ con ${a}$: si moltiplica per $e^{{A(x)}}$, con ${Aa}$ una primitiva di $a$ [[lineari1]].",
                 f"**Fattore integrante.** $e^{{A(x)}}={mu}$: il primo membro diventa $\\big({mu}\\,y\\big)'$.",
                 f"**Integra.** Serve ${intg}$; poi si divide per ${mu}$ e si aggiunge la costante.",
                 f"**Dato iniziale.** Imponendo $y({x0})={tex(y0)}$: {yf(sol)}."]
        out.append(mc(rng, f"g09l{i:02d}", CH, "9.3", "Lineare del primo ordine", Q, sol, wrong,
                      "Lineare del primo ordine: fattore integrante $e^{A(x)}$, poi si integra e si impone il dato.",
                      steps, f"la soluzione è {yf(sol)}", "Sbagliare il segno di $A(x)$ nel fattore integrante.", fmt=yf))
    return out


# ---------------------------------------------------------------- characteristic equation
def general2():
    out = []
    rng = random.Random(903)
    specs = [
        ((1, -3, 2), c1 * sp.exp(x) + c2 * sp.exp(2 * x), [c1 * sp.exp(-x) + c2 * sp.exp(-2 * x), c1 * sp.exp(x) + c2 * x * sp.exp(x), c1 * sp.cos(x) + c2 * sp.sin(2 * x)]),
        ((1, 0, 4), c1 * sp.cos(2 * x) + c2 * sp.sin(2 * x), [c1 * sp.exp(2 * x) + c2 * sp.exp(-2 * x), c1 * sp.cos(4 * x) + c2 * sp.sin(4 * x), (c1 + c2 * x) * sp.exp(2 * x)]),
        ((1, 2, 5), sp.exp(-x) * (c1 * sp.cos(2 * x) + c2 * sp.sin(2 * x)), [sp.exp(x) * (c1 * sp.cos(2 * x) + c2 * sp.sin(2 * x)), sp.exp(-2 * x) * (c1 * sp.cos(x) + c2 * sp.sin(x)), c1 * sp.exp(-x) + c2 * sp.exp(-5 * x)]),
        ((1, -4, 4), (c1 + c2 * x) * sp.exp(2 * x), [c1 * sp.exp(2 * x) + c2 * sp.exp(-2 * x), c1 * sp.exp(2 * x), (c1 + c2 * x) * sp.exp(-2 * x)]),
        ((1, 1, 0), c1 + c2 * sp.exp(-x), [c1 + c2 * sp.exp(x), c1 * x + c2 * sp.exp(-x), c1 * sp.cos(x) + c2 * sp.sin(x)]),
        ((1, -2, 10), sp.exp(x) * (c1 * sp.cos(3 * x) + c2 * sp.sin(3 * x)), [sp.exp(-x) * (c1 * sp.cos(3 * x) + c2 * sp.sin(3 * x)), sp.exp(3 * x) * (c1 * sp.cos(x) + c2 * sp.sin(x)), c1 * sp.exp(x) + c2 * sp.exp(3 * x)]),
        ((1, 0, -9), c1 * sp.exp(3 * x) + c2 * sp.exp(-3 * x), [c1 * sp.cos(3 * x) + c2 * sp.sin(3 * x), c1 * sp.exp(9 * x) + c2 * sp.exp(-9 * x), (c1 + c2 * x) * sp.exp(3 * x)]),
    ]
    lam = sp.Symbol("lambda")
    for i, ((a, b, c), sol, wrong) in enumerate(specs, 1):
        check(sol, lambda s, d, dd: a * dd + b * d + c * s, [])
        ode = ode_tex(a, b, c)
        roots = sp.roots(lam**2 * a + b * lam + c, lam)
        rt = ", ".join(f"\\lambda={tex(rr)}" + (" (doppia)" if mlt == 2 else "") for rr, mlt in roots.items())
        Q = f"L'integrale generale di ${ode}=0$ è (con $c_1,c_2\\in\\mathbb R$)"
        steps = [f"**Equazione caratteristica.** ${tex(a * lam**2 + b * lam + c)}=0$ [[car]].",
                 f"**Radici.** ${rt}$.",
                 "**Regola.** Due radici reali distinte: $c_1e^{\\lambda_1x}+c_2e^{\\lambda_2x}$; radice doppia: $(c_1+c_2x)e^{\\lambda x}$; complesse $\\alpha\\pm i\\beta$: $e^{\\alpha x}(c_1\\cos\\beta x+c_2\\sin\\beta x)$.",
                 f"**Qui.** $y={tex(sol)}$."]
        out.append(mc(rng, f"g09c{i:02d}", CH, "9.4", "Lineare omogenea a coefficienti costanti", Q, sol, wrong,
                      "Equazione caratteristica, radici, e la forma della soluzione dipende dal tipo di radici.",
                      steps, f"l'integrale generale è $y={tex(sol)}$", "Con radici complesse $\\alpha\\pm i\\beta$, scambiare $\\alpha$ e $\\beta$.", fmt=lambda e: f"$y={tex(e)}$"))
    return out


def cauchy2():
    out = []
    rng = random.Random(904)
    specs = [((1, -5, 6), 0, 1, 0), ((1, 0, 1), 0, 2, 3), ((1, 2, 1), 0, 1, 0), ((1, -1, 0), 0, 2, 1), ((1, 4, 13), 0, 0, 3)]
    for i, ((a, b, c), x0, v0, v1) in enumerate(specs, 1):
        f = sp.Function("f")
        sol = sp.dsolve(a * f(x).diff(x, 2) + b * f(x).diff(x) + c * f(x), f(x), ics={f(x0): v0, f(x).diff(x).subs(x, x0): v1}).rhs
        sol = sp.simplify(sp.expand(sol))
        check(sol, lambda s, d, dd: a * dd + b * d + c * s, [(0, x0, v0), (1, x0, v1)])
        gen = sp.dsolve(a * f(x).diff(x, 2) + b * f(x).diff(x) + c * f(x), f(x)).rhs
        ode = ode_tex(a, b, c)
        # wrong: swap the two initial conditions, wrong sign of derivative condition
        alt1 = sp.simplify(sp.dsolve(a * f(x).diff(x, 2) + b * f(x).diff(x) + c * f(x), f(x), ics={f(x0): v1, f(x).diff(x).subs(x, x0): v0}).rhs)
        alt2 = sp.simplify(sp.dsolve(a * f(x).diff(x, 2) + b * f(x).diff(x) + c * f(x), f(x), ics={f(x0): v0, f(x).diff(x).subs(x, x0): -v1 if v1 else 1}).rhs)
        alt3 = sp.simplify(sp.dsolve(a * f(x).diff(x, 2) - b * f(x).diff(x) + c * f(x), f(x), ics={f(x0): v0, f(x).diff(x).subs(x, x0): v1}).rhs)
        Q = f"La soluzione del problema di Cauchy ${ode}=0$, $y(0)={v0}$, $y'(0)={v1}$, è"
        gtex = tex(gen).replace("C_{1}", "c_1").replace("C_{2}", "c_2")
        steps = [f"**Integrale generale.** $y={gtex}$ [[car]].",
                 "**Condizioni.** Si impongono $y(0)$ e $y'(0)$: un sistema lineare $2\\times2$ in $c_1,c_2$.",
                 f"**Soluzione.** {yf(sol)}."]
        out.append(mc(rng, f"g09k{i:02d}", CH, "9.4", "Problema di Cauchy del secondo ordine", Q, sol, [alt1, alt2, alt3, 2 * sol],
                      "Integrale generale dall'equazione caratteristica, poi le due condizioni iniziali.",
                      steps, f"la soluzione è {yf(sol)}", "Imporre $y'(0)$ derivando male l'integrale generale (il fattore $\\lambda$ davanti all'esponenziale).", fmt=yf))
    return out


# ---------------------------------------------------------------- particular solutions (similarity)
def similarity():
    out = []
    rng = random.Random(905)
    C_ = sp.Symbol("C")
    specs = [
        ("y''+y=xe^x", "(Ax+B)e^x", ["Axe^x", "Ax^2e^x", "(Ax+B)\\cos x"], "$\\lambda=\\pm i$; il termine $xe^x$ ha $\\mu=1$, che non è radice", 0),
        ("y''-y=e^x", "Axe^x", ["Ae^x", "Ax^2e^x", "A\\cosh x"], "$\\lambda=\\pm1$; $\\mu=1$ è radice semplice: si moltiplica per $x$", 1),
        ("y''+4y=\\sin(2x)", "x\\big(A\\cos(2x)+B\\sin(2x)\\big)", ["A\\sin(2x)", "A\\cos(2x)+B\\sin(2x)", "Ax\\sin(2x)"], "$\\lambda=\\pm2i$; $\\mu=2i$ è radice: si moltiplica per $x$", 1),
        ("y''-2y'+y=e^x", "Ax^2e^x", ["Ae^x", "Axe^x", "(Ax+B)e^x"], "$\\lambda=1$ doppia; $\\mu=1$ è radice doppia: si moltiplica per $x^2$", 2),
        ("y''+y'=x", "x(Ax+B)", ["Ax+B", "Ax", "Ax^2"], "$\\lambda=0,\\ -1$; un polinomio corrisponde a $\\mu=0$, che è radice semplice: si moltiplica per $x$", 1),
        ("y''+y=e^x(x^2-1)", "(Ax^2+Bx+C)e^x", ["Ax^2e^x", "(Ax^2+B)e^x", "x(Ax^2+Bx+C)e^x"], "$\\lambda=\\pm i$; $\\mu=1$ non è radice, e il polinomio ha grado 2: serve un polinomio completo di grado 2", 0),
        ("y''-3y'+2y=e^{3x}", "Ae^{3x}", ["Axe^{3x}", "Ae^{x}+Be^{2x}", "Ax^2e^{3x}"], "$\\lambda=1,\\ 2$; $\\mu=3$ non è radice", 0),
        ("y''+2y'+2y=e^{-x}\\cos x", "xe^{-x}\\big(A\\cos x+B\\sin x\\big)", ["e^{-x}\\big(A\\cos x+B\\sin x\\big)", "Axe^{-x}\\cos x", "Ae^{-x}\\cos x"], "$\\lambda=-1\\pm i$; $\\mu=-1+i$ è radice: si moltiplica per $x$", 1),
    ]
    for i, (ode, right, wrong, why, mult) in enumerate(specs, 1):
        Q = f"Per l'equazione ${ode}$, il metodo di somiglianza suggerisce una soluzione particolare della forma"
        steps = ["**Regola.** Se il termine noto è $e^{\\mu x}P(x)$ (o con $\\cos$, $\\sin$), si cerca $x^m e^{\\mu x}Q(x)$ con $\\deg Q=\\deg P$ e $m$ la molteplicità di $\\mu$ come radice caratteristica [[somiglianza]].",
                 f"**Radici caratteristiche.** {why} [[car]].",
                 f"**Forma.** $y_P={right}$" + (f" (molteplicità $m={mult}$)." if mult else ".")]
        out.append(mc(rng, f"g09p{i:02d}", CH, "9.5", "Forma della soluzione particolare", Q, f"${right}$", [f"${w}$" for w in wrong],
                      "Si confronta l'esponente del termine noto con le radici dell'equazione caratteristica.",
                      steps, f"si cerca $y_P={right}$", "Dimenticare la risonanza: se $\\mu$ è radice, la forma «naturale» risolve l'omogenea e non può funzionare.", fmt=KEEP))
    return out


def particular_values():
    """Find y_P explicitly; options are functions."""
    out = []
    rng = random.Random(906)
    specs = [((1, 0, 1), sp.exp(x) * (x**2 - 1)), ((1, 1, 0), sp.exp(x) * (x**2 - 1)), ((1, -1, 0), x), ((1, 0, -1), sp.exp(2 * x)), ((1, 0, 4), sp.cos(x))]
    f = sp.Function("f")
    for i, ((a, b, c), g) in enumerate(specs, 1):
        gen = sp.dsolve(a * f(x).diff(x, 2) + b * f(x).diff(x) + c * f(x) - g, f(x)).rhs
        yp = sp.simplify(gen.subs({sp.Symbol("C1"): 0, sp.Symbol("C2"): 0}))
        yp = sp.factor(yp) if yp.has(sp.exp) else sp.expand(yp)
        check(yp, lambda s, d, dd: a * dd + b * d + c * s - g, [])
        ode = ode_tex(a, b, c)
        wrong = [sp.expand(-yp) if not yp.has(sp.exp) else sp.factor(-yp), sp.factor(2 * yp), sp.expand(yp + x), g]
        Q = f"Una soluzione particolare dell'equazione ${ode}={tex(g)}$ è"
        steps = ["**Metodo.** Si sceglie la forma con la somiglianza, si sostituisce e si confrontano i coefficienti [[somiglianza]].",
                 f"**Oppure, più in fretta.** Si sostituiscono le opzioni nell'equazione: solo $y_P={tex(yp)}$ dà ${tex(g)}$ [[struttura]].",
                 f"**Verifica.** Sostituendo $y_P={tex(yp)}$ nel primo membro si ottiene esattamente ${tex(g)}$."]
        out.append(mc(rng, f"g09q{i:02d}", CH, "9.5", "Soluzione particolare", Q, yp, wrong,
                      "In un test conviene spesso verificare le opzioni sostituendole: è più veloce che risolvere.",
                      steps, f"$y_P={tex(yp)}$", "Fermarsi alla forma senza controllare i coefficienti.", fmt=lambda e: f"$y_P={tex(e)}$"))
    return out


# ---------------------------------------------------------------- parameter in the initial datum
def param_limits():
    out = []
    al = sp.Symbol("alpha", real=True)
    t_ = sp.Symbol("t", real=True)
    specs = [((1, 0, -1), 1, "y''-y=1"), ((1, -3, 2), 2, "y''-3y'+2y=2"), ((1, 1, -2), -4, "y''+y'-2y=-4")]
    f = sp.Function("f")
    for i, ((a, b, c), g, ode) in enumerate(specs, 1):
        sol = sp.simplify(sp.dsolve(a * f(t_).diff(t_, 2) + b * f(t_).diff(t_) + c * f(t_) - g, f(t_), ics={f(0): al, f(t_).diff(t_).subs(t_, 0): 0}).rhs)
        lam_max = max(sp.roots(a * sp.Symbol("l")**2 + b * sp.Symbol("l") + c).keys())
        coef = sp.simplify(sp.limit(sol * sp.exp(-lam_max * t_), t_, sp.oo))
        crit = sp.solve(coef, al)[0]
        sign_pos = sp.simplify(coef.subs(al, crit + 1)) > 0
        right = f"\\alpha<{tex(crit)}" if sign_pos else f"\\alpha>{tex(crit)}"
        wrongs = [f"\\alpha>{tex(crit)}" if sign_pos else f"\\alpha<{tex(crit)}", f"\\alpha={tex(crit)}", "\\alpha\\ne" + tex(crit), "\\text{per ogni }\\alpha"]
        Q = f"Sia $\\alpha\\in\\mathbb R$ e $y$ la soluzione di ${ode}$, $y(0)=\\alpha$, $y'(0)=0$. Si ha $\\lim_{{t\\to+\\infty}}y(t)=-\\infty$ se e solo se"
        solt = sp.collect(sp.expand(sol), [sp.exp(k * t_) for k in (3, 2, 1, -1, -2)], sp.factor)
        steps = [f"**Soluzione.** $y(t)={tex(solt)}$ [[car]] [[struttura]].",
                 f"**Termine dominante.** Per $t\\to+\\infty$ domina $e^{{{tex(lam_max * t_)}}}$, con coefficiente ${tex(sp.factor(coef))}$.",
                 f"**Segno.** Il limite è $-\\infty$ se il coefficiente è negativo: ${right}$. Per $\\alpha={tex(crit)}$ il termine dominante sparisce e il limite è finito."]
        out.append(mc(random.Random(907 + i), f"g09a{i:02d}", CH, "9.5", "Comportamento all'infinito", Q, f"${right}$", [f"${w}$" for w in wrongs],
                      "Si risolve con il dato generico, si isola il termine esponenziale dominante e se ne studia il segno del coefficiente.",
                      steps, f"serve ${right}$", "Dimenticare il caso in cui il coefficiente dominante si annulla.", fmt=KEEP))
    return out


# ---------------------------------------------------------------- qualitative (autonomous) true/false
def qualitative():
    out = []
    specs = [
        ("y'=(y-1)(y-3)", 2, "decrescente", True, "Tra $1$ e $3$ il secondo membro è negativo: $y'<0$.", "1", "3"),
        ("y'=(y-1)(y-3)", 4, "crescente", True, "Sopra $3$ il secondo membro è positivo.", "3", None),
        ("y'=y^2-4", 0, "limitata", True, "Il dato $0$ sta tra le soluzioni costanti $-2$ e $2$: per unicità la soluzione resta lì.", "-2", "2"),
        ("y'=-y^4-1", 1, "crescente", False, "$y'=-y^4-1<0$ sempre: la soluzione è decrescente.", None, None),
        ("y'=y^3+1", 0, "crescente", True, "Vicino al dato $y^3+1>0$; inoltre $y$ non può attraversare la soluzione costante $y=-1$.", "-1", None),
        ("y'=y(y-2)^2", 1, "decrescente", False, "Tra $0$ e $2$ si ha $y>0$ e $(y-2)^2>0$: $y'>0$, crescente.", "0", "2"),
        ("y'=\\sin y", 1, "limitata", True, "Le soluzioni costanti $y=0$ e $y=\\pi$ racchiudono il dato: $0<y<\\pi$ sempre.", "0", "\\pi"),
    ]
    for i, (ode, y0, prop, ans, why, lo, hi) in enumerate(specs, 1):
        Q = f"Si consideri il problema di Cauchy ${ode}$, $y(0)={y0}$. La soluzione è {prop} sul suo intervallo di definizione."
        steps = ["**Esistenza e unicità.** Il secondo membro è $C^1$: c'è un'unica soluzione locale e due soluzioni non si incrociano [[cauchy]].",
                 f"**Soluzioni costanti e segno.** {why} [[autonome]]."]
        if lo or hi:
            steps.append("**Barriere.** Le soluzioni costanti fanno da barriera: la soluzione non può raggiungerle in tempo finito.")
        out.append(vf(f"g09u{i:02d}", CH, "9.1", "Studio qualitativo", Q, ans,
                      "Equazione autonoma $y'=f(y)$: le soluzioni costanti sono gli zeri di $f$, e il segno di $f$ dà la monotonia.",
                      steps, None, "Cercare di risolvere esplicitamente: basta il segno del secondo membro."))
    return out


BANK = [
    ("9.1", "Esistenza globale per le lineari", "L'equazione $y'+e^{x^2}y=1$ ha almeno una soluzione definita su tutto $\\mathbb R$.", True,
     "Lineare con coefficienti continui su $\\mathbb R$: ogni soluzione è definita su tutto $\\mathbb R$.",
     ["**Teorema.** Per $y'=a(x)y+b(x)$ con $a,b$ continue su $I$, ogni soluzione massimale è definita su tutto $I$ [[globale]]."], None, None),
    ("9.1", "Unicità e radice", "Il problema $y'=2\\sqrt{|y|}$, $y(0)=0$ ha un'unica soluzione definita su $\\mathbb R$.", False,
     "Il secondo membro non è lipschitziano vicino a $y=0$: l'unicità cade.",
     ["**Due soluzioni.** $y\\equiv0$ e $y=x^2$ per $x\\ge0$ (e $0$ per $x<0$) risolvono entrambe il problema [[cauchy]]."], None,
     "Pensare che continuità basti per l'unicità: serve la lipschitzianità (ad esempio $f\\in C^1$)."),
    ("9.5", "Sovrapposizione", "Se $u$ risolve $y''+4y'+9y=0$ e $v$ risolve $y''+4y'+9y=e^t\\cos t$, allora $w=u-2v$ risolve $y''+4y'+9y=e^t\\cos t$.", False,
     "Per linearità $w$ risolve l'equazione con termine noto $-2e^t\\cos t$.",
     ["**Linearità.** $L[u-2v]=L[u]-2L[v]=0-2e^t\\cos t$ [[struttura]]."], None, None),
    ("9.5", "Struttura delle soluzioni", "Se $y_O$ risolve l'omogenea e $y_P$ la completa, allora $\\alpha y_O+\\beta y_P$ risolve la completa se e solo se $\\beta=1$.", True,
     "$L[\\alpha y_O+\\beta y_P]=\\beta f$: coincide con $f$ solo per $\\beta=1$ (se $f\\not\\equiv0$).",
     ["**Linearità.** $L[\\alpha y_O+\\beta y_P]=\\alpha\\cdot0+\\beta f$ [[struttura]]."], None, None),
    ("9.5", "Integrale generale", "L'integrale generale di $y''+ay'+by=f$ è $\\alpha y_O+\\beta y_P$, con $y_O$ una soluzione dell'omogenea e $\\alpha,\\beta\\in\\mathbb R$.", False,
     "Servono due soluzioni indipendenti dell'omogenea, e il coefficiente di $y_P$ deve essere 1.",
     ["**Forma giusta.** $y=c_1y_1+c_2y_2+y_P$, con $y_1,y_2$ indipendenti [[struttura]]."], None, None),
    ("9.3", "Prodotto di soluzioni", "Se $y_f$ risolve $y'+y=f$ e $y_g$ risolve $y'+y=g$, allora $y_fy_g$ risolve $y'+y=fg$.", False,
     "Le equazioni lineari si comportano bene con somme e multipli, non con i prodotti.",
     ["**Controesempio.** $f=g=0$ e $y_f=y_g=e^{-x}$. Il prodotto è $e^{-2x}$ e $(e^{-2x})'+e^{-2x}=-e^{-2x}\\ne0=fg$ [[struttura]]."], None, None),
    ("9.1", "Soluzione verificata", "Il problema di Cauchy $y'=2ty^2$, $y(1)=2$ ammette la soluzione $y(t)=\\frac{2}{3-2t^2}$.", True,
     "Basta verificare equazione e dato.",
     ["**Dato.** $y(1)=\\frac{2}{1}=2$.", "**Equazione.** $y'=\\frac{8t}{(3-2t^2)^2}=2t\\cdot\\frac{4}{(3-2t^2)^2}=2ty^2$ [[separabili]]."], None, None),
    ("9.4", "Soluzioni oscillanti", "Tutte le soluzioni di $y''+2y'+5y=0$ tendono a $0$ per $x\\to+\\infty$.", True,
     "Radici $-1\\pm2i$: parte reale negativa.",
     ["**Integrale generale.** $e^{-x}(c_1\\cos2x+c_2\\sin2x)$, e $e^{-x}\\to0$ mentre il resto è limitato [[car]]."], None, None),
    ("9.4", "Soluzioni limitate", "Tutte le soluzioni di $y''-y=0$ sono limitate su $[0,+\\infty)$.", False,
     "Radici $\\pm1$: compare $e^x$.",
     ["**Integrale generale.** $c_1e^x+c_2e^{-x}$: con $c_1\\ne0$ non è limitata [[car]]."], None, None),
    ("9.3", "Differenza di soluzioni", "Se $y_1$ e $y_2$ risolvono $y'+a(x)y=b(x)$, allora $y_1-y_2$ risolve l'omogenea $y'+a(x)y=0$.", True,
     "Sottraendo le due equazioni il termine noto sparisce.",
     ["**Calcolo.** $(y_1-y_2)'+a(y_1-y_2)=b-b=0$ [[struttura]] [[lineari1]]."], None, None),
]


# ---------------------------------------------------------------- a solution of y''+by'+cy=0 that also satisfies a first-order relation
def joint():
    specs = [  # b, c, a, g: is there a solution (non-zero if g = 0) of y'' + b y' + c y = 0 with y' = a y + g ?
        (-2, 1, 1, sp.exp(x)), (-3, 2, 1, sp.exp(x)), (-3, 2, 1, sp.exp(2 * x)), (0, 1, 1, sp.cos(x)),
        (0, 1, 1, sp.Integer(1)), (0, -1, 1, sp.exp(-x)), (2, 1, 1, 0), (-3, 2, 2, 0), (0, 4, 0, sp.sin(2 * x)), (1, -2, -2, 0),
    ]
    out = []
    for i, (b, c, a, g) in enumerate(specs, 1):
        lam = sp.Symbol("lambda")
        roots = sp.roots(lam ** 2 + b * lam + c, lam)
        rs = sorted(roots, key=lambda w: (sp.re(w), sp.im(w)))
        if len(roots) == 1:
            r0 = rs[0]
            ygen = (c1 + c2 * x) * sp.exp(r0 * x)
        elif all(w.is_real for w in rs):
            ygen = c1 * sp.exp(rs[0] * x) + c2 * sp.exp(rs[1] * x)
        else:
            al, be = sp.re(rs[1]), sp.im(rs[1])
            ygen = sp.exp(al * x) * (c1 * sp.cos(be * x) + c2 * sp.sin(be * x))
        assert sp.simplify(sp.diff(ygen, x, 2) + b * sp.diff(ygen, x) + c * ygen) == 0
        rel = sp.collect(sp.expand(sp.diff(ygen, x) - a * ygen), [sp.exp(w * x) for w in (-2, -1, 1, 2)] + [sp.sin(x), sp.cos(x), sp.sin(2 * x), sp.cos(2 * x)])
        expr = sp.expand(rel - g)
        sol = sp.solve([expr.subs(x, v) for v in (0, 1, 2, sp.Rational(1, 2))], [c1, c2], dict=True)
        ok = False
        pick = None
        for s_ in sol:
            if sp.simplify(expr.subs(s_)) != 0:
                continue
            full = {c1: s_.get(c1, c1), c2: s_.get(c2, c2)}
            ys = ygen.subs(full)
            if g == 0:
                free = ys.free_symbols & {c1, c2}
                if free:
                    ok, pick = True, ys.subs({w: 1 for w in free})
            else:
                ok, pick = True, ys.subs({c1: 0, c2: 0}) if not (ys.free_symbols & {c1, c2}) else ys.subs({w: 0 for w in ys.free_symbols & {c1, c2}})
        if ok:
            assert sp.simplify(sp.diff(pick, x) - a * pick - g) == 0 and sp.simplify(sp.diff(pick, x, 2) + b * sp.diff(pick, x) + c * pick) == 0
            assert g != 0 or sp.simplify(pick) != 0
        first = "y'=" + (("" if a == 1 else tex(a)) + "y" if a != 0 else "") + ("" if g == 0 else ("+" if a != 0 else "") + tex(g))
        if g == 0:
            Q = f"Esiste almeno una funzione non nulla $y(x)$ tale che ${first}$ e ${ode_tex(1, b, c)}=0$."
        else:
            Q = f"Si consideri l'equazione ${ode_tex(1, b, c)}=0$. Esiste una sua soluzione $\\bar y(x)$ tale che $\\bar y'(x)=" + first[3:].replace("y", "\\bar y(x)", 1) + "$."
        steps = [f"**Integrale generale.** $\\lambda^2{'+' if b > 0 else '-' if b < 0 else ''}{'' if abs(b) in (0, 1) else abs(b)}{'\\lambda' if b else ''}{'+' if c > 0 else '-'}{abs(c)}=0$: $y={tex(ygen)}$ [[car]].",
                 f"**Calcolo.** $y'{'' if a == 0 else ('-' if a > 0 else '+') + ('' if abs(a) == 1 else str(abs(a))) + 'y'}={tex(rel)}$."]
        if ok:
            steps.append(f"**Confronto.** Con costanti scelte bene si ottiene ${tex(g)}$: ad esempio $\\bar y={tex(pick)}$ va bene." if g != 0
                         else f"**Confronto.** Si annulla senza prendere nulle tutte le costanti: ad esempio $y={tex(pick)}$, non nulla, risolve entrambe.")
        else:
            steps.append(f"**Confronto.** " + (f"${tex(rel)}$ non può mai coincidere con ${tex(g)}$: le funzioni in gioco sono linearmente indipendenti." if g != 0
                                              else "Annullarlo identicamente richiede tutte le costanti nulle: resta solo la funzione nulla."))
        out.append(vf(f"g09j{i:02d}", CH, "9.4", "Soluzione con una condizione in più", Q, ok,
                      "Si scrive l'integrale generale dell'equazione del secondo ordine e si controlla se, scegliendo le costanti, soddisfa anche la relazione del primo ordine.",
                      steps, None, "Rispondere senza scrivere l'integrale generale: il calcolo è breve e decide tutto."))
    return out


def exercises():
    return (separable() + linear1() + general2() + cauchy2() + similarity() + particular_values() + param_limits()
            + qualitative() + joint() + bank("g09v", CH, BANK))
