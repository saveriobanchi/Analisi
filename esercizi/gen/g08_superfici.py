"""Chapter 8: surfaces, area, surface integrals, flux, divergence and Stokes theorems."""
import random

import sympy as sp

from common import KEEP, bank, mc, tex, x, y, z

CH = 8
pi = sp.pi
r, q = sp.symbols("r q", nonnegative=True)
ph = sp.Symbol("varphi", nonnegative=True)


def vec(*c):
    return "(" + ",\\ ".join(tex(w) for w in c) + ")"


# ---------------------------------------------------------------- area of a graph
def graph_area():
    specs = [
        (x**2 + y**2, "disc", 1, "\\{x^2+y^2\\le1\\}"),
        (2 * x + 2 * y + 1, "disc", 2, "\\{x^2+y^2\\le4\\}"),
        (x * y, "disc", 1, "\\{x^2+y^2\\le1\\}"),
        (sp.sqrt(4 - x**2 - y**2), "disc", 1, "\\{x^2+y^2\\le1\\}"),
        (3 - x - 2 * y, "rect", (2, 3), "[0,2]\\times[0,3]"),
    ]
    out = []
    rng = random.Random(801)
    for i, (f, kind, size, Dtxt) in enumerate(specs, 1):
        fx, fy = sp.diff(f, x), sp.diff(f, y)
        el = sp.sqrt(1 + fx**2 + fy**2)
        if kind == "disc":
            elp = sp.simplify(el.subs({x: r * sp.cos(q), y: r * sp.sin(q)}))
            A = sp.simplify(sp.integrate(sp.integrate(elp * r, (r, 0, size)), (q, 0, 2 * pi)))
            elpt = "\\frac{2}{\\sqrt{4-r^2}}" if f.has(sp.sqrt(4 - x**2 - y**2)) else tex(elp)
            how = f"In polari: $\\int_0^{{2\\pi}}\\int_0^{{{size}}}{elpt}\\,r\\,dr\\,d\\theta={tex(A)}$."
            areaD = pi * size**2
        else:
            a, b = size
            A = sp.simplify(sp.integrate(sp.integrate(el, (y, 0, b)), (x, 0, a)))
            how = f"L'integranda è costante: basta moltiplicarla per l'area del rettangolo, ${tex(el)}\\cdot {a * b}={tex(A)}$."
            areaD = a * b
        ft = "\\sqrt{4-x^2-y^2}" if f.has(sp.sqrt(4 - x**2 - y**2)) else tex(f)
        elt = "\\frac{2}{\\sqrt{4-x^2-y^2}}" if f.has(sp.sqrt(4 - x**2 - y**2)) else tex(sp.simplify(el))
        Q = f"L'area della superficie $\\Sigma=\\{{z={ft},\\ (x,y)\\in D\\}}$, con $D={Dtxt}$, vale"
        if f.has(sp.sqrt(4 - x**2 - y**2)):
            fx, fy = -x / sp.Symbol("\\sqrt{4-x^2-y^2}"), -y / sp.Symbol("\\sqrt{4-x^2-y^2}")
        steps = [f"**Superficie cartesiana.** Per $z=f(x,y)$: $d\\sigma=\\sqrt{{1+f_x^2+f_y^2}}\\,dx\\,dy$ [[int-sup]].",
                 f"**Elemento d'area.** $f_x={tex(fx)}$, $f_y={tex(fy)}$, quindi $\\sqrt{{1+f_x^2+f_y^2}}={elt}$.",
                 f"**Integrale.** {how}"]
        wrong = [areaD, 2 * A, A / 2, sp.simplify(A * 2 / pi) if A.has(pi) else A * pi, A + 1]
        out.append(mc(rng, f"g08a{i:02d}", CH, "8.2", "Area di una superficie", Q, A, wrong,
                      "Grafico di una funzione: l'area è l'integrale su $D$ di $\\sqrt{1+|\\nabla f|^2}$.",
                      steps, f"l'area vale ${tex(A)}$", "Confondere l'area della superficie con l'area della sua proiezione $D$."))
    return out


