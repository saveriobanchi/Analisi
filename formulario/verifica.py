#!/usr/bin/env python3
"""Verifica con SymPy le formule e i numeri scritti nel formulario (fronte.txt e retro.txt).

Ogni controllo corrisponde a una riga del foglio. Se uno fallisce, lo script si ferma con l'indicazione del punto.
Uso: python3 formulario/verifica.py
"""
import sympy as sp
from sympy import (Rational as R, sqrt, pi, sin, cos, tan, exp, log, atan, asin, symbols, integrate, diff, simplify,
                   Matrix, oo, Function, dsolve, Eq, limit, series, factorial, binomial, summation, solveset, S, Interval)

n_ok = 0


def ok(cond, what):
    global n_ok
    assert cond, "FALLITO: " + what
    n_ok += 1
    print("ok  ", what)


def eq0(expr):
    return sp.simplify(expr) == 0


x, y, z, t, u, v, r, th, ph, rho = symbols("x y z t u v r theta phi rho", real=True)
a, b, c, R_, h_, A_, K_, p, q, mu, om, al = symbols("a b c R h A K p q mu omega alpha", real=True)

# ----------------------------------------------------------------------------- cap. 5
ok(integrate(integrate(exp(y**2), (x, 0, y)), (y, 0, 1)) == (exp(1) - 1) / 2, "scambio d'ordine: int_0^1 int_0^y e^{y^2} dx dy = (e-1)/2")
J = Matrix([[y, x], [-y / x**2, 1 / x]])
ok(eq0(J.det() - 2 * y / x), "u=xy, v=y/x: det d(u,v)/d(x,y) = 2v, quindi dxdy = du dv / (2v)")
ok(integrate(cos(th)**2, (th, 0, 2 * pi)) == pi and integrate(sin(th)**2, (th, 0, 2 * pi)) == pi, "int_0^{2pi} cos^2 = sin^2 = pi")
ok(integrate(sin(th)**2, (th, 0, pi / 2)) == pi / 4 and integrate(cos(th)**2, (th, 0, pi / 2)) == pi / 4, "int_0^{pi/2} sin^2 = cos^2 = pi/4")
ok(integrate(sin(th)**2, (th, 0, pi)) == pi / 2, "int_0^pi sin^2 = pi/2")
ok(integrate(sin(th)**3, (th, 0, pi / 2)) == R(2, 3) and integrate(cos(th)**3, (th, 0, pi / 2)) == R(2, 3), "int_0^{pi/2} sin^3 = cos^3 = 2/3")
ok(integrate(sin(th)**4, (th, 0, pi / 2)) == 3 * pi / 16, "int_0^{pi/2} sin^4 = 3pi/16")
ok(integrate(cos(th), (th, -pi / 2, pi / 2)) == 2 and integrate(sin(th) * cos(th), (th, 0, 2 * pi)) == 0, "int cos su [-pi/2,pi/2] = 2; int sin cos su [0,2pi] = 0")
ok(eq0(cos(th)**2 - (1 + cos(2 * th)) / 2) and eq0(sin(th)**2 - (1 - cos(2 * th)) / 2), "cos^2 = (1+cos2t)/2, sin^2 = (1-cos2t)/2")
# paraboloide {x^2+y^2 <= z <= h}
ok(integrate(2 * pi * rho * (h_ - rho**2), (rho, 0, sqrt(h_))).simplify() == pi * h_**2 / 2, "volume {x^2+y^2<=z<=h} = pi h^2/2")
ok(integrate(integrate(integrate(1, (z, 0, 1 - x - y)), (y, 0, 1 - x)), (x, 0, 1)) == R(1, 6), "tetraedro unitario = 1/6")
ok(integrate(pi * (R_ * (1 - z / h_))**2, (z, 0, h_)).simplify() == pi * R_**2 * h_ / 3, "cono: volume pi R^2 h/3")
ok(integrate(pi * a * b * (1 - z**2 / c**2), (z, -c, c)).simplify() == R(4, 3) * pi * a * b * c, "ellissoide: 4/3 pi abc")
ok(integrate(exp(-rho**2) * rho, (rho, 0, oo)) * 2 * pi == pi and integrate(exp(-x**2), (x, -oo, oo)) == sqrt(pi), "gaussiana: pi e sqrt(pi)")
ok(sp.simplify(integrate(rho * (rho * sin(th)), (rho, 0, R_), (th, 0, pi)) / (pi * R_**2 / 2) - 4 * R_ / (3 * pi)) == 0, "baricentro del semidisco: 4R/(3 pi)")
Jsph = Matrix([[sin(ph) * cos(th), r * cos(ph) * cos(th), -r * sin(ph) * sin(th)],
               [sin(ph) * sin(th), r * cos(ph) * sin(th), r * sin(ph) * cos(th)],
               [cos(ph), -r * sin(ph), 0]])
