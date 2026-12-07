"""Chapter 10: numerical series, power series, Taylor series."""
import random

import sympy as sp

from common import KEEP, bank, mc, mc_fixed, tex, vf, x

CH = 10
n = sp.Symbol("n", integer=True, positive=True)


def iv(a, b, lc, rc):
    """Interval in TeX: lc/rc are True for closed ends."""
    if a == -sp.oo and b == sp.oo:
        return "$\\mathbb R$"
    return f"${'[' if lc else '('}{tex(a)},{tex(b)}{']' if rc else ')'}$"


def asc(p):
    """Polynomial in x in TeX, ascending powers."""
    p = sp.Poly(sp.expand(p), x)
    out = ""
    for (d,), c in sorted(p.terms()):
        if c == 0:
            continue
        mon = "" if d == 0 else ("x" if d == 1 else f"x^{{{d}}}")
        ct = tex(abs(c)) if (abs(c) != 1 or d == 0) else ""
        sign = "-" if c < 0 else ("+" if out else "")
        out += f"{sign}{ct}{mon}"
    return out


# ---------------------------------------------------------------- convergence set of a power series
def power_sets():
    # (coefficient c_n without the (x-x0)^n factor, written as a function of k), behaviour at the right and left endpoint
    fams = [
        (lambda k: 1 / (n * k**n), "\\frac{1}{n\\,%s^n}", False, True,
         "Per $x=x_0+R$ è la serie armonica: diverge. Per $x=x_0-R$ è $\\sum\\frac{(-1)^n}{n}$: converge per Leibniz [[leibniz]]."),
        (lambda k: 1 / (n**2 * k**n), "\\frac{1}{n^2\\,%s^n}", True, True,
         "In entrambi gli estremi la serie dei moduli è $\\sum\\frac1{n^2}$, convergente: converge assolutamente [[assoluta]]."),
        (lambda k: 1 / (sp.sqrt(n) * k**n), "\\frac{1}{\\sqrt n\\,%s^n}", False, True,
         "Per $x=x_0+R$: $\\sum\\frac1{\\sqrt n}$ diverge. Per $x=x_0-R$: $\\sum\\frac{(-1)^n}{\\sqrt n}$ converge per Leibniz [[leibniz]]."),
        (lambda k: n / k**n, "\\frac{n}{%s^n}", False, False,
         "Negli estremi il termine generale ha modulo $n\\not\\to0$: diverge in entrambi [[serie-cond]]."),
        (lambda k: (-1)**n / (n * k**n), "\\frac{(-1)^n}{n\\,%s^n}", True, False,
         "Per $x=x_0+R$: $\\sum\\frac{(-1)^n}{n}$ converge (Leibniz). Per $x=x_0-R$: $\\sum\\frac1n$ diverge [[leibniz]]."),
        (lambda k: 1 / (sp.sqrt(n) * (n + 1) * k**n), "\\frac{1}{\\sqrt n\\,(n+1)\\,%s^n}", True, True,
         "Negli estremi i moduli si comportano come $\\frac{1}{n^{3/2}}$: convergenza assoluta [[confronto-serie]]."),
    ]
    specs = [(0, 2, 0), (1, 1, 1), (3, 3, 2), (0, 4, 3), (2, 1, 4), (-1, 2, 5), (2, 2, 0), (0, 3, 1), (4, 1, 2), (1, 2, 4)]
    out = []
    rng = random.Random(1001)
    for i, (x0, k, fi) in enumerate(specs, 1):
        cf, ctex, rc, lc, why = fams[fi]
        c = cf(k)
        # radius via the root/ratio test
        R = sp.limit(sp.Abs(c / c.subs(n, n + 1)), n, sp.oo)
        assert R == k, (c, R)
        a, b = x0 - k, x0 + k
        right = iv(a, b, lc, rc)
        cands = [iv(a, b, not lc, rc), iv(a, b, lc, not rc), iv(a, b, not lc, not rc), iv(x0 - 1 / sp.Integer(k), x0 + 1 / sp.Integer(k), lc, rc) if k != 1 else iv(x0 - 2, x0 + 2, lc, rc)]
        kt = str(k) if k != 1 else ""
        cft = (ctex % k) if k != 1 else ctex.replace("\\,%s^n", "").replace("%s^n", "1")
        xt = "x" if x0 == 0 else f"(x{'-' if x0 > 0 else '+'}{abs(x0)})"
        Q = f"L'insieme di convergenza della serie di potenze $\\displaystyle\\sum_{{n\\ge1}}{cft}\\,{xt}^n$ è"
        steps = [f"**Raggio.** Con il criterio del rapporto (o della radice) sui coefficienti: $R=\\lim\\left|\\frac{{a_n}}{{a_{{n+1}}}}\\right|={k}$ [[raggio]].",
                 f"**Intervallo aperto.** Convergenza assoluta per $|{xt[1:-1] if x0 else 'x'}|<{k}$, cioè $x\\in({tex(a)},{tex(b)})$.",
                 f"**Estremi.** {why.replace('x=x_0+R', f'x={tex(b)}').replace('x=x_0-R', f'x={tex(a)}')[:-1]} [[estremi-serie]].",
                 f"**Insieme.** {right}."]
        out.append(mc(rng, f"g10i{i:02d}", CH, "10.4", "Insieme di convergenza di una serie di potenze", Q, right, cands,
                      "Prima il raggio con rapporto o radice, poi i due estremi uno alla volta: lì i criteri del raggio non dicono nulla.",
                      steps, f"l'insieme è {right}", "Decidere gli estremi «a occhio»: vanno sostituiti e studiati come serie numeriche.", fmt=KEEP))
    return out


