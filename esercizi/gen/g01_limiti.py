"""Capitolo 1: limiti in due variabili."""
import random

import sympy as sp

from common import bank, m, mc, tex, x, y, t

KEEP = lambda s: s  # noqa: E731


def mono(var, e):
    if e == 0:
        return ""
    return var if e == 1 else f"{var}^{{{e}}}"


def weighted():
    """x^p y^q / (x^{2m} + a y^2): weighted degrees decide."""
    specs = [  # (p, q, m, a, swap)
        (2, 1, 2, 1, False), (3, 1, 2, 1, False), (1, 1, 2, 2, False), (2, 2, 2, 3, False),
        (3, 1, 3, 1, False), (4, 1, 3, 2, False), (2, 1, 3, 1, False), (1, 2, 3, 3, False),
        (2, 1, 2, 2, True), (4, 1, 2, 1, True), (3, 1, 3, 2, True), (0, 2, 2, 1, False),
        (1, 3, 2, 1, True), (2, 3, 3, 1, False),
    ]
    out = []
    rng = random.Random(101)
    for i, (p, q, mm, a, swap) in enumerate(specs, 1):
        u, v = ("y", "x") if swap else ("x", "y")
        num = (mono(u, p) + mono(v, q)) or "1"
        aa = "" if a == 1 else str(a)
        den = f"{u}^{{{2 * mm}}}+{aa}{v}^2"
        Q = f"$\\displaystyle\\lim_{{(x,y)\\to(0,0)}}\\frac{{{num}}}{{{den}}}$ vale"
        dn, dd = p + q * mm, 2 * mm
        val = sp.Rational(1, 1 + a)
        curve = f"{v}={u}^{{{mm}}}"
        idea = (f"Il denominatore mescola $ {u}^{{{2 * mm}}}$ e ${v}^2$: si usano gradi pesati, ${u}\\sim s$, "
                f"${v}\\sim s^{{{mm}}}$, in modo che i due termini abbiano lo stesso grado.")
        st = [f"**Pesi.** Con ${u}\\sim s$ e ${v}\\sim s^{{{mm}}}$ il denominatore ha grado ${dd}$ e il numeratore "
              f"${num}$ ha grado ${p}+{q}\\cdot{mm}={dn}$ [[gradi]]."]
        if dn > dd:
            right, wrong = "$0$", ["non esiste", m(val), "$1$", m(sp.Rational(1, a + 2))]
            st.append(f"**Previsione.** Il grado pesato del numeratore supera quello del denominatore: il limite dovrebbe essere 0.")
            st.append(f"**Stima.** Sia $\\rho=({u}^{{{2 * mm}}}+{v}^2)^{{1/{2 * mm}}}$, che tende a 0 con $(x,y)$. "
                      f"Allora $|{u}|\\le\\rho$ e $|{v}|\\le\\rho^{{{mm}}}$, e il denominatore è almeno $\\rho^{{{dd}}}$"
                      + ("" if a == 1 else f" (perché ${a}{v}^2\\ge {v}^2$)") + ". Quindi "
                      f"$$|f|\\le\\frac{{\\rho^{{{p}}}\\,\\rho^{{{q * mm}}}}}{{\\rho^{{{dd}}}}}=\\rho^{{{dn - dd}}}\\to0$$ [[confronto]].")
            res = "il limite vale $0$"
            trap = (f"Provare la curva ${curve}$, trovare 0, e concludere senza stima: una restrizione con limite 0 "
                    f"non prova nulla. Serve la stima, valida per tutti i punti [[lim-restr]].")
        else:
            right, wrong = "non esiste", ["$0$", m(val), "$1$", "$+\\infty$"]
            if dn == dd:
                st.append(f"**Previsione.** Gradi pesati uguali: il limite probabilmente non esiste, e la curva da provare è ${curve}$.")
                st.append(f"**Sulla curva** ${curve}$: $f={tex(val)}$ costante, perché numeratore e denominatore diventano "
                          f"${u}^{{{dd}}}$ e ${1 + a}\\,{u}^{{{dd}}}$.")
            else:
                st.append(f"**Previsione.** Il numeratore ha grado pesato minore: sulla curva ${curve}$ la funzione esplode.")
                st.append(f"**Sulla curva** ${curve}$: $f=\\dfrac{{{u}^{{{dn}}}}}{{{1 + a}\\,{u}^{{{dd}}}}}=\\dfrac{{1}}{{{1 + a}\\,{u}^{{{dd - dn}}}}}$, "
                          "che non ha limite finito.")
            ax = f"l'asse ${v}$" if p > 0 else f"l'asse ${u}$"
            st.append(f"**Un'altra restrizione.** Su {ax} il numeratore è nullo e $f=0$. Due restrizioni con "
                      "comportamenti diversi: il limite non esiste [[lim-restr]].")
            res = "il limite non esiste"
            trap = ("Provare solo le rette per l'origine" + (": su ognuna il limite è 0. " if p > 0 and q > 0 and p + q > 2 else ". ")
                    + "Le rette non bastano: la curva giusta viene dai pesi [[lim-dir]].")
        out.append(mc(rng, f"g01w{i:02d}", 1, "1.5", "Limiti con gradi pesati", Q, right, wrong, idea, st, res,
                      trap, fmt=KEEP))
    return out