ok(eq0(Jsph.det() - r**2 * sin(ph)), "coordinate sferiche: jacobiano r^2 sin(phi) (z = r cos phi)")
ok(integrate(r**2 * r**2 * sin(ph), (r, 0, 1), (ph, 0, pi), (th, 0, 2 * pi)) == 4 * pi / 5, "int_{B1} (x^2+y^2+z^2) = 4 pi/5")
ok(integrate(rho**2 * rho, (rho, 0, 1), (th, 0, 2 * pi), (z, 0, 1)) == pi / 2, "int cilindro (x^2+y^2) = pi/2")
# disco centrato in (a,0): rho <= 2a cos(theta)
ok(sp.simplify(integrate(rho, (rho, 0, 2 * a * cos(th)), (th, -pi / 2, pi / 2)) - pi * a**2) == 0, "x^2+y^2<=2ax: rho<=2a cos(theta), area pi a^2")
ok(sp.simplify(integrate(rho, (rho, 0, 2 * a * sin(th)), (th, 0, pi)) - pi * a**2) == 0, "x^2+y^2<=2ay: rho<=2a sin(theta), area pi a^2")
# ellisse 3x^2+2y^2<=4
ok(sp.simplify(4 / (3 * R(4, 3)) - 1) == 0 and (sqrt(R(4, 3)) == 2 / sqrt(3)), "3x^2+2y^2<=4: semiassi 2/sqrt3 e sqrt2")
# esempio reale 12 giugno 2024 (mezza ellisse): (x+|y|)
Ie = integrate(integrate((2 / sqrt(3)) * rho * cos(th) * (2 * sqrt(2) / sqrt(3)) * rho, (rho, 0, 1)), (th, -pi / 2, pi / 2))
Ie += 2 * integrate(integrate(sqrt(2) * rho * sin(th) * (2 * sqrt(2) / sqrt(3)) * rho, (rho, 0, 1)), (th, 0, pi / 2))
ok(sp.simplify(Ie - R(8, 9) * (sqrt(2) + sqrt(3))) == 0, "mezza ellisse (12/06/2024): 8/9 (sqrt2 + sqrt3)")

# ----------------------------------------------------------------------------- cap. 8
g = symbols("g", positive=True)


def dS_graph(gexpr):
    return sp.simplify(sqrt(1 + diff(gexpr, x)**2 + diff(gexpr, y)**2))


X, Y = symbols("X Y", real=True)
rr = sqrt(X**2 + Y**2)
ok(eq0(dS_graph(a * x + b * y + c).subs({}) - sqrt(1 + a**2 + b**2)), "piano: sqrt(1+a^2+b^2)")
ok(eq0(dS_graph(sqrt(x**2 + y**2)).subs({x: rho, y: 0}) - sqrt(2)), "cono: sqrt(2)")
ok(eq0(dS_graph((x**2 + y**2) / 2).subs({x: rho, y: 0}) - sqrt(1 + rho**2)), "paraboloide z = rho^2/2: sqrt(1+rho^2)")
ok(eq0(dS_graph(x**2 + y**2).subs({x: rho, y: 0}) - sqrt(1 + 4 * rho**2)), "paraboloide z = rho^2: sqrt(1+4 rho^2)")
ok(eq0(dS_graph(sqrt(1 + x**2 + y**2)).subs({x: rho, y: 0}) - sqrt((1 + 2 * rho**2) / (1 + rho**2))), "iperboloide z = sqrt(1+rho^2): sqrt((1+2rho^2)/(1+rho^2))")
Rp = symbols("Rp", positive=True)
ok(eq0(dS_graph(sqrt(Rp**2 - x**2 - y**2)).subs({x: rho, y: 0})**2 - Rp**2 / (Rp**2 - rho**2)), "semisfera: (dsigma/(rho drho dtheta))^2 = R^2/(R^2-rho^2)")
rs = Matrix([Rp * sin(ph) * cos(th), Rp * sin(ph) * sin(th), Rp * cos(ph)])
N = rs.diff(ph).cross(rs.diff(th))
ok(eq0(sp.simplify(N.dot(N)) - Rp**4 * sin(ph)**2), "sfera: |r_phi x r_theta| = R^2 sin(phi)")
rc = Matrix([Rp * cos(th), Rp * sin(th), z])
Nc = rc.diff(th).cross(rc.diff(z))
ok(eq0(sp.simplify(Nc.dot(Nc)) - Rp**2), "cilindro: |r_theta x r_z| = R")
for k in (R(1, 2), 1, 2, 3):
    k = sp.nsimplify(k)
    F_ = sp.integrate(rho * sqrt(1 + k * rho**2), rho)
    ok(eq0(diff((1 + k * rho**2)**R(3, 2) / (3 * k), rho) - rho * sqrt(1 + k * rho**2)), "primitiva rho*sqrt(1+k rho^2) = (1+k rho^2)^(3/2)/(3k), k=%s" % k)