def radii():
    specs = [((n**2 + 3**n) / (2**n + n**4), 3, "\\frac{n^2+3^n}{2^n+n^4}"), ((n**2 + 4**n) / (5**n + n**3), 2, "\\frac{n^2+4^n}{5^n+n^3}"),
             ((n + 1) / 5**n, 1, "\\frac{n+1}{5^n}"), (sp.factorial(n) / n**n, 1, "\\frac{n!}{n^n}"), ((2**n + 3**n) / n, 1, "\\frac{2^n+3^n}{n}")]
    out = []
    rng = random.Random(1002)
    for i, (c, k, ct) in enumerate(specs, 1):
        R = sp.limit(sp.Abs(c / c.subs(n, n + 1)), n, sp.oo)
        R = sp.simplify(R / k**sp.Integer(1)) * k if k != 1 else R
        Rk = sp.simplify(R * k)  # series in (x/k)^n has radius R*k
        xt = f"\\left(\\frac{{x}}{{{k}}}\\right)^n" if k != 1 else "x^n"
        Q = f"Il raggio di convergenza della serie $\\displaystyle\\sum_{{n\\ge1}}{ct}\\,{xt}$ è"
        steps = [f"**Coefficienti.** $a_n={ct}$" + (f", e in più la variabile è $\\frac{{x}}{{{k}}}$" if k != 1 else "") + ".",
                 f"**Rapporto.** $\\lim\\left|\\frac{{a_n}}{{a_{{n+1}}}}\\right|={tex(R)}$: conta solo il termine che domina numeratore e denominatore [[rapporto-radice]] [[raggio]].",
                 (f"**Scala.** In $\\frac{{x}}{{{k}}}$ il raggio è ${tex(R)}$, quindi in $x$ è ${tex(R)}\\cdot{k}={tex(Rk)}$." if k != 1 else f"**Raggio.** $R={tex(R)}$.")]
        wrong = [1 / Rk, Rk * 2, R if k != 1 else Rk + 1, sp.Integer(1) if Rk != 1 else 2, sp.E, 3 * Rk]
        out.append(mc(rng, f"g10r{i:02d}", CH, "10.4", "Raggio di convergenza", Q, Rk, wrong,
                      "Con somme di potenze ed esponenziali vince l'esponenziale con la base più grande.",
                      steps, f"$R={tex(Rk)}$", "Prendere il reciproco: il raggio è $\\lim|a_n/a_{n+1}|$, non $\\lim|a_{n+1}/a_n|$."))
    return out


