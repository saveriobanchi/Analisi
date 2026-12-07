"""Capitolo 2: derivate, differenziabilità, piano tangente, composte."""
import random

import sympy as sp

from common import bank, m, mc, tex, vf, x, y, t

KEEP = lambda s: s  # noqa: E731
STD = ["$f$ non è continua in $(0,0)$", "$f$ è continua e derivabile ma non differenziabile in $(0,0)$",
       "$f$ è differenziabile in $(0,0)$", "Nessuna delle precedenti"]


def pvec(a, b):
    return f"({tex(a)},{tex(b)})"


# ---------------------------------------------------------------- directional derivative
def directional():
    specs = [  # f, point, direction (unnormalised), say 'versore' if already unit
        (x * sp.exp(x * y) - y ** 2, (1, 0), (3, 4)),
        (sp.log(1 + x ** 2 + y ** 2), (1, 1), (1, -1)),
        (x ** 2 * y - 3 * x * y + y ** 3, (2, 1), (5, 12)),
        (sp.sin(x * y) + x, (0, 2), (1, 2)),
        (sp.sqrt(x ** 2 + 3 * y ** 2), (1, 1), (4, -3)),
        (x * sp.cos(y) + y * sp.exp(x), (0, 0), (1, 1)),
        (sp.atan(y / x), (1, 1), (-3, 4)),
        (x ** 3 - 2 * x * y ** 2, (1, -1), (2, 1)),
        (sp.exp(x - 2 * y), (2, 1), (12, -5)),
        (x * y / (1 + x ** 2), (1, 2), (0, 1)),
        (y * sp.log(x), (1, 3), (3, -4)),
        (x ** 2 + x * y + 2 * y ** 2, (1, 1), (1, 1)),
    ]
    out = []
    rng = random.Random(201)
    for i, (f, P, d) in enumerate(specs, 1):
        fx, fy = sp.diff(f, x), sp.diff(f, y)
        gx, gy = [sp.nsimplify(sp.simplify(e.subs({x: P[0], y: P[1]}))) for e in (fx, fy)]
        n = sp.sqrt(d[0] ** 2 + d[1] ** 2)
        v = (sp.Rational(d[0], 1) / n, sp.Rational(d[1], 1) / n)
        val = sp.nsimplify(sp.simplify(gx * v[0] + gy * v[1]))
        unit = n == 1 or n == 5 or n == 13
        if unit and n != 1:
            dirtext = f"il versore $v={pvec(v[0], v[1])}$"
        else:
            dirtext = f"la direzione del vettore ${pvec(d[0], d[1])}$"
        Q = (f"Sia $f(x,y)={tex(f)}$. La derivata direzionale di $f$ nel punto ${pvec(*P)}$ secondo "
             f"{dirtext} vale")
        raw = sp.nsimplify(gx * d[0] + gy * d[1])
        wrong = [raw, sp.nsimplify(gx * v[1] + gy * v[0]), -val, sp.nsimplify(sp.sqrt(gx ** 2 + gy ** 2)), gx + gy, gx, gy, val + 1, 2 * val, 1, -1]
        idea = "$f$ è di classe $C^1$ vicino al punto, quindi differenziabile: basta il prodotto scalare tra gradiente e versore."
        st = [f"**Derivate parziali.** $f_x={tex(fx)}$ e $f_y={tex(fy)}$.",
              f"**Nel punto.** $\\nabla f{pvec(*P)}={pvec(gx, gy)}$."]
        if not (unit and n != 1):
            st.append(f"**Versore.** ${pvec(d[0], d[1])}$ ha norma ${tex(n)}$: il versore è $v={pvec(v[0], v[1])}$.")
        st.append(f"**Formula del gradiente.** $\\dfrac{{\\partial f}}{{\\partial v}}=\\nabla f\\cdot v={tex(gx)}\\cdot {tex(v[0])}+"
                  f"({tex(gy)})\\cdot {tex(v[1])}={tex(val)}$ [[grad-formula]].")
        trap = (f"Usare il vettore ${pvec(d[0], d[1])}$ senza normalizzarlo: si ottiene ${tex(raw)}$." if n != 1 and not unit
                else "Scambiare le componenti del versore nel prodotto scalare.")
        out.append(mc(rng, f"g02d{i:02d}", 2, "2.2", "Derivata direzionale con il gradiente", Q, val, wrong, idea, st,
                      f"la derivata vale ${tex(val)}$", trap))
    return out