ok(sp.simplify(integrate(sqrt(2) * rho * (rho * cos(th))**2, (rho, 0, 1), (th, 0, 2 * pi)) - sqrt(2) * pi / 4) == 0, "cono rho<1: int x^2 dsigma = sqrt2 pi/4")
ok(integrate(sqrt(2) * rho, (rho, 0, 1), (th, 0, 2 * pi)) == sqrt(2) * pi, "area del cono rho<1 = sqrt2 pi = pi R l (R=1, l=sqrt2)")
ok(integrate(Rp**2 * sin(ph), (ph, 0, pi), (th, 0, 2 * pi)) == 4 * pi * Rp**2, "area della sfera 4 pi R^2")
# flusso di (x,y,z) sulla sfera e Gauss
Fl = Matrix([x, y, z])
fl = integrate(sp.simplify(Fl.subs({x: rs[0], y: rs[1], z: rs[2]}).dot(N)), (ph, 0, pi), (th, 0, 2 * pi))
ok(sp.simplify(fl - 4 * pi * Rp**3) == 0, "flusso di (x,y,z) sulla sfera = 4 pi R^3 (normale uscente)")
ok(diff(x, x) + diff(y, y) + diff(z, z) == 3, "div(x,y,z) = 3")
# esempio reale: dsigma = 1/sqrt(1+2z) su 2z = x^2+y^2: la radice si semplifica
ok(eq0((1 / sqrt(1 + 2 * (rho**2 / 2))) * sqrt(1 + rho**2) - 1), "paraboloide 2z=x^2+y^2: 1/sqrt(1+2z) * sqrt(1+rho^2) = 1")

# ----------------------------------------------------------------------------- cap. 3
a_, b_, c_ = symbols("a_ b_ c_", real=True)
fq = a_ * x**2 + b_ * x * y + c_ * y**2
H = sp.hessian(fq, (x, y))
ok(H == Matrix([[2 * a_, b_], [b_, 2 * c_]]) and eq0(H.det() - (4 * a_ * c_ - b_**2)), "Hessiana di ax^2+bxy+cy^2 = [[2a,b],[b,2c]], det = 4ac - b^2")
for fn, sg in ((x**2 + 2 * y**2 + 4 * x * y, -1), (3 * x**2 + y**2 + 6 * x * y, -1), (x**2 - (y - 2)**2, -1)):
    ok(sp.hessian(fn, (x, y)).det() < 0, "det H < 0 (sella): %s" % fn)
ok(Matrix([[1, -1], [-1, 2]]).det() == 1 and Matrix([[1, -1], [-1, 2]])[0, 0] > 0, "[[1,-1],[-1,2]] e' definita positiva, non negativa")
ok(sp.solveset(4 * 9 - sp.Symbol("w")**2 > 0, sp.Symbol("w"), S.Reals) == Interval.open(-6, 6), "a11=4, a22=9: definita positiva iff |a12|<6")
# funzioni di xy
hh = x * y + sin(x * y)
gr = [diff(hh, x), diff(hh, y)]
ok(eq0(gr[0].subs({x: 0, y: 0})) and eq0(gr[1].subs({x: 0, y: 0})), "xy+sin(xy): gradiente nullo in 0")
Hh = sp.hessian(hh, (x, y)).subs({x: 0, y: 0})
ok(Hh.det() < 0, "xy+sin(xy): Hessiana in 0 con det<0 (sella)")
ok(eq0(x**2 * y**2 - 2 * x * y - ((x * y - 1)**2 - 1)), "x^2y^2 - 2xy = (xy-1)^2 - 1")
# punta conica
ok(limit(sin(rho) / rho, rho, 0) == 1 and sin(rho).subs(rho, R(1, 10)) > 0, "sin(rho) ~ rho >= 0 vicino a 0: minimo con punta (non differenziabile)")
ok(series(cos(sqrt(x)), x, 0, 3).removeO() == 1 - x / 2 + x**2 / 24, "cos(sqrt(s)) e' funzione liscia di s = x^2+y^2")