# ---------------------------------------------------------------- series of functions reducible to a geometric series
def geometric():
    specs = [
        ("\\frac{2^k}{(x-1)^k}", None, "(-\\infty,-1)\\cup(3,+\\infty)",
         ["(-1,3)", "(-\\infty,-1]\\cup[3,+\\infty)", "(3,+\\infty)"], "\\left|\\frac{2}{x-1}\\right|<1\\iff|x-1|>2"),
        ("\\frac{1}{3^k}\\left|\\frac{x+1}{x}\\right|^k", None, "(-\\infty,-\\frac14)\\cup(\\frac12,+\\infty)",
         ["(-\\frac14,\\frac12)", "(-\\infty,-\\frac14]\\cup[\\frac12,+\\infty)", "(\\frac12,+\\infty)"], "\\left|\\frac{x+1}{x}\\right|<3\\iff(x+1)^2<9x^2\\iff8x^2-2x-1>0\\iff(4x+1)(2x-1)>0"),
        ("\\left(\\frac{x+1}{2}\\right)^k", None, "(-3,1)", ["[-3,1]", "(-1,1)", "(-3,1]"], "\\left|\\frac{x+1}{2}\\right|<1"),
        ("e^{kx}", None, "(-\\infty,0)", ["(0,+\\infty)", "\\mathbb R", "(-\\infty,0]"], "e^x<1"),
        ("(\\ln x)^k", None, "(\\frac1e,e)", ["(0,e)", "[\\frac1e,e]", "(1,e)"], "|\\ln x|<1"),
    ]
    out = []
    rng = random.Random(1003)
    for i, (term, _, right, wrong, cond) in enumerate(specs, 1):
        Q = f"L'insieme di convergenza della serie di funzioni $\\displaystyle\\sum_{{k\\ge1}}{term}$ è"
        steps = ["**Riconosci la geometrica.** Il termine è $q(x)^k$: la serie converge se e solo se $|q(x)|<1$ [[serie-note]].",
                 f"**Disequazione.** ${cond}$.",
                 f"**Insieme.** ${right}$; dove $|q|=1$ il termine non tende a zero e la serie non converge [[serie-cond]]."]
        out.append(mc(rng, f"g10g{i:02d}", CH, "10.1", "Serie geometrica di funzioni", Q, f"${right}$", [f"${w}$" for w in wrong],
                      "Una potenza $k$-esima di qualcosa: serie geometrica di ragione $q(x)$.", steps, f"l'insieme è ${right}$",
                      "Includere i punti con $|q(x)|=1$: lì la geometrica non converge mai.", fmt=KEEP))
    # verify the set of spec 2 symbolically: |x/(x-1)| < 2
    xr = sp.Symbol("x", real=True)
    sol = sp.solve_univariate_inequality(sp.Abs((xr + 1) / xr) < 3, xr, relational=False)
    assert sol == sp.Union(sp.Interval.open(-sp.oo, -sp.Rational(1, 4)), sp.Interval.open(sp.Rational(1, 2), sp.oo)), sol
    sol = sp.solve_univariate_inequality(sp.Abs(2 / (xr - 1)) < 1, xr, relational=False)
    assert sol == sp.Union(sp.Interval.open(-sp.oo, -1), sp.Interval.open(3, sp.oo)), sol
    return out


# ---------------------------------------------------------------- numerical series: classify
CLS = ["converge assolutamente", "converge, ma non assolutamente", "diverge"]