# ---------------------------------------------------------------- tangent plane
def plane():
    specs = [
        (x * sp.exp(y) + y ** 2, (1, 0)), (sp.log(1 + x ** 2 + y ** 2), (1, 1)), (x ** 2 * y - 3 * x * y + y ** 3, (2, 1)),
        (x * sp.sin(x + y), (0, sp.pi / 2)), (sp.sqrt(6 - x ** 2 - y ** 2), (1, 1)), (sp.exp(x * y) + x, (0, 1)),
        (x * sp.cos(y ** 2) + y, (1, sp.sqrt(sp.pi))), (y ** 2 * sp.log(x), (sp.E, 1)), (x / (x + y), (1, 1)),
        (x ** 3 + x * y ** 2 - 2 * y, (1, -1)),
    ]
    out = []
    rng = random.Random(202)
    for i, (f, P) in enumerate(specs, 1):
        sub = {x: P[0], y: P[1]}
        f0 = sp.nsimplify(sp.simplify(f.subs(sub)))
        fx, fy = sp.diff(f, x), sp.diff(f, y)
        a, b = [sp.nsimplify(sp.simplify(e.subs(sub))) for e in (fx, fy)]
        X, Y = sp.Symbol("x"), sp.Symbol("y")

        def plane_tex(c0, ca, cb):
            out_s = tex(c0) if c0 != 0 else ""
            for c, var, p0 in ((ca, "x", P[0]), (cb, "y", P[1])):
                c = sp.nsimplify(c)
                if c == 0:
                    continue
                p0 = sp.sympify(p0)
                part = var if p0 == 0 else (f"({var}+{tex(-p0)})" if p0.is_negative else f"({var}-{tex(p0)})")
                if c == 1:
                    coef = ""
                elif c == -1:
                    coef = "-"
                elif c.is_Add:
                    coef = f"({tex(c)})"
                else:
                    coef = tex(c)
                term = coef + part
                if out_s and not term.startswith("-"):
                    out_s += "+"
                out_s += term
            return "z=" + (out_s or "0")
        right = plane_tex(f0, a, b)
        cands = [plane_tex(f0, a, -b), plane_tex(f0, b, a), plane_tex(-f0, a, b), plane_tex(f0, -a, b), plane_tex(0, a, b),
                 plane_tex(f0 + 1, a, b)]
        Q = (f"Il piano tangente al grafico di $f(x,y)={tex(f)}$ nel punto $({tex(P[0])},{tex(P[1])},f({tex(P[0])},{tex(P[1])}))$ "
             "ha equazione")
        idea = "$f$ è $C^1$ vicino al punto: si calcolano il valore e le due derivate parziali e si usa la formula del piano."
        st = [f"**Valore.** $f({tex(P[0])},{tex(P[1])})={tex(f0)}$.",
              f"**Derivate.** $f_x={tex(fx)}$, che nel punto vale ${tex(a)}$; $f_y={tex(fy)}$, che nel punto vale ${tex(b)}$.",
              f"**Piano.** $z=f+f_x\\,(x-x_0)+f_y\\,(y-y_0)$ [[piano-tg]]: ${right}$."]
        out.append(mc(rng, f"g02p{i:02d}", 2, "2.5", "Piano tangente", Q, right, cands, idea, st, f"il piano è ${right}$",
                      "Sbagliare il segno di una derivata calcolata con funzioni trigonometriche: controlla i valori di seno e coseno nel punto.",
                      fmt=lambda s: f"${s}$"))
    return out