# ---------------------------------------------------------------- surface integrals
def surf_int():
    out = []
    rng = random.Random(802)
    items = []
    R = 2
    v1 = sp.integrate(sp.integrate((R * sp.cos(ph))**2 * R**2 * sp.sin(ph), (ph, 0, pi)), (q, 0, 2 * pi))
    items.append((f"$\\displaystyle\\iint_\\Sigma z^2\\,d\\sigma$, con $\\Sigma$ la sfera $x^2+y^2+z^2={R**2}$, vale", v1,
                  [f"**Parametrizzazione sferica.** $\\Sigma(\\varphi,\\theta)=({R}\\sin\\varphi\\cos\\theta,{R}\\sin\\varphi\\sin\\theta,{R}\\cos\\varphi)$, $d\\sigma={R**2}\\sin\\varphi\\,d\\varphi\\,d\\theta$ [[superfici]] [[int-sup]].",
                   f"**Integrale.** $\\int_0^{{2\\pi}}\\int_0^\\pi{R**2}\\cos^2\\varphi\\cdot{R**2}\\sin\\varphi\\,d\\varphi\\,d\\theta=2\\pi\\cdot16\\cdot\\frac23={tex(v1)}$.",
                   "**Controllo per simmetria.** $\\iint x^2=\\iint y^2=\\iint z^2$ e la somma è $R^2\\cdot4\\pi R^2$: ciascuno vale $\\frac{4\\pi R^4}{3}$ [[simmetria]]."]))
    v2 = sp.integrate(sp.integrate(z * 3, (z, 0, 2)), (q, 0, 2 * pi))
    items.append(("$\\displaystyle\\iint_\\Sigma z\\,d\\sigma$, con $\\Sigma=\\{x^2+y^2=9,\\ 0\\le z\\le2\\}$ (superficie laterale del cilindro), vale", v2,
                  ["**Parametrizzazione.** $(3\\cos\\theta,3\\sin\\theta,z)$, $d\\sigma=3\\,d\\theta\\,dz$ [[superfici]].",
                   f"**Integrale.** $\\int_0^{{2\\pi}}\\int_0^2z\\cdot3\\,dz\\,d\\theta={tex(v2)}$ [[int-sup]]."]))
    v3 = sp.integrate(sp.integrate(x * sp.sqrt(3), (y, 0, 1 - x)), (x, 0, 1))
    items.append(("$\\displaystyle\\iint_\\Sigma x\\,d\\sigma$, con $\\Sigma=\\{z=1-x-y,\\ x\\ge0,\\ y\\ge0,\\ z\\ge0\\}$, vale", v3,
                  ["**Grafico.** $z=1-x-y$ su $T=\\{x,y\\ge0,\\ x+y\\le1\\}$, $d\\sigma=\\sqrt{1+1+1}\\,dx\\,dy=\\sqrt3\\,dx\\,dy$ [[int-sup]].",
                   f"**Integrale.** $\\sqrt3\\iint_Tx\\,dx\\,dy=\\sqrt3\\cdot\\frac16={tex(v3)}$."]))
    v4 = sp.integrate(sp.integrate(R * sp.cos(ph) * R**2 * sp.sin(ph), (ph, 0, pi / 2)), (q, 0, 2 * pi))
    items.append((f"$\\displaystyle\\iint_\\Sigma z\\,d\\sigma$, con $\\Sigma=\\{{x^2+y^2+z^2={R**2},\\ z\\ge0\\}}$, vale", v4,
                  [f"**Sferiche.** $z={R}\\cos\\varphi$, $d\\sigma={R**2}\\sin\\varphi\\,d\\varphi\\,d\\theta$, $\\varphi\\in[0,\\frac\\pi2]$ [[superfici]].",
                   f"**Integrale.** $2\\pi\\cdot{R**3}\\int_0^{{\\pi/2}}\\cos\\varphi\\sin\\varphi\\,d\\varphi={tex(v4)}$ [[int-sup]]."]))
    v5 = sp.integrate(sp.integrate(r * sp.sqrt(2) * r, (r, 0, 1)), (q, 0, 2 * pi))
    items.append(("$\\displaystyle\\iint_\\Sigma z\\,d\\sigma$, con $\\Sigma=\\{z=\\sqrt{x^2+y^2},\\ z\\le1\\}$, vale", v5,
                  ["**Cono come grafico.** $|\\nabla f|=1$, quindi $d\\sigma=\\sqrt2\\,dx\\,dy$ [[int-sup]].",
                   f"**Polari.** $\\int_0^{{2\\pi}}\\int_0^1r\\cdot\\sqrt2\\,r\\,dr\\,d\\theta={tex(v5)}$."]))
    for i, (Q, val, steps) in enumerate(items, 1):
        val = sp.simplify(val)
        out.append(mc(rng, f"g08s{i:02d}", CH, "8.2", "Integrale di superficie", Q, val, [2 * val, val / 2, sp.simplify(val * 3 / 4), val + 1, -val],
                      "Si parametrizza la superficie, si calcola $d\\sigma=\\|\\Sigma_u\\times\\Sigma_v\\|\\,du\\,dv$ e si integra.",
                      steps, f"il valore è ${tex(val)}$", "Dimenticare il fattore $\\|\\Sigma_u\\times\\Sigma_v\\|$ (per la sfera $R^2\\sin\\varphi$, per il cilindro $R$)."))
    return out