def numeric():
    specs = [
        ("\\frac{n^2}{2^n}", 1, "**Rapporto.** $\\frac{a_{n+1}}{a_n}=\\frac{(n+1)^2}{2n^2}\\to\\frac12<1$ [[rapporto-radice]].", (n**2 / 2**n)),
        ("\\sin\\frac1n", 3, "**Confronto asintotico.** $\\sin\\frac1n\\sim\\frac1n$ e $\\sum\\frac1n$ diverge [[confronto-serie]].", sp.sin(1 / n)),
        ("1-\\cos\\frac1n", 1, "**Confronto asintotico.** $1-\\cos\\frac1n\\sim\\frac{1}{2n^2}$, termine di una serie convergente [[confronto-serie]] [[equiv]].", None),
        ("\\frac{(-1)^n}{\\sqrt n}", 2, "**Leibniz.** $\\frac1{\\sqrt n}$ decresce a $0$: converge. **Moduli.** $\\sum\\frac1{\\sqrt n}$ diverge [[leibniz]] [[assoluta]].", (-1)**n / sp.sqrt(n)),
        ("\\frac{n!}{n^n}", 1, "**Rapporto.** $\\frac{a_{n+1}}{a_n}=\\left(\\frac{n}{n+1}\\right)^n\\to\\frac1e<1$ [[rapporto-radice]].", sp.factorial(n) / n**n),
        ("\\frac{(-1)^n n}{n+1}", 4, "**Condizione necessaria.** $|a_n|\\to1\\ne0$: non converge. Le somme parziali oscillano senza tendere a $\\pm\\infty$: la serie è irregolare [[serie-cond]].", None),
        ("\\frac{1}{n\\ln n}\\ (n\\ge2)", 3, "**Confronto con un integrale.** $\\int_2^\\infty\\frac{dx}{x\\ln x}=[\\ln\\ln x]_2^\\infty=+\\infty$: diverge [[serie-note]].", None),
        ("\\frac{(-1)^n}{n^2+1}", 1, "**Moduli.** $\\frac{1}{n^2+1}\\le\\frac1{n^2}$: converge assolutamente [[assoluta]] [[confronto-serie]].", (-1)**n / (n**2 + 1)),
        ("\\left(\\frac{n}{n+1}\\right)^{n^2}", 1, "**Radice.** $\\sqrt[n]{a_n}=\\left(\\frac{n}{n+1}\\right)^n\\to\\frac1e<1$ [[rapporto-radice]].", None),
        ("\\frac{(-1)^n}{\\ln(n+1)}", 2, "**Leibniz.** $\\frac{1}{\\ln(n+1)}$ decresce a $0$: converge. **Moduli.** $\\frac1{\\ln(n+1)}\\ge\\frac1n$ definitivamente: diverge [[leibniz]] [[confronto-serie]].", None),
        ("\\frac{2^n}{n^3}", 3, "**Condizione necessaria.** $\\frac{2^n}{n^3}\\to+\\infty$: diverge (a $+\\infty$, termini positivi) [[serie-cond]].", 2**n / n**3),
        ("\\frac{\\cos n}{n^2}", 1, "**Moduli.** $\\frac{|\\cos n|}{n^2}\\le\\frac{1}{n^2}$: converge assolutamente [[assoluta]].", None),
        ("\\frac{(-1)^n}{n\\ln(n^2+3)}", 2, "**Moduli.** $\\ln(n^2+3)\\sim2\\ln n$, quindi $|a_n|\\sim\\frac{1}{2n\\ln n}$, che diverge (come $\\int\\frac{dx}{x\\ln x}$). **Leibniz.** $n\\ln(n^2+3)$ cresce a $+\\infty$, quindi $|a_n|$ decresce a $0$: converge [[confronto-serie]] [[leibniz]].", None),
        ("\\left(1+\\frac1n\\right)^{n}", 3, "**Condizione necessaria.** $a_n\\to e\\ne0$: diverge a $+\\infty$ (termini positivi) [[serie-cond]].", None),
    ]
    out = []
    for i, (term, a, why, expr) in enumerate(specs, 1):
        if expr is not None:
            try:
                conv = sp.Sum(expr, (n, 1, sp.oo)).is_convergent()
                if conv in (True, False):
                    assert conv == (a in (1, 2)), (term, conv)
                if a in (1, 2):
                    ab = sp.Sum(sp.Abs(expr), (n, 1, sp.oo)).is_convergent()
                    if ab in (True, False):
                        assert ab == (a == 1), (term, ab)
            except (NotImplementedError, TypeError):
                pass
        Q = f"La serie $\\displaystyle\\sum_{{n\\ge1}}{term}$"
        res = {1: "converge assolutamente", 2: "converge ma non assolutamente", 3: "diverge", 4: "è irregolare: non converge e non diverge"}[a]
        out.append(mc_fixed(f"g10n{i:02d}", CH, "10.2" if "(-1)" not in term else "10.3", "Carattere di una serie", Q, CLS, a,
                            "Prima la condizione necessaria $a_n\\to0$; poi, per termini positivi, confronto, rapporto o radice; per segni alterni, Leibniz e convergenza assoluta.",
                            [why], f"la serie {res}", "Confondere convergenza e convergenza assoluta: per i segni alterni vanno studiate entrambe."))
    return out


def alpha_vf():
    specs = [
        ("\\frac{(-1)^n}{n^{\\alpha+2}}", "converge se e solo se $\\alpha>-2$", True, "Leibniz se $\\alpha+2>0$; se $\\alpha\\le-2$ il termine non tende a $0$."),
        ("\\frac{(-1)^n}{n^{3-\\alpha}}", "converge per ogni $\\alpha\\in(0,4)$", False, "Per $\\alpha\\in[3,4)$ l'esponente $3-\\alpha$ è $\\le0$ e il termine non tende a $0$: ad esempio $\\alpha=\\frac72$."),
        ("\\frac{1}{n^{\\alpha+1}}", "converge se e solo se $\\alpha>-1$", False, "Serve $\\alpha+1>1$, cioè $\\alpha>0$: per $\\alpha\\in(-1,0]$ diverge."),
        ("\\frac{(-1)^n}{n^{\\alpha}}", "converge assolutamente se e solo se $\\alpha>0$", False, "Assolutamente serve $\\alpha>1$; per $0<\\alpha\\le1$ la convergenza è solo semplice."),
    ]
    out = []
    for i, (term, claim, ans, why) in enumerate(specs, 1):
        Q = f"Sia $\\alpha\\in\\mathbb R$. La serie $\\displaystyle\\sum_{{n\\ge1}}{term}$ {claim}."
        out.append(vf(f"g10a{i:02d}", CH, "10.3", "Serie con un parametro", Q, ans,
                      "Si riconduce a una serie armonica generalizzata $\\sum\\frac{1}{n^p}$ (converge se e solo se $p>1$) o al criterio di Leibniz.",
                      [f"**Analisi.** {why[:-1]} [[serie-note]] [[leibniz]]."], None, "Dimenticare che per i segni alterni basta esponente positivo, per la convergenza assoluta serve maggiore di 1."))
    return out