# ---------------------------------------------------------------- chain rule along a curve
def chain():
    specs = [  # gamma, t0, claim coefficients offset (0 = true)
        ((t ** 2 + 1, 3 * t - 2), 1, 0), ((sp.cos(t), sp.sin(t)), 0, 1), ((t ** 3, 2 * t + 1), 1, 0),
        ((sp.exp(t), t ** 2), 0, 2), ((2 * t - 1, (t - 1) ** 2), 1, 0), ((t * sp.cos(t), t), 0, 1),
        ((sp.log(1 + t), t ** 3 - t), 0, 0), ((1 / (1 + t), 4 * t), 0, 2),
    ]
    out = []
    for i, (g, t0, err) in enumerate(specs, 1):
        P = [sp.simplify(c.subs(t, t0)) for c in g]
        V = [sp.simplify(sp.diff(c, t).subs(t, t0)) for c in g]
        cl = tuple(V)
        if err == 1:
            cl = (V[1], V[0])
        if err == 2 or (err and cl == tuple(V)):
            cl = (V[0] + 1, V[1])
        pt = f"({tex(P[0])},{tex(P[1])})"

        def comb(a, b):
            parts = []
            for c, d in ((a, "\\partial_xf"), (b, "\\partial_yf")):
                if c == 0:
                    continue
                coef = "" if c == 1 else ("-" if c == -1 else tex(c) + "\\,")
                parts.append(f"{coef}{d}{pt}")
            s = "+".join(parts).replace("+-", "-")
            return s or "0"
        Q = (f"Sia $f\\in C^1(\\mathbb R^2)$, $\\gamma(t)=({tex(g[0])},\\ {tex(g[1])})$ e $g(t)=f(\\gamma(t))$. "
             f"Allora $g'({t0})={comb(*cl)}$.")
        ans = err == 0
        st = [f"**Formula.** $g'(t)=f_x(\\gamma(t))\\,x'(t)+f_y(\\gamma(t))\\,y'(t)$ [[catena]].",
              f"**Punto.** $\\gamma({t0})={pt}$.",
              f"**Velocità.** $\\gamma'(t)=({tex(sp.diff(g[0], t))},\\ {tex(sp.diff(g[1], t))})$, quindi $\\gamma'({t0})=({tex(V[0])},{tex(V[1])})$.",
              f"**Risultato.** $g'({t0})={comb(*V)}$."]
        out.append(vf(f"g02c{i:02d}", 2, "2.7", "Derivata di una funzione composta", Q, ans,
                      "Regola della catena: servono il punto $\\gamma(t_0)$ e la velocità $\\gamma'(t_0)$.", st,
                      None if ans else f"il valore corretto è ${comb(*V)}$.",
                      None if ans else "Valutare le derivate di $\\gamma$ in un punto sbagliato o scambiare le due componenti."))
    return out


