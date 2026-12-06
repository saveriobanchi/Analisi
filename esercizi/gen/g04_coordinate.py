"""Chapter 4: vector functions, Jacobians, chain rule, coordinates, differential operators."""
import random

import sympy as sp

from common import KEEP, bank, matrix_tex, mc, pt, tex, vf, x, y, z

CH = 4
u, v = sp.symbols("u v", real=True)


def vec(*c):
    return "(" + ",\\ ".join(tex(sp.nsimplify(w)) for w in c) + ")"


# ---------------------------------------------------------------- Jacobian matrix
def jac_matrix():
    specs = [((x**2 * y, x + y**3), (2, 1)), ((sp.exp(x * y), x - y**2), (0, 1)), ((x * sp.sin(y), x**2 + y), (2, 0)),
             ((sp.log(1 + x**2 + y**2), x * y**2), (1, 1)), ((x**3 - y, x * y + y**2), (-1, 2)), ((y * sp.exp(x), x**2 * y), (0, 3))]
    out = []
    rng = random.Random(401)
    for i, ((f1, f2), P) in enumerate(specs, 1):
        J = sp.Matrix([[sp.diff(f1, x), sp.diff(f1, y)], [sp.diff(f2, x), sp.diff(f2, y)]])
        JP = sp.Matrix(sp.simplify(J.subs({x: P[0], y: P[1]})))
        assert JP != JP.T
        alt = sp.Matrix(JP)
        alt[1, 1] = alt[1, 1] + 1
        alt2 = sp.Matrix(JP)
        alt2[0, 0] = -alt2[0, 0] if alt2[0, 0] != 0 else 1
        right = f"${matrix_tex(JP)}$"
        wrong = [f"${matrix_tex(JP.T)}$", f"${matrix_tex(alt)}$", f"${matrix_tex(alt2)}$", f"${matrix_tex(-JP)}$"]
        Q = f"Sia $F(x,y)={vec(f1, f2)}$. La matrice jacobiana di $F$ nel punto ${pt(*P)}$ è"
        steps = [f"**Struttura.** La riga $i$ contiene il gradiente della componente $F_i$: $J_F=\\begin{{pmatrix}}\\partial_xF_1&\\partial_yF_1\\\\\\partial_xF_2&\\partial_yF_2\\end{{pmatrix}}$ [[jacobiana]].",
                 f"**Derivate.** $J_F(x,y)={matrix_tex(J)}$.",
                 f"**Nel punto.** $J_F{pt(*P)}={matrix_tex(JP)}$."]
        out.append(mc(rng, f"g04j{i:02d}", CH, "4.1", "Matrice jacobiana", Q, right, wrong,
                      "Righe = componenti, colonne = variabili.", steps, f"$J_F{pt(*P)}={matrix_tex(JP)}$",
                      "Scrivere la trasposta: i gradienti delle componenti vanno sulle righe, non sulle colonne.", fmt=KEEP))
    return out