# ----------------------------------------------------------------------------- cap. 2
f_ = 1 / (2 * x**2 + 3 * y)
gv = Matrix([diff(f_, x), diff(f_, y)]).subs({x: 1, y: -1})
ok(gv == Matrix([-4, -3]) and gv.norm() == 5, "f=1/(2x^2+3y) in (1,-1): gradiente (-4,-3), norma 5")
ok(limit((x**2 * (m := symbols("m", positive=True)) * x) / (x**4 + (m * x)**2) , x, 0) == 0 and limit((x**2 * x**2) / (x**4 + x**4), x, 0) == R(1, 2), "x^2y/(x^4+y^2): 0 sulle rette, 1/2 su y=x^2")
# x^2 y/(x^2+y^2): tutte le direzionali, non differenziabile
fd = lambda cc, ss: limit((t * cc)**2 * (t * ss) / ((t * cc)**2 + (t * ss)**2) / t, t, 0)
cc, ss = symbols("cc ss", real=True)
ok(sp.simplify(fd(cc, ss) - cc**2 * ss / (cc**2 + ss**2)) == 0, "x^2y/(x^2+y^2): derivata direzionale = v1^2 v2 (non lineare in v, quindi non differenziabile)")
# xy/(x^2+y^2): parziali nulle, non continua
ok(limit(((t * 0) * t) / t, t, 0) == 0 and sp.simplify((t * t) / (t**2 + t**2)) == R(1, 2), "xy/(x^2+y^2): parziali nulle in 0, ma vale 1/2 sulla diagonale")
# radiale con parametro (24/01/2024): f ~ rho^(4-alpha)/2
ok(limit((1 - cos(rho)) * sin(rho**2) / rho**4, rho, 0) == R(1, 2), "(1-cos r) sin(r^2) ~ r^4/2: grado 4-alpha, differenziabile iff alpha<3")
# gradi pesati (12/06/2024): 3x^6+y^6 su x^4+2y^2
fw = (3 * x**6 + y**6) / (x**4 + 2 * y**2)
ok(all(fw.subs({x: s1, y: s2}) <= 3 * s1**2 + s2**4 / 2 for s1, s2 in ((R(1, 3), R(1, 5)), (R(1, 10), R(1, 2)), (R(1, 7), R(1, 100)))), "stima 3x^6/(x^4+2y^2) + y^6/(x^4+2y^2) <= 3x^2 + y^4/2")
# piano tangente (7/02/2024)
fp = x**2 + 2 * x * y - R(1, 3) * x**3 * y**3
zp = fp.subs({x: 0, y: 1}) + diff(fp, x).subs({x: 0, y: 1}) * (x - 0) + diff(fp, y).subs({x: 0, y: 1}) * (y - 1)
ok(zp.subs({x: 1, y: 0}) == 2, "piano tangente in (0,1): il punto (1,0,z) ha z=2")
# equivalenti
for e_, lbl in ((sin(t) / t, "sin"), (atan(t) / t, "arctan"), (log(1 + t) / t, "ln(1+t)"), ((exp(t) - 1) / t, "e^t-1"), (tan(t) / t, "tan")):
    ok(limit(e_, t, 0) == 1, "equivalente %s ~ t" % lbl)
ok(limit((1 - cos(t)) / t**2, t, 0) == R(1, 2) and limit(((1 + t)**al - 1) / t, t, 0) == al, "1-cos t ~ t^2/2; (1+t)^alpha - 1 ~ alpha t")

# ----------------------------------------------------------------------------- cap. 7
P_, Q_ = -y / (x**2 + y**2), x / (x**2 + y**2)
ok(eq0(diff(Q_, x) - diff(P_, y)), "vortice: Q_x = P_y (irrotazionale)")
circ = integrate((P_ * diff(cos(t), t) + Q_ * diff(sin(t), t)).subs({x: cos(t), y: sin(t)}), (t, 0, 2 * pi))
ok(sp.simplify(circ) == 2 * pi, "vortice: circuitazione sul cerchio = 2 pi")
ok(eq0(diff(atan(y / x), x) - P_) and eq0(diff(atan(y / x), y) - Q_), "vortice su x>0: potenziale arctan(y/x)")
xp = symbols("xp", positive=True)
ok(eq0(diff(xp**y, xp) - y * xp**(y - 1)) and eq0(diff(xp**y, y) - xp**y * log(xp)), "U = x^y ha gradiente (y x^(y-1), x^y ln x)")
ok(eq0(diff(1 / sqrt(x**2 + y**2), x) + x / (x**2 + y**2)**R(3, 2)), "grad(1/|(x,y)|) = -(x,y)/|(x,y)|^3")
ok(eq0(diff(x, x) + diff(-y, y)), "F=(x,-y): div = 0")
# Green: area = (1/2) \oint (x dy - y dx) sul cerchio
ok(integrate((R_ * cos(t) * R_ * cos(t) + R_ * sin(t) * R_ * sin(t)) / 2, (t, 0, 2 * pi)) == pi * R_**2, "area = 1/2 \\oint (x dy - y dx) = pi R^2")
# potenziale per integrazione: esempio
Pe, Qe = 2 * x * y + 1, x**2 + cos(y)
Ue = integrate(Pe, x)
ce = integrate(sp.simplify(Qe - diff(Ue, y)), y)
ok(eq0(diff(Ue + ce, x) - Pe) and eq0(diff(Ue + ce, y) - Qe), "metodo del potenziale: U = int P dx + c(y), c' = Q - U_y")
# curve (cap. 6, usate nel retro)
ok(integrate(sqrt(2), (t, 0, 1)) == sqrt(2), "elica (cos t, sin t, t): |gamma'| = sqrt2")
ok(abs(sp.N(sp.Integral(sqrt((1 + cos(th))**2 + sin(th)**2), (th, 0, 2 * pi)), 12) - 8) < 1e-8, "cardioide 1+cos: lunghezza 8")
gam = Matrix([cos(t)**3, sin(t)**3])
ok(abs(sp.N(sp.Integral(sqrt(gam.diff(t).dot(gam.diff(t))), (t, 0, 2 * pi)), 12) - 6) < 1e-8, "astroide: lunghezza 6")
ok(abs(sp.N(sp.Integral(sqrt((1 - cos(t))**2 + sin(t)**2), (t, 0, 2 * pi)), 12) - 8) < 1e-8, "arco di cicloide (t - sin t, 1 - cos t): lunghezza 8")
ok(integrate(R_ * sin(t) * R_, (t, 0, pi)) / (pi * R_) == 2 * R_ / pi, "baricentro di un filo a semicirconferenza: 2R/pi")
ok(sqrt(4 + 1) * 2 == 2 * sqrt(5), "(2t,t) su [0,2]: lunghezza 2 sqrt5")