# ---------------------------------------------------------------- flux and divergence theorem
def flux():
    out = []
    rng = random.Random(803)
    items = []
    v = 4 * pi * 8
    items.append(("Il flusso uscente del campo $F=(x,y,z)$ dalla sfera $x^2+y^2+z^2=4$ vale", v,
                  ["**Divergenza.** $\\operatorname{div}F=3$ [[operatori]].",
                   "**Teorema della divergenza.** Flusso uscente $=\\iiint_B3\\,dV=3\\cdot\\frac43\\pi\\cdot8=32\\pi$ [[gauss]].",
                   "**Controllo diretto.** Sulla sfera $F\\cdot n=\\frac{x^2+y^2+z^2}{2}=2$, area $16\\pi$: di nuovo $32\\pi$ [[flusso]]."], "5.5"))
    v = sp.integrate(sp.integrate(sp.integrate(3 * rr**2 * rr**2 * sp.sin(ph), (rr, 0, 1)), (ph, 0, pi)), (q, 0, 2 * pi)) if (rr := sp.Symbol("rr", positive=True)) else 0
    items.append(("Il flusso uscente di $F=(x^3,y^3,z^3)$ dalla sfera unitaria vale", sp.simplify(v),
                  ["**Divergenza.** $\\operatorname{div}F=3(x^2+y^2+z^2)$ [[operatori]].",
                   f"**Gauss in sferiche.** $\\iiint_B3\\rho^2\\,dV=3\\int_0^{{2\\pi}}\\int_0^\\pi\\int_0^1\\rho^4\\sin\\varphi\\,d\\rho\\,d\\varphi\\,d\\theta={tex(sp.simplify(v))}$ [[gauss]] [[cil-sfer-int]]."], None))
    v = sp.integrate(sp.integrate(sp.integrate(x + y + z, (x, 0, 1)), (y, 0, 1)), (z, 0, 1))
    items.append(("Il flusso uscente di $F=(xy,\\ yz,\\ zx)$ dal bordo del cubo $[0,1]^3$ vale", v,
                  ["**Divergenza.** $\\operatorname{div}F=y+z+x$ [[operatori]].",
                   f"**Gauss.** $\\iiint_{{[0,1]^3}}(x+y+z)\\,dV=3\\cdot\\frac12={tex(v)}$ [[gauss]]."], None))
    v = sp.Integer(2) * pi * 4 * 3
    items.append(("Il flusso del campo $F=(x,y,0)$ attraverso la superficie laterale del cilindro $\\{x^2+y^2=4,\\ 0\\le z\\le3\\}$, con normale uscente, vale", v,
                  ["**Normale.** Sulla superficie laterale $n=\\frac{(x,y,0)}{2}$ [[superfici]].",
                   "**Prodotto scalare.** $F\\cdot n=\\frac{x^2+y^2}{2}=2$, costante [[flusso]].",
                   f"**Flusso.** $2\\cdot\\operatorname{{Area}}=2\\cdot(2\\pi\\cdot2\\cdot3)={tex(v)}$."], None))
    v = pi
    items.append(("Il flusso del campo $F=(0,0,1)$ attraverso la semisfera $\\{x^2+y^2+z^2=1,\\ z\\ge0\\}$, con normale verso l'alto, vale", v,
                  ["**Grafico.** $z=\\sqrt{1-x^2-y^2}$; con normale verso l'alto $N\\,dx\\,dy=(-f_x,-f_y,1)\\,dx\\,dy$ [[superfici]].",
                   "**Flusso.** $F\\cdot N=1$: il flusso è l'area del disco proiezione, $\\pi$ [[flusso]].",
                   "**Oppure Gauss.** $\\operatorname{div}F=0$: il flusso attraverso la semisfera è uguale a quello attraverso il disco di base, cioè $\\pi$ [[gauss]]."], None))
    v = sp.integrate(sp.integrate(sp.integrate(2 * z * r, (z, 0, 2)), (r, 0, 1)), (q, 0, 2 * pi))
    items.append(("Il flusso uscente di $F=(0,\\ 0,\\ z^2)$ dal bordo del cilindro pieno $\\{x^2+y^2\\le1,\\ 0\\le z\\le2\\}$ vale", v,
                  ["**Divergenza.** $\\operatorname{div}F=2z$ [[operatori]].",
                   f"**Gauss in cilindriche.** $\\int_0^{{2\\pi}}\\int_0^1\\int_0^22z\\,r\\,dz\\,dr\\,d\\theta={tex(v)}$ [[gauss]].",
                   "**Controllo.** Solo il tappo superiore contribuisce: $F\\cdot n=4$ su un disco di area $\\pi$."], None))
    for i, (Q, val, steps, _) in enumerate(items, 1):
        val = sp.simplify(val)
        out.append(mc(rng, f"g08f{i:02d}", CH, "8.4" if "uscente" in Q and "bordo" in Q or "sfera" in Q and "uscente" in Q else "8.3",
                      "Flusso", Q, val, [-val, 2 * val, val / 2, sp.simplify(val / 3), 0, val + 1],
                      "Superficie chiusa: teorema della divergenza. Superficie aperta: parametrizzazione e $F\\cdot N$, oppure si chiude la superficie.",
                      steps, f"il flusso vale ${tex(val)}$", "Sbagliare l'orientazione della normale: il flusso cambia segno."))
    return out