# ---------------------------------------------------------------- piecewise at the origin
def piecewise():
    specs = [  # numerator, denominator, degree of homogeneity
        (x ** 3, x ** 2 + 2 * y ** 2, 1), (x ** 2 * y, 2 * x ** 2 + y ** 2, 1), (x ** 3 + y ** 3, x ** 2 + y ** 2, 1),
        (x ** 2 * y ** 2, x ** 2 + y ** 2, 2), (x ** 3 * y, x ** 2 + 3 * y ** 2, 2), (x * y, x ** 2 + 3 * y ** 2, 0),
        (x ** 2 * y ** 2, (x ** 2 + y ** 2) ** 2, 0), (sp.sin(x ** 3) + y ** 3, x ** 2 + y ** 2, 1),
        (x ** 4 - y ** 4, (x ** 2 + y ** 2) ** sp.Rational(3, 2), 1), (x ** 2 + y ** 2, sp.sqrt(x ** 2 + 2 * y ** 2), 1),
        (x * y ** 2, (x ** 2 + y ** 2) ** sp.Rational(3, 2), 0), (sp.log(1 + x ** 2 * y ** 2), x ** 2 + y ** 2, 2),
        (x ** 5 + y ** 5, (x ** 2 + 4 * y ** 2) ** 2, 1), (y ** 3 - 2 * x * y ** 2, 3 * x ** 2 + y ** 2, 1),
    ]
    out = []
    for i, (N, D, deg) in enumerate(specs, 1):
        f = N / D
        Q = f"Sia $f(x,y)=\\dfrac{{{tex(N)}}}{{{tex(D)}}}$ per $(x,y)\\ne(0,0)$, $f(0,0)=0$. Allora"
        ray = lambda a, b: sp.limit(f.subs({x: a * t, y: b * t}) / t ** deg, t, 0, "+")  # noqa: E731
        assert ray(1, 1) != 0 or ray(1, 0) != 0 or ray(0, 1) != 0, (N, D)
        fxp = sp.limit(f.subs(y, 0) / x, x, 0, "+")
        fxm = sp.limit(f.subs(y, 0) / x, x, 0, "-")
        fyp = sp.limit(f.subs(x, 0) / y, y, 0, "+")
        fym = sp.limit(f.subs(x, 0) / y, y, 0, "-")
        derivable = fxp == fxm and fyp == fym and fxp.is_finite and fyp.is_finite
        rtxt = "r=\\sqrt{x^2+y^2}"
        if deg == 0:
            ans = 1
            v0 = ray(1, 0)
            v1, d2 = ray(1, 1), "la bisettrice $y=x$ (per $x>0$)"
            if v1 == v0:
                v1, d2 = ray(0, 1), "l'asse $y$"
            idea = "Numeratore e denominatore hanno lo stesso grado: $f$ si comporta come una omogenea di grado 0, e se non è costante non è continua [[omog]]."
            st = [f"**Sull'asse $x$.** Il limite di $f$ vale ${tex(v0)}$.",
                  f"**Su {d2}.** Il limite vale ${tex(v1)}$. Due restrizioni con limiti diversi: il limite in $(0,0)$ non esiste [[lim-restr]].",
                  "**Conclusione.** $f$ non è continua, quindi nemmeno differenziabile [[diff-impl]]."]
            res = "$f$ non è continua in $(0,0)$"
            trap = "Calcolare le derivate parziali, trovarle nulle e scegliere la 3: senza continuità non c'è differenziabilità."
        elif deg == 1 and not derivable:
            ans = 4
            idea = ("Il numeratore ha un grado in più del denominatore: $f$ è continua. Ma $f$ è **pari** "
                    "($f(-x,-y)=f(x,y)$) e di grado 1: sulle rette si comporta come $|t|$.")
            if fxp != fxm:
                dline = (f"**Derivata in $x$.** $\\dfrac{{f(t,0)}}{{t}}$ tende a ${tex(fxp)}$ per $t\\to0^+$ e a ${tex(fxm)}$ "
                         "per $t\\to0^-$: $f_x(0,0)$ non esiste [[parziali]].")
            else:
                dline = (f"**Derivata in $y$.** $\\dfrac{{f(0,t)}}{{t}}$ tende a ${tex(fyp)}$ per $t\\to0^+$ e a ${tex(fym)}$ "
                         "per $t\\to0^-$: $f_y(0,0)$ non esiste [[parziali]].")
            st = [f"**Continuità.** In polari $|f|\\le C\\,r$ con $C$ costante e ${rtxt}$: $f\\to0$ [[polari]].", dline,
                  "**Conclusione.** $f$ è continua ma non derivabile, quindi non differenziabile: nessuna delle tre opzioni [[diff-impl]]."]
            res = "$f$ è continua ma non derivabile"
            trap = "Scegliere la 2 senza calcolare le parziali: con la radice (o un valore assoluto) al denominatore $f$ può essere pari, con uno spigolo in ogni direzione."
        elif deg == 1:
            ans = 2
            gx, gy = fxp, fyp
            for (a, b) in [(1, 1), (1, -1), (1, 2), (2, 1)]:
                fv = sp.limit(f.subs({x: a * t, y: b * t}) / t, t, 0, "+")
                if sp.simplify(fv - (gx * a + gy * b)) != 0:
                    break
            idea = "Il numeratore ha un grado in più: $f$ si comporta come una omogenea di grado 1. Continua e derivabile, ma differenziabile solo se lineare [[omog]]."
            st = [f"**Continuità.** In polari $|f|\\le C\\,r$, con ${rtxt}$: $f\\to0=f(0,0)$ [[polari]].",
                  f"**Gradiente, con la definizione.** $f_x(0,0)=\\lim\\frac{{f(t,0)}}{{t}}={tex(gx)}$, $f_y(0,0)=\\lim\\frac{{f(0,t)}}{{t}}={tex(gy)}$ [[parziali]].",
                  f"**Il resto lungo $({tex(a*t)},{tex(b*t)})$.** $\\frac{{f({tex(a*t)},{tex(b*t)})}}{{t}}\\to {tex(fv)}$ per $t\\to0^+$, mentre il piano tangente darebbe "
                  f"${tex(gx * a + gy * b)}$. Il resto non tende a 0 [[diff-def]].",
                  "**Conclusione.** Continua e derivabile, non differenziabile."]
            res = "continua e derivabile, ma non differenziabile"
            trap = "Fermarsi alle derivate parziali: esistono, ma non bastano [[diff-impl]]."
        else:
            ans = 3
            idea = f"Il numeratore supera il denominatore di {deg} gradi: $f$ è un infinitesimo di ordine {deg}, più veloce di $r$."
            st = [f"**Stima.** In polari $|f|\\le C\\,r^{{{deg}}}$, con $C$ costante e ${rtxt}$ [[polari]].",
                  f"**Gradiente.** $\\left|\\frac{{f(t,0)}}{{t}}\\right|\\le C|t|^{{{deg - 1}}}\\to0$, e lo stesso in $y$: $\\nabla f(0,0)=(0,0)$ [[parziali]].",
                  f"**Resto.** $|R|=\\frac{{|f|}}{{r}}\\le C\\,r^{{{deg - 1}}}\\to0$: $f$ è differenziabile [[diff-def]]."]
            res = "$f$ è differenziabile in $(0,0)$"
            trap = None
        out.append({"id": f"g02f{i:02d}", "ch": 2, "sec": "2.6", "k": "mc", "t": "Differenziabilità di una funzione a tratti",
                    "Q": Q, "opts": STD[:], "A": str(ans), "idea": idea, "steps": st,
                    "res": f"Risposta **{ans}**: {res}.", "trap": trap, "src": ""})
    return out