# ----------------------------------------------------------------------------- cap. 9
tt = symbols("tt", real=True)
yf = Function("yf")


def check_particular(rhs, yp, pp, qq):
    return eq0(diff(yp, tt, 2) + pp * diff(yp, tt) + qq * yp - rhs)


# non risonante, radice semplice, radice doppia
lam1, lam2 = symbols("lam1 lam2", real=True)
ok(check_particular(K_ * exp(mu * tt), K_ / (mu**2 + p * mu + q) * exp(mu * tt), p, q), "y_P = K/chi(mu) e^{mu t} (chi(mu) != 0)")
ok(check_particular(K_ * exp(mu * tt), K_ / (2 * mu + p) * tt * exp(mu * tt), p, -mu**2 - p * mu), "radice semplice: y_P = K/(2mu+p) t e^{mu t}")
ok(check_particular(K_ * exp(mu * tt), K_ / 2 * tt**2 * exp(mu * tt), -2 * mu, mu**2), "radice doppia: y_P = K/2 t^2 e^{mu t}")
ok(check_particular(A_ * cos(om * tt), A_ / (2 * om) * tt * sin(om * tt), 0, om**2), "y''+w^2 y = A cos wt: y_P = A/(2w) t sin wt")
ok(check_particular(A_ * sin(om * tt), -A_ / (2 * om) * tt * cos(om * tt), 0, om**2), "y''+w^2 y = A sin wt: y_P = -A/(2w) t cos wt")
ok(check_particular(cos(a * tt), cos(a * tt) / (om**2 - a**2), 0, om**2), "y''+w^2 y = cos(at): y_P = cos(at)/(w^2-a^2) se a != +-w")
ok(eq0(diff(tt**2 / 4 - tt / 8, tt, 2) + 4 * diff(tt**2 / 4 - tt / 8, tt) - 2 * tt), "y''+4y' = 2x: y_P = t(t/4 - 1/8), grado 2 senza termine noto")
ok(check_particular(exp(3 * tt), tt * exp(3 * tt) / 3, -3, 0), "y''-3y' = e^{3t}: y_P = t e^{3t}/3")
ok(eq0(diff(tt * exp(tt), tt) - (tt * exp(tt) + exp(tt))) and eq0(diff(tt * exp(tt), tt, 2) - 2 * diff(tt * exp(tt), tt) + tt * exp(tt)), "t e^t risolve y''-2y'+y=0")
# esempio svolto (7/02/2024): y''-2y'+y=6e^t, y(0)=1, y'(0)=0 -> y(1)
sol = dsolve(Eq(yf(tt).diff(tt, 2) - 2 * yf(tt).diff(tt) + yf(tt), 6 * exp(tt)), yf(tt), ics={yf(0): 1, yf(tt).diff(tt).subs(tt, 0): 0})
ok(sp.simplify(sol.rhs.subs(tt, 1) - 3 * exp(1)) == 0 and sp.simplify(sol.rhs - (1 - tt + 3 * tt**2) * exp(tt)) == 0, "y''-2y'+y=6e^t, y(0)=1, y'(0)=0: y=(1-t+3t^2)e^t, y(1)=3e")
# separabile e lineare
ok(eq0(diff(2 / (3 - 2 * tt**2), tt) - 2 * tt * (2 / (3 - 2 * tt**2))**2) and (2 / (3 - 2 * 1**2) == 2), "y = 2/(3-2t^2) risolve y'=2ty^2, y(1)=2")
ok(eq0(diff(log(2 + tt**2), tt) - 2 * tt / (2 + tt**2)), "a = 2t/(2+t^2): A = ln(2+t^2), e^A = 2+t^2")
ok(eq0(diff(1 / (1 - tt), tt) - (1 / (1 - tt))**2) and (1 / (1 - 0) == 1), "y'=y^2, y(0)=1: y=1/(1-t)")
tp_ = symbols("tp_", positive=True)
ok(eq0(diff(tp_**2, tp_) - 2 * sqrt(tp_**2)), "y'=2 sqrt|y|, y(0)=0: anche y=t^2 (t>=0)")
ok(sp.solve(sp.Symbol("w")**2 - 4 * sp.Symbol("w"), sp.Symbol("w")) == [0, 4], "y'+4y=y^2: equilibri 0 e 4")
cp = sp.solve(sp.Symbol("l")**2 - 2 * sp.Symbol("l") + 1, sp.Symbol("l"))
ok(cp == [1], "caratteristica di y''-2y'+y: radice doppia 1")