TAY = {  # name: (TeX of numerator in u, order, leading coefficient, bound text)
    "e": ("e^{U}-1-U", 2, sp.Rational(1, 2), "|e^u-1-u|\\le u^2 \\text{ per } |u|\\le1"),
    "c": ("1-\\cos(U)", 2, sp.Rational(1, 2), "0\\le1-\\cos u\\le\\frac{u^2}{2}"),
    "l": ("\\ln(1+U)-U", 2, sp.Rational(-1, 2), "|\\ln(1+u)-u|\\le u^2 \\text{ per } |u|\\le\\frac12"),
    "s": ("U-\\sin(U)", 3, sp.Rational(1, 6), "0\\le |u-\\sin u|\\le\\frac{|u|^3}{6}"),
}


def taylor():
    specs = [  # (kind, a, b, den) den: 'abs' (alpha, beta) | 'sq' | 'rt'
        ("e", 1, 2, ("abs", 1, 1)), ("c", 2, -1, ("abs", 3, 1)), ("l", 1, 1, ("abs", 1, 2)),
        ("e", 1, -1, "sq"), ("c", 1, 1, "sq"), ("l", 2, 1, "sq"), ("s", 1, 1, "sq"),
        ("c", 1, -2, "rt"), ("e", 2, 1, "rt"), ("s", 1, -1, ("abs", 2, 1)), ("l", 1, -3, "rt"),
        ("e", 3, 1, ("abs", 1, 1)),
    ]
    out = []
    rng = random.Random(102)
    for i, (kind, a, b, den) in enumerate(specs, 1):
        U = sp.expand(a * x + b * y)
        Ut = tex(U)
        nt, order, lead, bound = TAY[kind]
        num = {"e": f"e^{{{Ut}}}-1-({Ut})", "c": f"1-\\cos({Ut})", "l": f"\\ln(1+{Ut})-({Ut})",
               "s": f"({Ut})-\\sin({Ut})"}[kind]
        if isinstance(den, tuple):
            al, be = den[1], den[2]
            dt = f"{'' if al == 1 else al}|x|+{'' if be == 1 else be}|y|"
            ddeg = 1
        elif den == "sq":
            dt, ddeg = "x^2+y^2", 2
        else:
            dt, ddeg = "\\sqrt{x^2+y^2}", 1
        Q = f"$\\displaystyle\\lim_{{(x,y)\\to(0,0)}}\\frac{{{num}}}{{{dt}}}$ vale"
        K = abs(a) + abs(b)
        idea = (f"Il numeratore dipende solo da $u={Ut}$ ed è un infinitesimo di ordine {order} in $u$. "
                f"Si confronta con il grado {ddeg} del denominatore.")
        st = [f"**Ordine del numeratore.** Con $u={Ut}$ il numeratore è ${nt.replace('U', 'u')}={tex(lead)}u^{order}+o(u^{order})$ [[equiv]]: "
              f"ha grado {order} in $(x,y)$, contro il grado {ddeg} del denominatore."]
        if order > ddeg:
            right = "$0$"
            wrong = ["non esiste", m(lead), m(lead * a * a), m(sp.Rational(1, 1) * a * a)]
            mu = min(den[1], den[2]) if isinstance(den, tuple) else 1
            cst = 1 if kind in "el" else (sp.Rational(1, 2) if kind == "c" else sp.Rational(1, 6))
            st.append(f"**Stima del numeratore.** Vale ${bound}$ [[stime]], e $|u|\\le{K}\\,r$ con $r=\\sqrt{{x^2+y^2}}$. "
                      f"Quindi vicino all'origine il numeratore è al più ${tex(cst * K ** order)}\\,r^{order}$.")
            if isinstance(den, tuple):
                st.append(f"**Denominatore.** ${dt}\\ge {'' if mu == 1 else mu}(|x|+|y|)\\ge {'' if mu == 1 else mu}\\,r$.")
            st.append(f"**Confronto.** $|f|\\le C\\,r^{{{order - ddeg}}}\\to0$, con $C$ costante: il limite vale 0 [[confronto]].")
            res = "il limite vale $0$"
            trap = "Fermarsi all'equivalenza e sostituire senza stimare: per concludere che il limite è 0 serve una maggiorazione valida in tutte le direzioni."
        else:
            right = "non esiste"
            lim_x = lead * a * a
            wrong = ["$0$", m(lim_x), m(lead), m(lim_x * 2)]
            st.append(f"**Previsione.** Stesso grado sopra e sotto: il limite dipende dalla direzione.")
            st.append(f"**Sull'asse $x$** ($y=0$): $u={tex(a * x)}$ e il rapporto tende a ${tex(lead)}\\cdot{a * a}={tex(lim_x)}$.")
            st.append(f"**Sulla retta** ${Ut}=0$: il numeratore è nullo e $f=0$. Due restrizioni con limiti diversi: il limite non esiste [[lim-restr]].")
            res = "il limite non esiste"
            trap = (f"Rispondere ${tex(lim_x)}$ guardando solo l'asse $x$: lungo la retta ${Ut}=0$ il numeratore si annulla.")
        out.append(mc(rng, f"g01t{i:02d}", 1, "1.6" if order > ddeg else "1.5", "Limiti con Taylor", Q, right, wrong,
                      idea, st, res, trap, fmt=KEEP))
    return out