# ---------------------------------------------------------------- Taylor coefficients
def taylor_coef():
    specs = [(sp.exp(2 * x), 5, "Da $e^t=\\sum\\frac{t^n}{n!}$ con $t=2x$"),
             (x**2 * sp.exp(x), 4, "Lo sviluppo di $e^x$ moltiplicato per $x^2$"),
             (sp.sin(x**2), 6, "Da $\\sin t=t-\\frac{t^3}{6}+\\dots$ con $t=x^2$"),
             (1 / (1 - 3 * x), 3, "Geometrica $\\frac1{1-t}=\\sum t^n$ con $t=3x$"),
             (sp.log(1 + x**2), 4, "Da $\\ln(1+t)=t-\\frac{t^2}{2}+\\dots$ con $t=x^2$"),
             (x * sp.cos(x), 5, "Lo sviluppo di $\\cos x$ moltiplicato per $x$"),
             (sp.atan(x), 3, "Da $\\arctan x=x-\\frac{x^3}{3}+\\frac{x^5}{5}-\\dots$"),
             (sp.exp(-x**2), 4, "Da $e^t=\\sum\\frac{t^n}{n!}$ con $t=-x^2$")]
    out = []
    rng = random.Random(1005)
    for i, (f, k, how) in enumerate(specs, 1):
        ser = sp.series(f, x, 0, k + 1).removeO()
        ck = ser.coeff(x, k)
        val = sp.factorial(k) * ck
        assert sp.simplify(sp.diff(f, x, k).subs(x, 0) - val) == 0
        wrong = [ck, -val, val * k, val / k if val else 1, sp.factorial(k), val + 1]
        Q = f"Sia $f(x)={tex(f)}$. Allora $f^{{({k})}}(0)$ vale"
        steps = [f"**Taylor.** $f(x)=\\sum\\frac{{f^{{(n)}}(0)}}{{n!}}x^n$: quindi $f^{{({k})}}(0)={k}!\\cdot[\\text{{coefficiente di }}x^{k}]$ [[taylor]].",
                 f"**Sviluppo noto.** {how}: $f(x)={asc(ser)}+\\dots$ [[sviluppi]].",
                 f"**Coefficiente.** Di $x^{k}$: ${tex(ck)}$; per ${k}!={sp.factorial(k)}$ dà ${tex(val)}$."]
        out.append(mc(rng, f"g10t{i:02d}", CH, "10.5", "Derivata da uno sviluppo", Q, val, wrong,
                      "Non si deriva $k$ volte: si legge il coefficiente dallo sviluppo noto e lo si moltiplica per $k!$.",
                      steps, f"$f^{{({k})}}(0)={tex(val)}$", "Dimenticare il fattore $k!$: il coefficiente è $\\frac{f^{(k)}(0)}{k!}$."))
    return out


def sums():
    k_ = sp.Symbol("k", integer=True, nonnegative=True)
    specs = [
        ("\\sum_{n\\ge0}\\frac{2^n}{n!}", sp.exp(2), "Esponenziale: $\\sum\\frac{t^n}{n!}=e^t$ con $t=2$."),
        ("\\sum_{n\\ge1}\\frac{1}{n\\,2^n}", sp.log(2), "Da $-\\ln(1-t)=\\sum_{n\\ge1}\\frac{t^n}{n}$ con $t=\\frac12$: $-\\ln\\frac12=\\ln2$."),
        ("\\sum_{n\\ge0}\\frac{(-1)^n}{2n+1}", sp.pi / 4, "Da $\\arctan t=\\sum\\frac{(-1)^nt^{2n+1}}{2n+1}$ in $t=1$ (vale anche all'estremo, per Abel): $\\arctan1=\\frac\\pi4$."),
        ("\\sum_{n\\ge0}\\left(-\\frac13\\right)^n", sp.Rational(3, 4), "Geometrica di ragione $-\\frac13$: $\\frac{1}{1+\\frac13}=\\frac34$."),
        ("\\sum_{n\\ge1}\\frac{n}{2^n}", sp.Integer(2), "Derivando la geometrica: $\\sum nt^n=\\frac{t}{(1-t)^2}$, in $t=\\frac12$ vale $2$."),
        ("\\sum_{n\\ge0}\\frac{(-1)^n}{n!}", sp.exp(-1), "Esponenziale in $t=-1$: $e^{-1}$."),
        ("\\sum_{n\\ge0}\\frac{(-1)^n\\pi^{2n}}{(2n)!}", sp.Integer(-1), "Coseno: $\\sum\\frac{(-1)^nt^{2n}}{(2n)!}=\\cos t$ in $t=\\pi$."),
    ]
    out = []
    rng = random.Random(1006)
    for i, (st, val, why) in enumerate(specs, 1):
        wrong = [val + 1, 2 * val, -val, sp.E, sp.log(3), sp.Rational(3, 2), sp.pi / 2]
        Q = f"La somma della serie $\\displaystyle{st}$ è"
        out.append(mc(rng, f"g10s{i:02d}", CH, "10.5", "Somma di una serie", Q, val, wrong,
                      "Si riconosce lo sviluppo di una funzione nota valutato in un punto.",
                      [f"**Riconosci lo sviluppo.** {why[:-1]} [[sviluppi]] [[serie-note]]."], f"la somma è ${tex(val)}$",
                      "Sbagliare il punto in cui valutare (ad esempio $t=2$ invece di $t=\\frac12$)."))
    return out