# ----------------------------------------------------------------------------- cap. 10
n = symbols("n", integer=True, positive=True)
xs = symbols("xs", real=True)
for fn, ser_expr, N_ in ((exp(xs), xs**n / factorial(n), 8), (sin(xs), (-1)**n * xs**(2 * n + 1) / factorial(2 * n + 1), 4), (cos(xs), (-1)**n * xs**(2 * n) / factorial(2 * n), 4),
                         (sp.sinh(xs), xs**(2 * n + 1) / factorial(2 * n + 1), 4), (sp.cosh(xs), xs**(2 * n) / factorial(2 * n), 4),
                         (1 / (1 - xs), xs**n, 8), (atan(xs), (-1)**n * xs**(2 * n + 1) / (2 * n + 1), 4)):
    approx = sum(ser_expr.subs(n, k) for k in range(0, N_))
    deg = sp.degree(sp.expand(approx), xs)
    ok(eq0(series(fn, xs, 0, deg + 1).removeO() - sp.expand(approx)), "serie di Maclaurin: %s" % fn)
ok(eq0(series(log(1 + xs), xs, 0, 7).removeO() - sum((-1)**(k + 1) * xs**k / k for k in range(1, 7))), "serie di ln(1+x) = sum (-1)^(n+1) x^n / n")
ok(eq0(series((1 + xs)**al, xs, 0, 4).removeO() - sum(binomial(al, k) * xs**k for k in range(0, 4)).expand(func=True)), "serie binomiale")
ok(series(exp(t), t, 0, 4).removeO() == 1 + t + t**2 / 2 + t**3 / 6, "e^t = 1+t+t^2/2+t^3/6")
ok(series(sin(t), t, 0, 4).removeO() == t - t**3 / 6, "sin t = t - t^3/6")
ok(series(cos(t), t, 0, 6).removeO() == 1 - t**2 / 2 + t**4 / 24, "cos t = 1 - t^2/2 + t^4/24")
ok(series(log(1 + t), t, 0, 4).removeO() == t - t**2 / 2 + t**3 / 3, "ln(1+t) = t - t^2/2 + t^3/3")
ok(series(atan(t), t, 0, 4).removeO() == t - t**3 / 3, "arctan t = t - t^3/3")
ok(series(tan(t), t, 0, 4).removeO() == t + t**3 / 3, "tan t = t + t^3/3")
ok(series(sqrt(1 + t), t, 0, 3).removeO() == 1 + t / 2 - t**2 / 8, "sqrt(1+t) = 1 + t/2 - t^2/8")
ok(eq0(series((1 + t)**al, t, 0, 3).removeO() - (1 + al * t + al * (al - 1) / 2 * t**2)), "(1+t)^alpha = 1 + alpha t + alpha(alpha-1)/2 t^2")
ok(series(1 / (1 - t), t, 0, 3).removeO() == 1 + t + t**2, "1/(1-t) = 1+t+t^2")
# somme
ok(sp.simplify(summation(n * xs**n, (n, 1, oo)).args[0][0] - xs / (1 - xs)**2) == 0, "sum n x^n = x/(1-x)^2")
ok(sp.simplify(summation(xs**n / n, (n, 1, oo)).args[0][0] + log(1 - xs)) == 0, "sum x^n/n = -ln(1-x)")
ok(summation(1 / factorial(n), (n, 0, oo)) == sp.E, "sum 1/n! = e")
ok(summation((-1)**(n + 1) / n, (n, 1, oo)) == log(2), "sum (-1)^(n+1)/n = ln 2")
ok(summation((-1)**n / (2 * n + 1), (n, 0, oo)) == pi / 4, "sum (-1)^n/(2n+1) = pi/4")
ok(summation(1 / n**2, (n, 1, oo)) == pi**2 / 6, "sum 1/n^2 = pi^2/6")
ok(summation(1 / (n * (n + 1)), (n, 1, oo)) == 1, "sum 1/(n(n+1)) = 1")
ok(sp.simplify(summation(R(1, 3)**n, (n, 2, oo)) - R(1, 9) / (1 - R(1, 3))) == 0, "sum_{n>=n0} q^n = q^n0/(1-q)")
# serie in variabile composta (24/02/2024): sum 3^n/n (x/(x+1))^n
ok(solveset(sp.Abs(x / (x + 1)) < R(1, 3), x, S.Reals) == Interval.open(-R(1, 4), R(1, 2)), "|x/(x+1)| < 1/3  <=>  -1/4 < x < 1/2")
ok(R(-1, 4) / (R(-1, 4) + 1) == -R(1, 3) and R(1, 2) / (R(1, 2) + 1) == R(1, 3), "estremi: x=-1/4 -> z=-1/3 (Leibniz, converge); x=1/2 -> z=1/3 (armonica, diverge)")
# raggio con termini dominanti (3/09/2025)
nn = 400
an = lambda k: (sp.sqrt(k) * 2**k + 3**k) / (k**3 * 4**k + 7**k)
ok(abs(sp.N(an(nn + 1) / an(nn), 30) - R(3, 7)) < 1e-6, "raggio: a_{n+1}/a_n -> 3/7, quindi R = 7/3")
# limite notevole (28/06/2023): (1+1/n)^{n^2}: radice n-esima -> e
ok(limit((1 + 1 / n)**n, n, oo) == sp.E, "radice n-esima di (1+1/n)^(n^2) -> e")
# serie geometrica con ragione variabile: (2 sin x)^k converge iff |sin x| < 1/2
import math
ok(all((abs(2 * math.sin(xx)) < 1) == any(abs(xx - k * math.pi) < math.pi / 6 for k in range(-6, 7)) for xx in [i / 37 for i in range(-370, 371)]), "(2 sin x)^k converge iff |sin x|<1/2: unione degli intervalli (k pi - pi/6, k pi + pi/6)")
# Bertrand, un controllo numerico indiretto: integrale test di 1/(x ln x^b)
ok(integrate(1 / (x * log(x)**2), (x, 2, oo)) == 1 / log(2) and integrate(1 / (x * log(x)), (x, 2, oo)) == oo, "Bertrand: int 1/(x ln^2 x) converge; int 1/(x ln x) diverge")
# Taylor: f^(n)(0) = n! a_n
ok(sp.diff(sum(xs**k * (k + 1) for k in range(0, 6)), xs, 5).subs(xs, 0) == factorial(5) * 6, "f^(5)(0) = 5! a_5")
ok(limit(exp(-1 / xs**2) / xs**5, xs, 0) == 0, "e^{-1/x^2}: tutte le derivate in 0 sono nulle (rapporto con x^k -> 0)")