def normals():
    specs = [(x**2 + y**2, (1, 1)), (x * y, (2, 1)), (sp.exp(x - y), (1, 1))]
    out = []
    rng = random.Random(804)
    for i, (f, P) in enumerate(specs, 1):
        fx, fy = [sp.diff(f, v).subs({x: P[0], y: P[1]}) for v in (x, y)]
        z0 = f.subs({x: P[0], y: P[1]})
        right = f"${vec(-fx, -fy, 1)}$"
        wrong = [f"${vec(fx, fy, 1)}$", f"${vec(fx, fy, -1)}$" if (fx, fy) != (0, 0) else "$(1,0,0)$", f"${vec(-fy, -fx, 1)}$", f"${vec(fx, fy, 0)}$"]
        Q = f"Un vettore normale alla superficie $z={tex(f)}$ nel punto $({P[0]},{P[1]},{tex(z0)})$, con terza componente positiva, è"
        steps = [f"**Grafico.** $\\Sigma(x,y)=(x,y,f(x,y))$: $\\Sigma_x\\times\\Sigma_y=(-f_x,-f_y,1)$ [[superfici]].",
                 f"**Nel punto.** $f_x={tex(fx)}$, $f_y={tex(fy)}$: normale ${vec(-fx, -fy, 1)}$."]
        out.append(mc(rng, f"g08n{i:02d}", CH, "8.1", "Normale a una superficie", Q, right, wrong,
                      "Per un grafico la normale è $(-f_x,-f_y,1)$: si ricava dal prodotto vettoriale dei vettori tangenti.",
                      steps, f"la normale è ${vec(-fx, -fy, 1)}$", "Dimenticare i segni meno: $(f_x,f_y,1)$ non è ortogonale al piano tangente.", fmt=KEEP))
    return out