BANK = [
    ("10.1", "Condizione necessaria", "Se $a_n\\to0$, allora $\\sum a_n$ converge.", False,
     "$a_n\\to0$ è necessaria, non sufficiente.", ["**Controesempio.** $\\sum\\frac1n$ diverge pur avendo $\\frac1n\\to0$ [[serie-cond]]."], None, None),
    ("10.2", "Confronto asintotico", "Siano $a_n,b_n>0$. Se $\\frac{a_n}{b_n}\\to3$ e $\\sum b_n$ converge, allora $\\sum a_n$ converge.", True,
     "Rapporto con limite finito e positivo: le due serie hanno lo stesso carattere.",
     ["**Confronto asintotico.** Definitivamente $a_n\\le4b_n$, e $\\sum4b_n$ converge [[confronto-serie]]."], None, None),
    ("10.2", "Confronto nel verso sbagliato", "Siano $0\\le a_n\\le b_n$. Se $\\sum a_n$ converge, allora $\\sum b_n$ converge.", False,
     "Il confronto porta la convergenza dalla serie grande alla piccola, non viceversa.",
     ["**Controesempio.** $a_n=\\frac1{n^2}\\le b_n=\\frac1n$: la prima converge, la seconda diverge [[confronto-serie]]."], None, None),
    ("10.4", "Convergenza in un punto", "Se $\\sum a_nx^n$ converge in $x=-2$, allora converge assolutamente in $x=\\frac32$.", True,
     "Il raggio è almeno $2$; dentro il raggio la convergenza è assoluta.",
     ["**Lemma di Abel.** Converge a distanza $2$ dal centro, quindi $R\\ge2$ [[abel]].", "**Punto.** $\\left|\\frac32\\right|<2\\le R$: convergenza assoluta."], None, None),
    ("10.4", "Il punto simmetrico", "Se $\\sum a_nx^n$ converge in $x=2$, allora converge anche in $x=-2$.", False,
     "Il punto simmetrico sta sul bordo dell'intervallo, dove non si sa nulla.",
     ["**Controesempio.** $\\sum\\frac{(-1)^nx^n}{n\\,2^n}$: in $x=2$ è $\\sum\\frac{(-1)^n}{n}$ (converge), in $x=-2$ è $\\sum\\frac1n$ (diverge) [[estremi-serie]]."], None, None),
    ("10.4", "Dentro il raggio", "Se il raggio di convergenza di $\\sum a_nx^n$ è $R=2$, allora $\\sum a_n$ converge assolutamente.", True,
     "$\\sum a_n$ è la serie valutata in $x=1$, strettamente dentro l'intervallo.",
     ["**Raggio.** Per $|x|<R$ la convergenza è assoluta [[raggio]].", "**Punto.** $x=1$ e $|1|<2$: converge assolutamente."], None, None),
    ("10.4", "Distanze dal centro", "Se $\\sum a_n(x+2)^n$ converge in $x=4$, allora converge assolutamente in $x=-7$.", True,
     "Converge in un punto a distanza $6$ dal centro $-2$: $R\\ge6$; e $x=-7$ dista $5<6$.",
     ["**Raggio.** $|4-(-2)|=6$, quindi $R\\ge6$ [[abel]].", "**Punto.** $|-7-(-2)|=5<6\\le R$: convergenza assoluta."], None, None),
    ("10.4", "Fuori dal raggio garantito", "Se $\\sum_{k\\ge1}a_k(x-1)^k$ converge per $x=0$, allora $\\sum_{k\\ge1}a_k\\,2^k$ converge.", False,
     "$\\sum a_k2^k$ è la serie valutata in $x=3$, a distanza $2$ dal centro: oltre il raggio garantito.",
     ["**Raggio.** Converge in $x=0$, a distanza $1$: si sa solo che $R\\ge1$ [[abel]].",
      "**Controesempio.** $a_k=\\frac{1}{k^2}$: in $x=0$ dà $\\sum\\frac{(-1)^k}{k^2}$, convergente; in $x=3$ il termine $\\frac{2^k}{k^2}\\to+\\infty$ e la serie diverge [[serie-cond]]."], None, None),
    ("10.3", "Assoluta implica semplice", "Se $\\sum|a_n|$ converge, allora $\\sum a_n$ converge.", True,
     "È il criterio della convergenza assoluta.", ["**Teorema.** La convergenza assoluta implica la convergenza [[assoluta]]."], None, None),
    ("10.5", "Taylor e derivabilità", "Se $f\\in C^\\infty(\\mathbb R)$, la sua serie di Taylor in $0$ converge a $f(x)$ per ogni $x$.", False,
     "Una funzione liscia può non coincidere con la sua serie di Taylor.",
     ["**Controesempio classico.** $f(x)=e^{-1/x^2}$ (con $f(0)=0$) ha tutte le derivate nulle in $0$: la serie di Taylor è $0$, ma $f\\ne0$ per $x\\ne0$ [[taylor]]."], None, None),
]