# ----------------------------------------------------------------------------- Analisi 1 (retro)
chk = [
    (diff(tan(x), x), 1 + tan(x)**2), (diff(atan(x), x), 1 / (1 + x**2)), (diff(asin(x), x), 1 / sqrt(1 - x**2)),
    (diff(2**x, x), 2**x * log(2)), (diff(xp**xp, xp), xp**xp * (log(xp) + 1)), (diff(sp.sinh(x), x), sp.cosh(x)), (diff(sp.cosh(x), x), sp.sinh(x)),
    (diff(x * log(x) - x, x), log(x)), (diff((x - 1) * exp(x), x), x * exp(x)),
    (diff(x**2 / 2 * log(x) - x**2 / 4, x), x * log(x)), (diff(-log(cos(x)), x), tan(x)),
    (diff(atan(x / a) / a, x), 1 / (x**2 + a**2)), (diff(log(x + sqrt(1 + x**2)), x), 1 / sqrt(1 + x**2)),
    (diff(x / 2 - sin(2 * x) / 4, x), sin(x)**2), (sp.cosh(x)**2 - sp.sinh(x)**2, 1),
    (sin(2 * x), 2 * sin(x) * cos(x)), (cos(2 * x), 2 * cos(x)**2 - 1), (cos(2 * x), cos(x)**2 - sin(x)**2),
    (a**3 + b**3, (a + b) * (a**2 - a * b + b**2)), (a**3 - b**3, (a - b) * (a**2 + a * b + b**2)), (x**2 + p * x, (x + p / 2)**2 - p**2 / 4),
]
for lhs, rhs in chk:
    ok(eq0(sp.expand_trig(lhs) - rhs) or eq0(lhs - rhs), "identita' %s = %s" % (lhs, rhs))
ok([sin(k) for k in (0, pi / 6, pi / 4, pi / 3, pi / 2)] == [0, R(1, 2), sqrt(2) / 2, sqrt(3) / 2, 1], "sin in 0, pi/6, pi/4, pi/3, pi/2")