BANK = [
    ("8.5", "Teorema di Stokes", "Se $\\Sigma$ è una superficie regolare orientata con bordo $\\partial\\Sigma$ orientato coerentemente e $F\\in C^1$, allora $\\displaystyle\\oint_{\\partial\\Sigma}F\\cdot d\\gamma=\\iint_\\Sigma\\operatorname{rot}F\\cdot n\\,d\\sigma$.", True,
     "È l'enunciato del teorema di Stokes: la circuitazione sul bordo è il flusso del rotore.",
     ["**Enunciato.** Circuitazione lungo il bordo = flusso del rotore attraverso la superficie [[stokes]]."], None, None),
    ("8.5", "Stokes e Green", "La formula di Green è il caso particolare del teorema di Stokes per una regione piana con $n=(0,0,1)$.", True,
     "Con $\\Sigma\\subset\\{z=0\\}$ e $n=e_3$ si ha $\\operatorname{rot}F\\cdot e_3=\\partial_xF_2-\\partial_yF_1$.",
     ["**Specializzazione.** $\\iint_D\\operatorname{rot}F\\cdot e_3\\,dx\\,dy=\\iint_D(\\partial_xF_2-\\partial_yF_1)$ [[stokes]] [[green]]."], None, None),
    ("8.5", "Stessa frontiera", "Due superfici orientate con lo stesso bordo (orientato allo stesso modo) hanno lo stesso flusso di $\\operatorname{rot}F$.", True,
     "Per Stokes entrambi i flussi valgono la circuitazione di $F$ lungo il bordo comune.",
     ["**Stokes due volte.** $\\iint_{\\Sigma_1}\\operatorname{rot}F\\cdot n=\\oint_{\\partial}F\\cdot d\\gamma=\\iint_{\\Sigma_2}\\operatorname{rot}F\\cdot n$ [[stokes]]."], None, None),
    ("8.4", "Flusso di un rotore su una superficie chiusa", "Se $\\Sigma$ è il bordo di un solido regolare e $F\\in C^2$, il flusso di $\\operatorname{rot}F$ attraverso $\\Sigma$ è nullo.", True,
     "Teorema della divergenza più $\\operatorname{div}(\\operatorname{rot}F)=0$.",
     ["**Gauss.** $\\iint_\\Sigma\\operatorname{rot}F\\cdot n=\\iiint_E\\operatorname{div}(\\operatorname{rot}F)=0$ [[gauss]] [[operatori]]."], None, None),
    ("8.4", "Divergenza nulla", "Se $\\operatorname{div}F=0$ in $\\mathbb R^3$, il flusso di $F$ attraverso ogni superficie (anche non chiusa) è nullo.", False,
     "Il teorema della divergenza parla di superfici chiuse.",
     ["**Controesempio.** $F=(0,0,1)$ ha divergenza nulla ma flusso $\\pi$ attraverso il disco unitario orizzontale [[flusso]] [[gauss]]."], None, None),
    ("8.3", "Orientazione", "Invertendo l'orientazione della normale, il flusso di un campo attraverso una superficie cambia segno.", True,
     "Il flusso è $\\iint F\\cdot n\\,d\\sigma$: con $-n$ cambia segno.",
     ["**Definizione.** $\\Phi=\\iint_\\Sigma F\\cdot n\\,d\\sigma$ [[flusso]]."], None, None),
    ("8.2", "Area e parametrizzazione", "L'area di una superficie regolare dipende dalla parametrizzazione scelta.", False,
     "Come la lunghezza di una curva, l'area è invariante per riparametrizzazione.",
     ["**Cambio di variabili.** $\\|\\Sigma_u\\times\\Sigma_v\\|$ si moltiplica per il jacobiano del cambio di parametri, che compensa il cambio di dominio [[int-sup]]."], None, None),
    ("8.1", "Normale alla sfera", "Nella parametrizzazione sferica di raggio $R$ si ha $\\|\\Sigma_\\varphi\\times\\Sigma_\\theta\\|=R^2\\sin\\varphi$.", True,
     "È l'elemento d'area della sfera.",
     ["**Calcolo.** $\\Sigma_\\varphi\\times\\Sigma_\\theta=R\\sin\\varphi\\,\\Sigma$, di norma $R^2\\sin\\varphi$ [[superfici]]."], None, None),
]


def exercises():
    return graph_area() + surf_int() + flux() + normals() + bank("g08v", CH, BANK)