# ---------------------------------------------------------------- power series in a composite variable t = u(x)
def composite():
    xr = sp.Symbol("x", real=True)
    specs = [  # term in t, set in t (Interval), u(x), TeX of u, displayed series
        ("\\frac{(3x+2)^n}{n}", sp.Interval.Ropen(-1, 1), 3 * xr + 2, "3x+2", "Per $t=1$ armonica, per $t=-1$ Leibniz"),
        ("\\frac{(x^2+2x)^n}{n\\,3^n}", sp.Interval.Ropen(-3, 3), xr ** 2 + 2 * xr, "x^2+2x", "Per $t=3$ armonica, per $t=-3$ Leibniz"),
        ("\\frac{1}{n^2(x-3)^n}", sp.Interval(-1, 1), 1 / (xr - 3), "\\frac{1}{x-3}", "Per $|t|=1$ la serie dei moduli è $\\sum\\frac1{n^2}$"),
        ("\\frac{(1-x^2)^n}{n\\,2^n}", sp.Interval.Ropen(-2, 2), 1 - xr ** 2, "1-x^2", "Per $t=2$ armonica, per $t=-2$ Leibniz"),
        ("n\\,(2x-1)^n", sp.Interval.open(-1, 1), 2 * xr - 1, "2x-1", "Per $|t|=1$ il termine non tende a $0$"),
        ("\\frac{(\\ln x)^n}{n^2}", sp.Interval(-1, 1), sp.log(xr), "\\ln x", "Per $|t|=1$ la serie dei moduli è $\\sum\\frac1{n^2}$"),
        ("\\frac{(x^2-x)^n}{\\sqrt n\\,2^n}", sp.Interval.Ropen(-2, 2), xr ** 2 - xr, "x^2-x", "Per $t=2$ è $\\sum\\frac1{\\sqrt n}$, che diverge; per $t=-2$ Leibniz"),
    ]
    dom = {5: sp.Interval.open(0, sp.oo)}
    out = []
    rng = random.Random(1007)
    for i, (term, T, u, ut, ends) in enumerate(specs, 1):
        base = dom.get(i - 1, sp.S.Reals)
        X = (sp.solveset(u > T.start if T.left_open else u >= T.start, xr, base)
             & sp.solveset(u < T.end if T.right_open else u <= T.end, xr, base))
        X = sp.simplify(X)
        def show(S):
            if isinstance(S, sp.Union):
                return "$" + "\\cup".join(show(a)[1:-1] for a in S.args) + "$"
            if S == sp.S.Reals:
                return "$\\mathbb R$"
            return f"${'(' if S.left_open else '['}{tex(S.start)},{tex(S.end)}{')' if S.right_open else ']'}$".replace("\\infty]", "\\infty)").replace("[-\\infty", "(-\\infty").replace(",\\infty", ",+\\infty")
        right = show(X)
        # distractors: flip an end, forget the substitution, take the image instead of the preimage
        alt = []
        for S in (sp.Interval(X.start, X.end) if isinstance(X, sp.Interval) else None,
                  sp.Interval.open(X.start, X.end) if isinstance(X, sp.Interval) else None, T,
                  sp.Interval(T.start, T.end), sp.Interval.open(T.start, T.end)):
            if S is not None and S != X:
                alt.append(show(S))
        if isinstance(X, sp.Union):
            a0, a1 = X.args
            alt += [show(sp.Union(sp.Interval.open(a0.start, a0.end), sp.Interval.open(a1.start, a1.end))),
                    show(sp.Interval(a0.end, a1.start))]
        Rt = T.end if T.end == -T.start else None
        Q = f"L'insieme di convergenza della serie $\\displaystyle\\sum_{{n\\ge1}}{term}$ è"
        steps = [f"**Cambio di variabile.** Con $t={ut}$ la serie diventa una serie di potenze in $t$ centrata in $0$.",
                 f"**Raggio in $t$.** Con rapporto o radice: $R={tex(Rt)}$ [[raggio]].",
                 f"**Estremi in $t$.** {ends}: in $t$ l'insieme è ${'(' if T.left_open else '['}{tex(T.start)},{tex(T.end)}{')' if T.right_open else ']'}$ [[estremi-serie]].",
                 f"**Ritorno a $x$.** Si risolve ${tex(T.start)}{'<' if T.left_open else '\\le '}{ut}{'<' if T.right_open else '\\le '}{tex(T.end)}$" + (" (con $x>0$ per il logaritmo)" if i == 6 else "") + f": l'insieme è {right}."]
        if i in (2, 4, 7):
            mn = sp.minimum(u, xr, base) if i != 4 else None
            mx = sp.maximum(u, xr, base) if i == 4 else None
            steps.insert(3, f"**Valori assunti.** ${ut}$ " + (f"non scende sotto ${tex(mn)}$" if mn is not None else f"non supera ${tex(mx)}$")
                         + ": uno dei due estremi in $t$ non viene mai raggiunto e conta solo l'altro.")
        out.append(mc(rng, f"g10c{i:02d}", CH, "10.4", "Serie di potenze in una variabile composta", Q, right, alt,
                      "Si pone $t$ uguale alla quantità elevata alla $n$, si trova l'insieme in $t$ e poi si torna a $x$ risolvendo le disuguaglianze.",
                      steps, f"l'insieme è {right}", "Fermarsi all'insieme in $t$ dimenticando di tornare alla variabile $x$.", fmt=KEEP))
    return out