# ---------------------------------------------------------------- |g|
def absval():
    specs = [((x - 1), (y + 2)), ((x + 2), (y - 1)), (x, (y - 3)), ((x - 2), y), ((x + 1), (y + 1)), ((x - 3), (y - 2))]
    out = []
    rng = random.Random(205)
    for i, (A, B) in enumerate(specs, 1):
        a0 = sp.solve(A, x)[0]
        b0 = sp.solve(B, y)[0]
        g = A * B
        f = f"|{tex(sp.factor(g))}|"
        Pz = (a0, b0)  # double zero: gradient null
        Pq = (a0, b0 + 1)  # on the line x=a0, gradient (B,0) != 0
        Pr = (a0 + 1, b0 + 2)  # g != 0
        opts_true = [f"$f$ è differenziabile in ${pvec(*Pz)}$", f"$f$ è differenziabile in ${pvec(*Pr)}$"]
        opts_false = [f"$f$ è derivabile in ${pvec(*Pq)}$", f"$f$ è derivabile ma non differenziabile in ${pvec(*Pz)}$",
                      f"$f$ non è differenziabile in ${pvec(*Pr)}$", f"$f$ è differenziabile in ${pvec(*Pq)}$"]
        none = rng.random() < 0.3
        right = opts_true[0] if rng.random() < 0.6 else opts_true[1]
        Q = f"Sia $f(x,y)={f}$. Quale affermazione è vera?"
        gx, gy = sp.diff(g, x), sp.diff(g, y)
        st = [f"**Il gradiente di $g={tex(sp.factor(g))}$.** $\\nabla g=({tex(gx)},\\ {tex(gy)})$ [[abs-diff]].",
              f"**In ${pvec(*Pz)}$.** $g=0$ e $\\nabla g={pvec(gx.subs({x: Pz[0], y: Pz[1]}), gy.subs({x: Pz[0], y: Pz[1]}))}$: "
              f"$|g|$ è differenziabile con gradiente nullo, perché $|f|\\le\\frac{{({tex(A)})^2+({tex(B)})^2}}{{2}}=o(\\|P-P_0\\|)$.",
              f"**In ${pvec(*Pq)}$.** $g=0$ ma $\\nabla g={pvec(gx.subs({x: Pq[0], y: Pq[1]}), gy.subs({x: Pq[0], y: Pq[1]}))}\\ne0$: "
              f"lungo l'asse $x$ c'è uno spigolo, $f({tex(Pq[0])}+s,{tex(Pq[1])})=|s|$, e $f_x$ non esiste.",
              f"**In ${pvec(*Pr)}$.** $g\\ne0$: vicino al punto $|g|=\\pm g$, differenziabile."]
        if none:
            wrong = opts_false
            out.append(mc(rng, f"g02a{i:02d}", 2, "2.4", "Differenziabilità di un valore assoluto", Q, opts_true[0], wrong,
                          "Si guarda punto per punto: valore di $g$ e gradiente di $g$.", st,
                          "le tre affermazioni proposte sono false", None, none=True, fmt=KEEP))
        else:
            out.append(mc(rng, f"g02a{i:02d}", 2, "2.4", "Differenziabilità di un valore assoluto", Q, right, opts_false,
                          "Si guarda punto per punto: valore di $g$ e gradiente di $g$.", st,
                          right.replace("$f$ è", "$f$ è"), "Pensare che un valore assoluto non sia mai differenziabile dove si annulla.",
                          none=False, fmt=KEEP))
    return out