def polar():
    specs = [(2, 1, 1), (1, 1, 1), (3, 2, 2), (2, 2, 2), (1, 2, sp.Rational(3, 2)), (2, 2, sp.Rational(3, 2)),
             (4, 0, 2), (3, 0, 1), (1, 3, 2), (2, 1, sp.Rational(3, 2))]
    out = []
    rng = random.Random(103)
    for i, (a, b, k) in enumerate(specs, 1):
        num = (mono("x", a) + mono("y", b)) or "1"
        dk = "x^2+y^2" if k == 1 else (f"(x^2+y^2)^{{{tex(k)}}}" if k != sp.Rational(1, 2) else "\\sqrt{x^2+y^2}")
        Q = f"$\\displaystyle\\lim_{{(x,y)\\to(0,0)}}\\frac{{{num}}}{{{dk}}}$ vale"
        deg, dd = a + b, 2 * k
        ang = f"\\cos^{{{a}}}\\theta" if a > 1 else ("\\cos\\theta" if a == 1 else "")
        ang += ("\\," if a and b else "") + (f"\\sin^{{{b}}}\\theta" if b > 1 else ("\\sin\\theta" if b == 1 else ""))
        idea = "Numeratore e denominatore sono omogenei: in polari si separa la parte in $\\rho$ dalla parte in $\\theta$."
        rp = "" if deg == dd else (f"\\rho^{{{tex(deg - dd)}}}\\," if deg - dd != 1 else "\\rho\\,")
        st = [f"**In polari.** $x=\\rho\\cos\\theta$, $y=\\rho\\sin\\theta$: $f={rp}{ang}$."]
        if deg > dd:
            right, wrong = "$0$", ["non esiste", "$1$", m(sp.Rational(1, 2)), "$+\\infty$"]
            st.append(f"**Stima uniforme.** $|{ang}|\\le1$, quindi $|f|\\le\\rho^{{{tex(deg - dd)}}}$, che non dipende da $\\theta$ e tende a 0 [[polari]].")
            res, trap = "il limite vale $0$", None
        else:
            right, wrong = "non esiste", ["$0$", "$1$", m(sp.Rational(1, 2)), m(sp.Rational(1, 4))]
            if deg == dd:
                st.append(f"**Dipende dall'angolo.** $f={ang}$ non dipende da $\\rho$ ma cambia con $\\theta$: "
                          + ("vale 0 su un asse e un valore non nullo sulla bisettrice" if a and b else "vale 1 su un asse e 0 sull'altro")
                          + ". Rette diverse danno limiti diversi [[lim-restr]].")
            else:
                st.append(f"**Esplode.** $\\rho^{{{tex(deg - dd)}}}\\to+\\infty$: dove ${ang}\\ne0$ la funzione non ha limite finito, "
                          "mentre sugli assi vale 0 [[lim-restr]].")
            res = "il limite non esiste"
            trap = "Dimenticare che in un limite contano tutte le direzioni: un valore che dipende da $\\theta$ vuol dire che il limite non esiste."
        out.append(mc(rng, f"g01p{i:02d}", 1, "1.6" if deg > dd else "1.5", "Limiti in coordinate polari", Q, right, wrong,
                      idea, st, res, trap, fmt=KEEP))
    return out