# ---------------------------------------------------------------- chain rule with matrices
def chain_mat():
    specs = [((u**2 + v, u * v), (x + y, x * y), (1, 2)), ((u * sp.exp(v), u - v), (x**2, x - y), (1, 1)),
             ((u**2 - v**2, 2 * u * v), (x * y, x + y**2), (2, 1)), ((sp.sin(u) + v, u * v**2), (x - y, x * y), (1, 1)),
             ((u / (1 + v**2), u + v), (x + 2 * y, x - y), (1, 0))]
    out = []
    rng = random.Random(402)
    for i, ((g1, g2), (F1, F2), P) in enumerate(specs, 1):
        # scalar h = g1(F) ; compute gradient of h at P with chain rule
        g = g1
        F = sp.Matrix([F1, F2])
        JF = F.jacobian([x, y]).subs({x: P[0], y: P[1]})
        FP = F.subs({x: P[0], y: P[1]})
        gg = sp.Matrix([[sp.diff(g, u), sp.diff(g, v)]])
        ggF = gg.subs({u: FP[0], v: FP[1]})
        ggP = gg.subs({u: P[0], v: P[1]})
        res = ggF * JF
        h = g.subs({u: F1, v: F2}, simultaneous=True)
        direct = sp.Matrix([[sp.diff(h, x), sp.diff(h, y)]]).subs({x: P[0], y: P[1]})
        assert sp.simplify(res - direct) == sp.zeros(1, 2)
        right = f"${vec(*res)}$"
        wrong = [f"${vec(*(ggF * JF.T))}$", f"${vec(*(ggP * JF))}$", f"${vec(*ggF)}$", f"${vec(*(res * 2))}$", f"${vec(res[1], res[0])}$"]
        Q = f"Siano $g(u,v)={tex(g)}$ e $F(x,y)={vec(F1, F2)}$, e $h=g\\circ F$. Allora $\\nabla h{pt(*P)}$ vale"
        steps = [f"**Regola della catena.** $\\nabla h(P)=\\nabla g(F(P))\\,J_F(P)$: il gradiente di $g$ va calcolato nel punto immagine [[catena-mat]].",
                 f"**Punto immagine.** $F{pt(*P)}={pt(*FP)}$.",
                 f"**Gradiente di $g$.** $\\nabla g=({tex(gg[0])},\\ {tex(gg[1])})$, in ${pt(*FP)}$ vale ${vec(*ggF)}$.",
                 f"**Jacobiana di $F$.** $J_F{pt(*P)}={matrix_tex(JF)}$ [[jacobiana]].",
                 f"**Prodotto riga per matrice.** ${vec(*ggF)}{matrix_tex(JF)}={vec(*res)}$."]
        out.append(mc(rng, f"g04c{i:02d}", CH, "4.2", "Gradiente di una composta", Q, right, wrong,
                      "Si moltiplica il gradiente esterno (valutato in $F(P)$) per la jacobiana interna (valutata in $P$).",
                      steps, f"$\\nabla h{pt(*P)}={vec(*res)}$", "Valutare $\\nabla g$ in $P$ invece che in $F(P)$.", fmt=KEEP))
    return out


# ---------------------------------------------------------------- elliptic change of scale (true/false)
def ellipse():
    specs = [(4, 1, "e", 2, True), (16, 9, "e", 144, False), (4, 9, "sin", 6, True), (25, 1, "e", 5, True),
             (16, 1, "inv", 16, False), (1, 9, "inv", 3, True), (9, 16, "sin", sp.Rational(1, 12), False)]
    out = []
    for i, (A2, B2, kind, lam, ans) in enumerate(specs, 1):
        a, b = sp.sqrt(A2), sp.sqrt(B2)
        q = f"\\frac{{x^2}}{{{A2}}}+\\frac{{y^2}}{{{B2}}}" if B2 != 1 else f"\\frac{{x^2}}{{{A2}}}+y^2"
        if A2 == 1:
            q = f"x^2+\\frac{{y^2}}{{{B2}}}"
        g = {"e": lambda s: f"e^{{{s}}}", "sin": lambda s: f"\\sin({s})", "inv": lambda s: f"\\dfrac{{1}}{{1+{s}}}"}[kind]
        Q = (f"Siano $E_r=\\{{(x,y):{q}\\le r^2\\}}$ e $B_r=\\{{x^2+y^2\\le r^2\\}}$. La formula "
             f"$\\displaystyle\\iint_{{E_2\\setminus E_1}}{g(q)}\\,dx\\,dy=\\lambda\\iint_{{B_2\\setminus B_1}}{g('x^2+y^2')}\\,dx\\,dy$ è corretta se $\\lambda={tex(lam)}$.")
        assert (sp.nsimplify(lam) == a * b) == ans
        steps = [f"**Cambio di variabili.** $x={tex(a * u)}$, $y={tex(b * v)}$ trasforma ${q}$ in $u^2+v^2$, quindi $E_2\\setminus E_1$ nella corona $B_2\\setminus B_1$ [[coord-polari]].",
                 f"**Jacobiano.** $\\det\\begin{{pmatrix}}{tex(a)}&0\\\\0&{tex(b)}\\end{{pmatrix}}={tex(a * b)}$, quindi $dx\\,dy={tex(a * b)}\\,du\\,dv$ [[cambio-var]].",
                 f"**Conclusione.** $\\lambda={tex(a * b)}$" + ("." if ans else f", non ${tex(lam)}$.")]
        out.append(vf(f"g04e{i:02d}", CH, "4.3", "Coordinate ellittiche", Q, ans,
                      "Si riscalano gli assi per trasformare l'ellisse nel cerchio; il fattore è il determinante jacobiano, cioè il prodotto dei semiassi.",
                      steps, None if ans else f"$\\lambda={tex(a * b)}$.", "Usare i quadrati dei semiassi ($a^2b^2$) o il loro reciproco al posto di $ab$."))
    return out