VF = [
    ("2.4", "Implicazioni tra le proprietà", "Se $f$ è differenziabile in $P_0$, allora $f$ è continua in $P_0$.", True,
     "È una delle implicazioni che valgono.",
     ["**Perché.** $f(P)=f(P_0)+\\nabla f\\cdot(P-P_0)+o(\\|P-P_0\\|)\\to f(P_0)$ [[diff-impl]]."], None, None),
    ("2.4", "Implicazioni tra le proprietà", "Se $f$ ha derivate parziali in $P_0$, allora $f$ è differenziabile in $P_0$.", False,
     "Le parziali guardano solo due direzioni.",
     ["**Controesempio.** $\\frac{xy}{x^2+y^2}$, $f(0,0)=0$: parziali nulle ma $f$ non è nemmeno continua [[diff-impl]]."], None, None),
    ("2.3", "Differenziale totale", "Se $f_x$ e $f_y$ esistono in un intorno di $P_0$ e sono continue in $P_0$, allora $f$ è differenziabile in $P_0$.", True,
     "È il teorema del differenziale totale.",
     ["**Enunciato.** Derivate parziali continue in $P_0$ bastano per la differenziabilità [[diff-totale]]."], None, None),
    ("2.2", "Massima pendenza", "Se $f$ è differenziabile in $P_0$ e $\\nabla f(P_0)\\ne0$, il massimo di $\\frac{\\partial f}{\\partial v}(P_0)$ al variare del versore $v$ vale $\\|\\nabla f(P_0)\\|$.", True,
     "Formula del gradiente e Cauchy–Schwarz.",
     ["**Formula.** $\\partial_vf=\\nabla f\\cdot v\\le\\|\\nabla f\\|\\,\\|v\\|=\\|\\nabla f\\|$ [[grad-formula]].",
      "**Il massimo è raggiunto.** Con $v=\\frac{\\nabla f}{\\|\\nabla f\\|}$ si ha l'uguaglianza."], None, None),
    ("2.2", "Direzioni a derivata nulla", "Se $f$ è differenziabile in $P_0$ e $v$ è un versore ortogonale a $\\nabla f(P_0)$, allora $\\frac{\\partial f}{\\partial v}(P_0)=0$.", True,
     "Formula del gradiente.",
     ["**Calcolo.** $\\partial_vf(P_0)=\\nabla f(P_0)\\cdot v=0$ [[grad-formula]]. Sono le direzioni tangenti alla linea di livello."], None, None),
    ("2.2", "Formula del gradiente senza ipotesi", "Se esistono tutte le derivate direzionali di $f$ in $P_0$, allora $\\frac{\\partial f}{\\partial v}(P_0)=\\nabla f(P_0)\\cdot v$ per ogni versore $v$.", False,
     "La formula richiede la differenziabilità.",
     ["**Controesempio.** $f=\\frac{x^2y}{x^2+y^2}$, $f(0,0)=0$: $\\nabla f(0,0)=(0,0)$ ma $\\partial_vf(0,0)=a^2b$ per $v=(a,b)$, che non è sempre 0 [[grad-formula]]."], None, None),
    ("2.7", "Schwarz", "Se $f\\in C^2(\\mathbb R^2)$, allora $f_{xy}=f_{yx}$ in ogni punto.", True,
     "È il teorema di Schwarz.",
     ["**Ipotesi.** Con $f\\in C^2$ le derivate miste sono continue ovunque [[schwarz]]."], None, None),
    ("2.7", "Campo gradiente", "Esiste $f\\in C^2(\\mathbb R^2)$ con $f_x=y$ e $f_y=2x$.", False,
     "Se esistesse, le derivate miste dovrebbero coincidere.",
     ["**Derivate miste.** $f_{xy}=\\partial_y(y)=1$ e $f_{yx}=\\partial_x(2x)=2$.",
      "**Schwarz.** Per $f\\in C^2$ sarebbero uguali [[schwarz]]: assurdo."], None, None),
    ("2.5", "Piano tangente", "Se $f$ è differenziabile in $(x_0,y_0)$ con $\\nabla f(x_0,y_0)=(0,0)$, il piano tangente al grafico in quel punto è orizzontale.", True,
     "Si legge dalla formula del piano.",
     ["**Formula.** $z=f(x_0,y_0)+0\\cdot(x-x_0)+0\\cdot(y-y_0)$, cioè $z=f(x_0,y_0)$ [[piano-tg]]."], None, None),
    ("2.1", "Derivabilità sugli assi", "Se $f(x,0)=0$ per ogni $x$, allora $f_x(0,0)=0$.", True,
     "La derivata parziale in $x$ guarda solo l'asse $x$.",
     ["**Definizione.** $f_x(0,0)=\\lim\\frac{f(t,0)-f(0,0)}{t}=\\lim\\frac{0-0}{t}=0$ [[parziali]]."], None, None),
    ("2.4", "Continua e derivabile", "Se $f$ è continua e derivabile in $P_0$, allora $f$ è differenziabile in $P_0$.", False,
     "Neanche insieme continuità e parziali bastano.",
     ["**Controesempio.** $f=\\frac{x^3}{x^2+y^2}$, $f(0,0)=0$: continua ($|f|\\le|x|$), con $\\nabla f(0,0)=(1,0)$.",
      "**Il resto.** Lungo $(t,t)$: $f=\\frac t2$ contro il piano $t$, quindi il resto non tende a 0 [[diff-def]]."], None, None),
    ("2.6", "Omogenee di grado maggiore di 1", "Se $f$ è continua, $f(0,0)=0$ e $|f(x,y)|\\le(x^2+y^2)$ vicino all'origine, allora $f$ è differenziabile in $(0,0)$.", True,
     "Un infinitesimo di ordine 2 è più veloce di $r$.",
     ["**Gradiente.** $\\left|\\frac{f(t,0)}{t}\\right|\\le|t|\\to0$, idem in $y$: $\\nabla f(0,0)=(0,0)$.",
      "**Resto.** $\\frac{|f|}{r}\\le r\\to0$ [[diff-def]]."], None, None),
]