BANK2 = [
    ("10.2", "Logaritmo al quadrato", "La serie $\\displaystyle\\sum_{n\\ge2}\\frac{1}{n(\\ln n)^2}$ converge.", True,
     "Termini positivi e decrescenti: si confronta con l'integrale improprio.",
     ["**Confronto con un integrale.** $\\int_2^{+\\infty}\\frac{dx}{x(\\ln x)^2}=\\left[-\\frac1{\\ln x}\\right]_2^{+\\infty}=\\frac1{\\ln2}<+\\infty$: converge [[confronto-serie]]."], None,
     "Confondere con $\\sum\\frac1{n\\ln n}$, che invece diverge."),
    ("10.2", "Logaritmo alla prima", "La serie $\\displaystyle\\sum_{n\\ge2}\\frac{1}{n\\ln n}$ converge, perché $\\frac{1}{n\\ln n}\\le\\frac1n$ e il termine tende a $0$ più in fretta di $\\frac1n$.", False,
     "Stare sotto una serie divergente non dice nulla.",
     ["**Confronto con un integrale.** $\\int_2^{+\\infty}\\frac{dx}{x\\ln x}=[\\ln\\ln x]_2^{+\\infty}=+\\infty$: diverge [[confronto-serie]]."], None,
     "Usare il confronto nel verso sbagliato."),
    ("10.2", "Esponente del logaritmo", "Per ogni $p>1$ la serie $\\displaystyle\\sum_{n\\ge2}\\frac{1}{n(\\ln n)^p}$ converge.", True,
     "Con la sostituzione $u=\\ln x$ l'integrale diventa $\\int\\frac{du}{u^p}$.",
     ["**Confronto con un integrale.** $\\int_2^{+\\infty}\\frac{dx}{x(\\ln x)^p}=\\int_{\\ln2}^{+\\infty}\\frac{du}{u^p}<+\\infty$ per $p>1$ [[confronto-serie]]."], None, None),
    ("10.1", "Geometrica in 2 sin x", "La serie $\\displaystyle\\sum_{n\\ge0}(2\\sin x)^n$ converge per ogni $x\\in\\left(-\\frac\\pi6,\\frac\\pi6\\right)$.", True,
     "È una geometrica di ragione $2\\sin x$.",
     ["**Condizione.** Converge se e solo se $|2\\sin x|<1$, cioè $|\\sin x|<\\frac12$ [[serie-note]].", "**Intervallo.** Per $|x|<\\frac\\pi6$ si ha $|\\sin x|<\\frac12$: converge."], None, None),
]


def exercises():
    return power_sets() + composite() + radii() + geometric() + numeric() + alpha_vf() + taylor_coef() + sums() + bank("g10v", CH, BANK) + bank("g10w", CH, BANK2)