# ---------------------------------------------------------------- divergence and curl
def div_rot():
    specs = [((x**2 * y, y * z, x * z**2), (1, 1, 1)), ((x * y * z, x**2 - z, y**2 * z), (1, 2, 1)),
             ((sp.exp(x) * y, x * z, sp.sin(y) * z), (0, 0, 2)), ((y**2, z**2, x**2), (1, 2, 3)),
             ((x * z, x * y**2, y * z**3), (2, 1, 1)), ((y * z, x * z, x * y), (1, 1, 1))]
    out = []
    rng = random.Random(404)
    for i, (F, P) in enumerate(specs, 1):
        P1, P2, P3 = F
        sub = {x: P[0], y: P[1], z: P[2]}
        dv = sp.diff(P1, x) + sp.diff(P2, y) + sp.diff(P3, z)
        rot = (sp.diff(P3, y) - sp.diff(P2, z), sp.diff(P1, z) - sp.diff(P3, x), sp.diff(P2, x) - sp.diff(P1, y))
        rP = tuple(sp.simplify(c.subs(sub)) for c in rot)
        Fs = f"F(x,y,z)={vec(P1, P2, P3)}"
        if i % 2 == 1:
            dP = sp.simplify(dv.subs(sub))
            Q = f"Sia ${Fs}$. Allora $\\operatorname{{div}}F{pt(*P)}$ vale"
            wrong = [sum(rP), dP + 1, -dP, dP + 2, 2 * dP, 0, 1]
            steps = [f"**Definizione.** $\\operatorname{{div}}F=\\partial_xF_1+\\partial_yF_2+\\partial_zF_3$ [[operatori]].",
                     f"**Derivate.** ${tex(sp.diff(P1, x))}+{tex(sp.diff(P2, y))}+{tex(sp.diff(P3, z))}$.".replace("+-", "-"),
                     f"**Nel punto.** $\\operatorname{{div}}F{pt(*P)}={tex(dP)}$."]
            out.append(mc(rng, f"g04o{i:02d}", CH, "4.5", "Divergenza", Q, dP, wrong,
                          "La divergenza è uno scalare: si deriva ogni componente rispetto alla «sua» variabile.",
                          steps, f"la divergenza vale ${tex(dP)}$", "Derivare una componente rispetto alla variabile sbagliata."))
        else:
            right = f"${vec(*rP)}$"
            neg = f"${vec(*[-c for c in rP])}$"
            perm = f"${vec(rP[1], rP[2], rP[0])}$"
            sw = f"${vec(rP[0], -rP[1], rP[2])}$"
            Q = f"Sia ${Fs}$. Allora $\\operatorname{{rot}}F{pt(*P)}$ vale"
            steps = [f"**Definizione.** $\\operatorname{{rot}}F=\\big(\\partial_yF_3-\\partial_zF_2,\\ \\partial_zF_1-\\partial_xF_3,\\ \\partial_xF_2-\\partial_yF_1\\big)$ [[operatori]].",
                     f"**Componenti.** $\\operatorname{{rot}}F={vec(*rot)}$.",
                     f"**Nel punto.** ${vec(*rP)}$."]
            out.append(mc(rng, f"g04o{i:02d}", CH, "4.5", "Rotore", Q, right, [neg, perm, sw, f"${vec(*[c + 1 for c in rP])}$", f"${vec(2, 2, 2)}$", f"${vec(0, 0, 2)}$"],
                          "Il rotore è un vettore; il determinante simbolico con $\\nabla$ nella seconda riga evita errori di segno.",
                          steps, f"il rotore vale ${vec(*rP)}$", "Sbagliare il segno della seconda componente: è $\\partial_zF_1-\\partial_xF_3$.", fmt=KEEP))
    return out