VF = [
    ("1.4", "Limiti lungo le rette", "Se $\\lim_{t\\to0}f(t,mt)=0$ per ogni $m\\in\\mathbb R$ e $\\lim_{t\\to0}f(0,t)=0$, allora $\\lim_{(x,y)\\to(0,0)}f(x,y)=0$.", False,
     "Le rette sono solo alcune delle curve che arrivano nell'origine.",
     ["**Controesempio.** $f=\\dfrac{x^2y}{x^4+y^2}$: sulla retta $y=mx$ vale $\\dfrac{mx^3}{x^4+m^2x^2}\\to0$, e sull'asse $y$ vale 0.",
      "**Una curva diversa.** Sulla parabola $y=x^2$: $f=\\dfrac{x^4}{2x^4}=\\frac12$. Il limite non esiste [[lim-dir]]."], None, None),
    ("1.4", "Restrizione a una curva", "Se $\\lim_{(x,y)\\to(0,0)}f(x,y)=3$, allora $\\lim_{t\\to0^+}f(t,\\sqrt t)=3$.", True,
     "È il teorema di restrizione: se il limite esiste, ogni curva che arriva nel punto dà lo stesso valore.",
     ["**La curva arriva nell'origine.** $(t,\\sqrt t)\\to(0,0)$ per $t\\to0^+$.",
      "**Restrizione.** Il limite di $f$ lungo la curva coincide con il limite di $f$ [[lim-restr]]."], None, None),
    ("1.4", "Limiti lungo gli assi", "Se $f(t,0)\\to1$ e $f(0,t)\\to1$ per $t\\to0$, allora $\\lim_{(x,y)\\to(0,0)}f(x,y)=1$.", False,
     "Due direzioni con lo stesso limite non provano nulla.",
     ["**Controesempio.** $f=1+\\dfrac{xy}{x^2+y^2}$: sugli assi vale 1, sulla bisettrice $y=x$ vale $\\frac32$ [[lim-restr]]."], None, None),
    ("1.6", "Stima radiale", "Se $|f(x,y)|\\le g\\big(\\sqrt{x^2+y^2}\\big)$ vicino all'origine e $g(\\rho)\\to0$ per $\\rho\\to0^+$, allora $f(x,y)\\to0$ per $(x,y)\\to(0,0)$.", True,
     "È il criterio delle coordinate polari: la maggiorazione dipende solo dalla distanza dall'origine.",
     ["**Uniforme in $\\theta$.** La stima vale per tutti i punti a distanza $\\rho$, in qualunque direzione [[polari]].",
      "**Confronto.** $|f|\\le g(\\rho)\\to0$ [[confronto]]."], None, None),
    ("1.6", "Polari senza uniformità", "Se per ogni $\\theta$ fissato $\\lim_{\\rho\\to0^+}f(\\rho\\cos\\theta,\\rho\\sin\\theta)=0$, allora $\\lim_{(x,y)\\to(0,0)}f(x,y)=0$.", False,
     "Fissare $\\theta$ vuol dire muoversi lungo una retta: è la stessa trappola dei limiti direzionali.",
     ["**Che cosa dice l'ipotesi.** Il limite vale 0 lungo ogni semiretta uscente dall'origine, e basta [[polari]].",
      "**Controesempio.** $f=\\dfrac{x^2y}{x^4+y^2}$ tende a 0 lungo ogni retta ma vale $\\frac12$ su $y=x^2$ [[lim-dir]]."], None, None),
    ("1.1", "Disuguaglianze di base", "Per ogni $(x,y)\\in\\mathbb R^2$ vale $|xy|\\le\\dfrac{x^2+y^2}{2}$.", True,
     "Viene dal quadrato di un binomio.",
     ["**Dimostrazione.** $0\\le(|x|-|y|)^2=x^2+y^2-2|xy|$, quindi $2|xy|\\le x^2+y^2$ [[norma]]."], None, None),
    ("1.1", "Disuguaglianze di base", "Per ogni $(x,y)\\in\\mathbb R^2$ vale $|x|+|y|\\le\\sqrt{x^2+y^2}$.", False,
     "Il verso giusto è l'opposto.",
     ["**Controesempio.** In $(1,1)$: $|x|+|y|=2>\\sqrt2$.",
      "**La disuguaglianza vera.** $\\sqrt{x^2+y^2}\\le|x|+|y|$, perché $(|x|+|y|)^2=x^2+y^2+2|xy|$ [[norma]]."], None, None),
    ("1.2", "Insiemi chiusi", "L'insieme $\\{(x,y):x^2+y^2<1,\\ y\\ge0\\}$ è chiuso.", False,
     "Un insieme chiuso contiene tutta la sua frontiera.",
     ["**Un punto di frontiera mancante.** $(0,1)$ è di frontiera: ogni palla attorno contiene punti con $x^2+y^2<1$ e punti con $x^2+y^2>1$. Ma $(0,1)$ non sta nell'insieme [[topologia]].",
      "**Nemmeno aperto.** $(0,0)$ sta nell'insieme ma ogni palla attorno contiene punti con $y<0$."], "l'insieme non è né aperto né chiuso.", None),
    ("1.2", "Insiemi compatti", "L'insieme $\\{(x,y):x^2\\le y\\le1\\}$ è compatto.", True,
     "Compatto vuol dire chiuso e limitato.",
     ["**Chiuso.** È definito da disuguaglianze deboli tra funzioni continue [[topologia]].",
      "**Limitato.** $0\\le x^2\\le y\\le1$, quindi $|x|\\le1$ e $0\\le y\\le1$: sta nel quadrato $[-1,1]\\times[0,1]$."], None, None),
    ("1.7", "Weierstrass", "Ogni funzione continua sul disco aperto $\\{x^2+y^2<1\\}$ ammette massimo assoluto.", False,
     "Weierstrass chiede un compatto; il disco aperto non è chiuso.",
     ["**Ipotesi mancante.** Il disco aperto non contiene la circonferenza, che è la sua frontiera: non è compatto [[weierstrass]].",
      "**Controesempio.** $f(x,y)=x$ si avvicina a 1 senza raggiungerlo: non ha massimo."], None, None),
    ("1.7", "Continuità di una funzione a tratti", "La funzione $f(x,y)=\\dfrac{\\sin(xy)}{xy}$ per $xy\\ne0$, con $f=1$ sugli assi, è continua in $(0,0)$.", True,
     "Si controlla $|f-1|$ vicino all'origine, sia fuori sia sugli assi.",
     ["**Fuori dagli assi.** Con $u=xy$: $\\left|\\frac{\\sin u}{u}-1\\right|\\le\\frac{u^2}{6}$, quindi $|f-1|\\le\\frac{x^2y^2}{6}\\to0$ [[equiv]].",
      "**Sugli assi.** $f=1$. In tutti i punti vicini $|f-1|$ è piccolo: $f$ è continua [[continuita]]."], None, None),
    ("1.5", "Confronto dei gradi", "Il limite $\\displaystyle\\lim_{(x,y)\\to(0,0)}\\frac{x^3+y^3}{x^2+y^2}$ non esiste perché numeratore e denominatore hanno gradi diversi.", False,
     "Grado maggiore al numeratore vuol dire limite 0, non limite inesistente.",
     ["**Polari.** $f=\\rho(\\cos^3\\theta+\\sin^3\\theta)$, con $|f|\\le2\\rho\\to0$ [[polari]].",
      "**Conclusione.** Il limite esiste e vale 0 [[gradi]]."], None, None),
    ("1.7", "Continuità di una funzione a tratti", "La funzione $f(x,y)=\\dfrac{x^2-y^2}{x^2+y^2}$, $f(0,0)=0$, è continua in $(0,0)$.", False,
     "Numeratore e denominatore hanno lo stesso grado: si controllano due direzioni.",
     ["**Sugli assi.** $f(x,0)=1$ e $f(0,y)=-1$: due restrizioni con limiti diversi, il limite non esiste [[lim-restr]].",
      "**Conclusione.** Senza limite non c'è continuità [[continuita]]."], None, None),
    ("1.7", "Continuità della composta", "Se $f$ è continua in $(0,0)$, allora $t\\mapsto f(t,t^2)$ è continua in $t=0$.", True,
     "Composizione di funzioni continue.",
     ["**Composizione.** $t\\mapsto(t,t^2)$ è continua e vale $(0,0)$ in $t=0$; $f$ è continua lì: la composta è continua [[continuita]]."], None, None),
]


def exercises():
    return weighted() + taylor() + polar() + bank("g01v", 1, VF)