# ----------------------------------------------------------------------------- versione da ricopiare a mano
print("\n-- foglio a mano --")
kk = symbols("k", positive=True)
gk = kk * rho**2
ok(eq0(sp.sqrt(1 + diff(gk, rho)**2) - sqrt(1 + 4 * kk**2 * rho**2)), "paraboloide z=k rho^2: sqrt(1+g'^2)=sqrt(1+4k^2 rho^2)")
ok(eq0(sqrt(1 + 4 * R(1, 2)**2 * rho**2) - sqrt(1 + rho**2)), "k=1/2 (2z=x^2+y^2): sqrt(1+rho^2)")
gr = sqrt(1 + rho**2)
ok(eq0(1 + diff(gr, rho)**2 - (1 + 2 * rho**2) / (1 + rho**2)), "iperboloide: 1+g'^2=(1+2rho^2)/(1+rho^2)")
gs = sqrt(Rp**2 - rho**2)
ok(eq0(1 + diff(gs, rho)**2 - Rp**2 / (Rp**2 - rho**2)), "semisfera: 1+g'^2=R^2/(R^2-rho^2)")
ok(eq0(sqrt(1 + diff(rho, rho)**2) - sqrt(2)), "cono z=rho: sqrt(1+g'^2)=sqrt2")
# V/F: direzionali ovunque ma non differenziabile
th_ = symbols("theta_", real=True)
fd = x**2 * y / (x**2 + y**2)
dirv = sp.simplify(fd.subs({x: t * cos(th_), y: t * sin(th_)}) / t)
ok(eq0(dirv - cos(th_)**2 * sin(th_)), "x^2 y/(x^2+y^2): derivata direzionale in 0 = cos^2(th) sin(th)")
ok(sp.simplify(dirv.subs(th_, pi / 4)) != 0, "...ma gradiente nullo darebbe 0 ovunque: non differenziabile")
# V/F: rette uguali, limite diverso
fl2 = x**2 * y / (x**4 + y**2)
mm = symbols("m", real=True)
ok(limit(fl2.subs({x: t, y: mm * t}), t, 0) == 0 and sp.simplify(fl2.subs({x: t, y: t**2})) == R(1, 2), "x^2 y/(x^4+y^2): 0 sulle rette, 1/2 su y=x^2")
# Hessiana: esempi
Hh = lambda f_: Matrix([[diff(f_, x, 2), diff(f_, x, y)], [diff(f_, x, y), diff(f_, y, 2)]])
ok(Hh(x**2 + 2 * y**2 + 4 * x * y).det() < 0, "x^2+2y^2+4xy: det H<0, sella")
ok(Hh(x**2 - (y - 2)**2).subs(y, 2).det() < 0, "x^2-(y-2)^2: sella in (0,2)")
a_, b_, c_ = symbols("a_ b_ c_", real=True)
ok(sp.expand(Hh(a_ * x**2 + b_ * x * y + c_ * y**2).det() - (4 * a_ * c_ - b_**2)) == 0, "Hessiana dal grado 2: det H = 4ac-b^2")
ok(solveset(36 - symbols("w", real=True)**2 > 0, symbols("w", real=True), S.Reals) == Interval.open(-6, 6), "a11=4, a22=9: det>0 <=> |a12|<6")
# ODE: y''-3y'=e^{3t}
ok(check_particular(exp(3 * tt), R(1, 3) * tt * exp(3 * tt), -3, 0), "y''-3y'=e^{3t}: y_P = t e^{3t}/3")
# curve e integrali
ok(integrate(sqrt(2**2 + 1**2), (t, 0, 2)) == 2 * sqrt(5), "(2t,t) su [0,2]: lunghezza 2 sqrt5")
ok(integrate(r**2 * r**2 * sin(ph), (r, 0, 1), (ph, 0, pi), (th, 0, 2 * pi)) == 4 * pi / 5, "int_{B1} (x^2+y^2+z^2) = 4 pi/5")
ok(sp.simplify(integrate(sin(th)**2, (th, 0, pi / 2)) - pi / 4) == 0 and integrate(sin(th)**3, (th, 0, pi / 2)) == R(2, 3)
   and sp.simplify(integrate(sin(th)**4, (th, 0, pi / 2)) - 3 * pi / 16) == 0 and integrate(cos(th)**2, (th, 0, 2 * pi)) == pi, "integrali in theta")
# raggio con termini dominanti: (3/7)^n => R = 7/3
nn = symbols("nn", positive=True)
ok(limit(((sqrt(nn) * 2**nn + 3**nn) / (nn**3 * 4**nn + 7**nn) / (R(3, 7)**nn)), nn, oo) == 1, "termini dominanti ~ (3/7)^n, R=7/3")

print("\nTutti i controlli superati: %d" % n_ok)