# ---------------------------------------------------------------- irrotational parameters
def irrot():
    a, b, c, d = sp.symbols("alpha beta gamma delta", real=True)
    A, B, C, D = sp.symbols("A B C D", real=True)
    rho = x**2 + y**2
    fams = [
        ((a * x * y + b * y**2, c * x**2 + d * x * y), "\\alpha=2\\gamma\\ \\text{e}\\ \\delta=2\\beta", {a: 2 * c, d: 2 * b},
         ["\\alpha=\\gamma\\ \\text{e}\\ \\delta=\\beta", "2\\alpha=\\gamma\\ \\text{e}\\ 2\\delta=\\beta", "\\alpha=2\\beta\\ \\text{e}\\ \\delta=2\\gamma"], "αβγδ"),
        ((a * x**2 * y + b * y**3, c * x**3 + d * x * y**2), "\\alpha=3\\gamma\\ \\text{e}\\ \\delta=3\\beta", {a: 3 * c, d: 3 * b},
         ["\\alpha=\\gamma\\ \\text{e}\\ \\delta=\\beta", "3\\alpha=\\gamma\\ \\text{e}\\ 3\\delta=\\beta", "\\alpha=3\\beta\\ \\text{e}\\ \\delta=3\\gamma"], "αβγδ"),
        (((A * x + B * y) / rho**2, (C * x + D * y) / rho**2), "A=D\\ \\text{e}\\ B=C=0", {A: D, B: 0, C: 0},
         ["A=D\\ \\text{e}\\ B=-C", "A=D\\ \\text{e}\\ B=C", "A=-D\\ \\text{e}\\ B=C"], "ABCD"),
        (((A * x + B * y) / (x**2 + 4 * y**2), (C * x + D * y) / (x**2 + 4 * y**2)), "D=4A\\ \\text{e}\\ B=-C", {D: 4 * A, B: -C},
         ["A=D\\ \\text{e}\\ B=-C", "D=4A\\ \\text{e}\\ B=C", "A=4D\\ \\text{e}\\ B=-C"], "ABCD"),
        ((a * y * sp.exp(x * y), b * x * sp.exp(x * y) + c), "\\alpha=\\beta,\\ \\text{per ogni}\\ \\gamma", {a: b},
         ["\\alpha=\\beta\\ \\text{e}\\ \\gamma=0", "\\alpha=-\\beta,\\ \\text{per ogni}\\ \\gamma", "\\alpha=\\beta=\\gamma"], "αβγ"),
    ]
    out = []
    rng = random.Random(405)
    for i, ((P, Qf), right, cond, wrongs, _) in enumerate(fams, 1):
        curl = sp.simplify(sp.diff(Qf, x) - sp.diff(P, y))
        assert sp.simplify(curl.subs(cond)) == 0
        num = sp.numer(sp.together(curl)).subs(sp.exp(x * y), 1)
        coeffs = sp.Poly(sp.expand(num), x, y).coeffs()
        sol = sp.solve(coeffs, list(curl.free_symbols - {x, y}), dict=True)
        assert sol, (P, Qf)
        dom = "\\mathbb R^2\\setminus\\{(0,0)\\}" if P.has(1 / rho) or sp.denom(sp.together(P)) != 1 else "\\mathbb R^2"
        Q = f"Il campo $F(x,y)=\\left({tex(P)},\\ {tex(Qf)}\\right)$, definito su ${dom}$, è irrotazionale quando"
        cond_txt = ",\\ ".join(f"{tex(k)}={tex(w)}" for k, w in cond.items())
        steps = [f"**Condizione.** In due variabili $F$ è irrotazionale se $\\partial_xF_2=\\partial_yF_1$ [[irrot]].",
                 f"**Derivate.** $\\partial_xF_2-\\partial_yF_1={tex(sp.factor(curl))}$.",
                 f"**Annullare ogni coefficiente.** Il numeratore deve essere il polinomio nullo: ${cond_txt}$" + (", senza condizioni sugli altri parametri." if len(cond) < len(curl.free_symbols - {x, y}) else ".")]
        out.append(mc(rng, f"g04i{i:02d}", CH, "4.5", "Campo irrotazionale con parametri", Q, f"${right}$", [f"${w}$" for w in wrongs],
                      "Si calcola $\\partial_xF_2-\\partial_yF_1$ e si impone che sia identicamente nullo: ogni coefficiente del numeratore deve annullarsi.",
                      steps, f"serve ${right}$", "Imporre la condizione solo in un punto, o confrontare le componenti invece delle derivate incrociate.", fmt=KEEP))
    return out