# ---------------------------------------------------------------- which unit vector gives a prescribed directional derivative
R2, R3 = sp.sqrt(2), sp.sqrt(3)
UNITS = [(1, 0), (0, 1), (-1, 0), (0, -1), (1 / R2, 1 / R2), (1 / R2, -1 / R2), (-1 / R2, 1 / R2), (-1 / R2, -1 / R2),
         (R3 / 2, sp.Rational(1, 2)), (R3 / 2, -sp.Rational(1, 2)), (sp.Rational(1, 2), R3 / 2), (-sp.Rational(1, 2), R3 / 2),
         (sp.Rational(3, 5), sp.Rational(4, 5)), (sp.Rational(4, 5), -sp.Rational(3, 5)), (-sp.Rational(3, 5), sp.Rational(4, 5))]


def unit_vectors():
    specs = [  # f, point, index in UNITS of the right versor
        (4 * sp.sin(x) * sp.cos(y) - 9 * sp.sin(x) ** 2 + sp.sqrt(2) * sp.sin(y) ** 2, (sp.pi, sp.pi / 4), 7),
        (sp.exp(x - y) + x * y, (1, 1), 10),
        (x * sp.sin(y) + y ** 2, (2, 0), 9),
        (sp.log(x ** 2 + y ** 2), (1, 1), 4),
        (sp.sqrt(x ** 2 + y ** 2), (3, 4), 12),
        (x ** 2 * y - 3 * y, (1, 2), 4),
        (x ** 3 - 3 * x * y + y ** 2, (1, 1), 9),
        (y * sp.exp(x) - x ** 2, (0, 2), 12),
    ]
    out = []
    rng = random.Random(206)
    for i, (f, P, ri) in enumerate(specs, 1):
        fx, fy = sp.diff(f, x), sp.diff(f, y)
        g = [sp.nsimplify(sp.simplify(e.subs({x: P[0], y: P[1]}))) for e in (fx, fy)]
        dot = lambda v: sp.nsimplify(sp.simplify(g[0] * v[0] + g[1] * v[1]))  # noqa: E731
        v = UNITS[ri]
        c = dot(v)
        twins = [w for w in UNITS if w != v and sp.simplify(dot(w) - c) == 0]
        wrong = [w for w in UNITS if sp.simplify(dot(w) - c) != 0]
        rng.shuffle(wrong)
        # a non-unit vector with the right dot product is the classic trap
        fake = None if c == 0 else (sp.Integer(0), c / g[1]) if g[1] != 0 and abs(c / g[1]) != 1 else (c / g[0], sp.Integer(0)) if g[0] != 0 and abs(c / g[0]) != 1 else None
        fmt = lambda w: f"$\\bar v={pvec(w[0], w[1])}$"  # noqa: E731
        cands = ([fmt(fake)] if fake is not None else []) + [fmt(w) for w in wrong]
        Q = (f"Rispetto a quale versore $\\bar v$, tra quelli che seguono, la funzione $f(x,y)={tex(f)}$ ha derivata direzionale "
             f"uguale a ${tex(c)}$ nel punto $P={pvec(*P)}$?")
        st = [f"**Derivate parziali.** $f_x={tex(fx)}$ e $f_y={tex(fy)}$.",
              f"**Gradiente nel punto.** $\\nabla f(P)={pvec(*g)}$.",
              f"**Formula del gradiente.** $f$ è $C^1$, quindi $\\frac{{\\partial f}}{{\\partial\\bar v}}(P)=\\nabla f(P)\\cdot\\bar v$ [[grad-formula]]: "
              f"con $\\bar v={pvec(*v)}$ viene ${tex(g[0])}\\cdot{tex(v[0])}+({tex(g[1])})\\cdot{tex(v[1])}={tex(c)}$."]
        if fake is not None:
            st.append(f"**Controllo delle altre opzioni.** Ogni opzione va moltiplicata per il gradiente; un vettore come ${pvec(*fake)}$ dà ${tex(c)}$ ma non ha norma $1$, quindi non è un versore.")
        if twins:
            st.append(f"**Un secondo versore.** Anche ${pvec(*twins[0])}$ darebbe ${tex(c)}$: le soluzioni di $\\nabla f(P)\\cdot\\bar v=c$ con $\\|\\bar v\\|=1$ sono in genere due.")
        out.append(mc(rng, f"g02u{i:02d}", 2, "2.2", "Versore con derivata direzionale assegnata", Q, fmt(v), cands,
                      "Si calcola il gradiente una volta sola e si prova il prodotto scalare con ogni opzione.", st,
                      f"il versore è ${pvec(*v)}$", "Scegliere un vettore con il prodotto scalare giusto ma norma diversa da $1$.", fmt=KEEP))
    return out


def exercises():
    return directional() + unit_vectors() + plane() + chain() + piecewise() + absval() + bank("g02v", 2, VF)