# ---------------------------------------------------------------- scalar or vector? identities
TYPES = [
    ("\\operatorname{div}(\\nabla f(x))-x\\cdot\\nabla f(x)", "R", "una divergenza (scalare) meno un prodotto scalare (scalare)"),
    ("x\\cdot\\nabla f(x)+\\operatorname{div}(x-\\nabla f(x))", "R", "un prodotto scalare più una divergenza: entrambi scalari"),
    ("\\operatorname{rot}(\\nabla f(x))+x", "R3", "un rotore (vettore) più il vettore $x$"),
    ("\\nabla\\big(\\operatorname{div}(xf(x))\\big)", "R3", "il gradiente di uno scalare, quindi un vettore"),
    ("f(x)\\,x-\\nabla f(x)", "R3", "uno scalare per un vettore, meno un vettore"),
    ("\\operatorname{div}\\big(\\operatorname{rot}(x f(x))\\big)", "R", "una divergenza, quindi uno scalare (anzi identicamente nulla)"),
]


def types_bank():
    out = []
    claims = [("R3", False), ("R", True), ("R", False), ("R3", True), ("R", False), ("R", True)]
    for i, ((expr, truth, why), (claim, _)) in enumerate(zip(TYPES, claims), 1):
        target = "\\mathbb R" if claim == "R" else "\\mathbb R^3"
        ans = claim == truth
        Q = f"Sia $f:\\mathbb R^3\\to\\mathbb R$ di classe $C^2$ e $\\Phi(x)={expr}$. Allora $\\Phi:\\mathbb R^3\\to{target}$."
        steps = ["**Tipi degli operatori.** $\\nabla f$ è un vettore; $\\operatorname{div}$ trasforma un vettore in uno scalare; $\\operatorname{rot}$ un vettore in un vettore; il prodotto scalare dà uno scalare [[operatori]].",
                 f"**Qui.** $\\Phi$ è {why}: " + ("$\\Phi:\\mathbb R^3\\to\\mathbb R$." if truth == "R" else "$\\Phi:\\mathbb R^3\\to\\mathbb R^3$.")]
        out.append(vf(f"g04t{i:02d}", CH, "4.5", "Scalare o vettore?", Q, ans,
                      "Basta seguire il tipo (scalare o vettore) di ogni pezzo, senza calcolare nulla.", steps, None,
                      "Confondere $\\operatorname{div}$ (dà uno scalare) con $\\nabla$ (dà un vettore)."))
    return out


BANK = [
    ("4.5", "Rotore di un gradiente", "Se $f\\in C^2(\\mathbb R^3)$, allora $\\operatorname{rot}(\\nabla f)=0$.", True,
     "È una conseguenza del teorema di Schwarz.",
     ["**Componenti.** La prima è $\\partial_y\\partial_zf-\\partial_z\\partial_yf=0$, e così le altre [[schwarz]] [[operatori]]."], None, None),
    ("4.5", "Divergenza di un rotore", "Se $F\\in C^2(\\mathbb R^3,\\mathbb R^3)$, allora $\\operatorname{div}(\\operatorname{rot}F)=0$.", True,
     "Anche questa è Schwarz: le derivate miste si cancellano a coppie.",
     ["**Calcolo.** $\\partial_x(\\partial_yF_3-\\partial_zF_2)+\\partial_y(\\partial_zF_1-\\partial_xF_3)+\\partial_z(\\partial_xF_2-\\partial_yF_1)=0$ [[operatori]]."], None, None),
    ("4.5", "Divergenza di un gradiente", "Se $f\\in C^2(\\mathbb R^3)$, allora $\\operatorname{div}(\\nabla f)=0$.", False,
     "$\\operatorname{div}(\\nabla f)$ è il laplaciano $f_{xx}+f_{yy}+f_{zz}$, che in generale non è nullo.",
     ["**Controesempio.** $f=x^2$: $\\nabla f=(2x,0,0)$ e $\\operatorname{div}\\nabla f=2$ [[operatori]]."], None, "Confondere con $\\operatorname{rot}(\\nabla f)=0$."),
    ("4.4", "Jacobiano delle sferiche", "In coordinate sferiche $x=\\rho\\sin\\varphi\\cos\\theta$, $y=\\rho\\sin\\varphi\\sin\\theta$, $z=\\rho\\cos\\varphi$ si ha $dx\\,dy\\,dz=\\rho^2\\sin\\varphi\\,d\\rho\\,d\\varphi\\,d\\theta$.", True,
     "È il valore assoluto del determinante jacobiano; con $\\varphi\\in[0,\\pi]$ il seno è non negativo.",
     ["**Jacobiano.** $|\\det J|=\\rho^2\\sin\\varphi$ [[coord-spazio]]."], None, None),
    ("4.4", "Jacobiano delle cilindriche", "In coordinate cilindriche $x=r\\cos\\theta$, $y=r\\sin\\theta$, $z=z$ si ha $dx\\,dy\\,dz=r^2\\,dr\\,d\\theta\\,dz$.", False,
     "Le cilindriche sono le polari nel piano più la quota: il fattore è $r$, non $r^2$.",
     ["**Jacobiano.** $\\det J=r$ [[coord-spazio]]."], "il fattore è $r$.", "Confondere con il $\\rho^2$ delle sferiche."),
    ("4.4", "Semisfera in sferiche", "La semisfera $\\{x^2+y^2+z^2\\le4,\\ z\\ge0\\}$ in coordinate sferiche è $\\rho\\in[0,2]$, $\\theta\\in[0,2\\pi]$, $\\varphi\\in[0,\\frac\\pi2]$.", True,
     "$\\varphi$ è l'angolo dal semiasse $z$ positivo: $z\\ge0$ vuol dire $\\cos\\varphi\\ge0$.",
     ["**Raggio.** $\\rho^2\\le4$.", "**Angoli.** $z=\\rho\\cos\\varphi\\ge0$ se e solo se $\\varphi\\in[0,\\frac\\pi2]$; $\\theta$ libero [[coord-spazio]]."], None, None),
    ("4.4", "Cono in sferiche", "Il cono $\\{z\\ge\\sqrt{x^2+y^2}\\}$ in coordinate sferiche è $\\varphi\\in[0,\\frac\\pi4]$.", True,
     "Sulla superficie del cono $z=r$, cioè l'angolo con l'asse $z$ è $\\frac\\pi4$.",
     ["**Sostituzione.** $\\rho\\cos\\varphi\\ge\\rho\\sin\\varphi$ equivale a $\\tan\\varphi\\le1$, cioè $\\varphi\\le\\frac\\pi4$ [[coord-spazio]]."], None, None),
    ("4.3", "Jacobiano delle ellittiche", "Con $x=ar\\cos\\theta$, $y=br\\sin\\theta$ ($a,b>0$) si ha $dx\\,dy=ab\\,r\\,dr\\,d\\theta$.", True,
     "È la composizione di un riscalamento degli assi (fattore $ab$) con le polari (fattore $r$).",
     ["**Determinante.** $\\det\\begin{pmatrix}a\\cos\\theta&-ar\\sin\\theta\\\\b\\sin\\theta&br\\cos\\theta\\end{pmatrix}=abr$ [[coord-polari]]."], None, None),
    ("4.1", "Dimensioni della jacobiana", "Se $F:\\mathbb R^3\\to\\mathbb R^2$ è differenziabile, la sua matrice jacobiana è $3\\times2$.", False,
     "Righe = componenti di $F$ (qui 2), colonne = variabili (qui 3).",
     ["**Forma.** $J_F$ ha 2 righe e 3 colonne: è $2\\times3$ [[jacobiana]]."], "è $2\\times3$.", None),
]


def exercises():
    return jac_matrix() + chain_mat() + ellipse() + div_rot() + irrot() + types_bank() + bank("g04v", CH, BANK)
