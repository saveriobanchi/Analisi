"""SVG figures of the theory guide.

Every figure is drawn from real functions, in user units, and coloured only through CSS classes
(see style.css, section "figures"), so it follows the light and dark themes.

  .ax  axes        .k   ink line     .m  muted line    .c1 cobalt   .c2 crimson   .c3 green   .c4 amber
  .d   dashed      .w   thick        .fl light fill    .hd arrow head (fill = currentColor)
  .t   text        .ti  math label (serif italic)      .ts small muted text
"""
import math

F = "{:.1f}".format


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(w, h, body, label, cls=""):
    return (f'<svg class="fg {cls}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}" '
            f'xmlns="http://www.w3.org/2000/svg">{body}</svg>')


def line(x1, y1, x2, y2, cls="k"):
    return f'<line class="{cls}" x1="{F(x1)}" y1="{F(y1)}" x2="{F(x2)}" y2="{F(y2)}"/>'


def path(pts, cls="k", close=False):
    d = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in pts) + (" Z" if close else "")
    return f'<path class="{cls}" d="{d}"/>'


def head(x, y, ang, cls, size=9):
    """Arrow head with its tip at (x, y), pointing along angle ang (radians, screen coordinates)."""
    a1, a2 = ang + math.pi - 0.42, ang + math.pi + 0.42
    p = [(x, y), (x + size * math.cos(a1), y + size * math.sin(a1)), (x + size * math.cos(a2), y + size * math.sin(a2))]
    return path(p, cls + " hd", True)


def arrow(x1, y1, x2, y2, cls="k", size=9):
    ang = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - 0.7 * size * math.cos(ang), y2 - 0.7 * size * math.sin(ang)
    return line(x1, y1, bx, by, cls) + head(x2, y2, ang, cls, size)


def text(x, y, s, cls="t", anchor="start"):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    return f'<text class="{cls}" x="{F(x)}" y="{F(y)}"{a}>{esc(s)}</text>'


def circle(x, y, r, cls="k"):
    return f'<circle class="{cls}" cx="{F(x)}" cy="{F(y)}" r="{F(r)}"/>'


def axes(x0, y0, x1, y1, ox, oy, lx="x", ly="y"):
    """Cartesian axes through (ox, oy), spanning the box (x0, y0)-(x1, y1)."""
    return (arrow(x0, oy, x1, oy, "ax", 8) + arrow(ox, y1, ox, y0, "ax", 8)
            + text(x1 - 4, oy + 22, lx, "ti", "end") + text(ox - 10, y0 + 14, ly, "ti", "end"))


def plot(f, a, b, X, Y, n=160):
    return [(X(a + (b - a) * i / n), Y(f(a + (b - a) * i / n))) for i in range(n + 1)]


# --------------------------------------------------------------------- course map
def route(chs):
    """Map of the course: chapters, prerequisites and weight in the exams. Two drawings, one per layout."""
    info = {n: (short, w) for n, short, w, fam in chs}
    for n in range(1, 11):
        info.setdefault(n, ("(in scrittura)", 0.0))
    wmax = max(w for _, w in info.values()) or 1
    # wide drawing: three columns, families in rows
    W, NW, NH = 680, 200, 76
    cx = [16, 240, 464]
    rows = {"A": 40, "B": 172, "C": 284, "D": 416}
    pos = {1: (0, "A"), 2: (1, "A"), 3: (2, "A"), 4: (0, "B"), 5: (1, "B"), 6: (2, "B"), 7: (1, "C"), 8: (2, "C"),
           9: (0, "D"), 10: (1, "D")}
    edges = [(1, 2), (2, 3), (2, 4), (4, 5), (5, 7), (6, 7), (7, 8)]

    def box(n):
        c, r = pos[n]
        return cx[c], rows[r]

    def lines(t, width):
        words, rows, cur = t.split(), [], ""
        for wd in words:
            if cur and len(cur) + 1 + len(wd) > width:
                rows.append(cur)
                cur = wd
            else:
                cur = (cur + " " + wd).strip()
        rows.append(cur)
        return rows

    def node(n, x, y, w, h, wrap=18):
        short, wt = info[n]
        bar = (w - 100) * wt / wmax
        rows = lines(short, wrap)
        ty = y + (22 if len(rows) > 1 else 28)
        title = "".join(text(x + 58, ty + 18 * i, r, "rn-t") for i, r in enumerate(rows))
        by = ty + 18 * (len(rows) - 1) + 11
        return (f'<a href="#cap-{n}" class="rn"><rect class="rn-b" x="{F(x)}" y="{F(y)}" width="{w}" height="{h}" rx="10"/>'
                + text(x + 16, y + h / 2 + 11, str(n), "rn-n", "start")
                + title
                + f'<rect class="rn-w" x="{F(x + 58)}" y="{F(by)}" width="{F(bar)}" height="7" rx="3.5"/>'
                + text(x + 58 + bar + 6, by + 7, f"{wt:.1f}".replace(".", ","), "ts")
                + "</a>")

    out = []
    for a, b in edges:
        (xa, ya), (xb, yb) = box(a), box(b)
        if ya == yb:
            out.append(arrow(xa + NW + 2, ya + NH / 2, xb - 3, yb + NH / 2, "m", 8))
        elif xa == xb:
            out.append(arrow(xa + NW / 2, ya + NH + 2, xb + NW / 2, yb - 3, "m", 8))
        else:
            sx = xa + (24 if xb < xa else NW - 24)
            ex = xb + (NW - 40 if xb < xa else 40)
            out.append(arrow(sx, ya + NH + 2, ex, yb - 3, "m", 8))
    lanes = [("A", "Calcolo differenziale"), ("B", "Calcolo vettoriale e integrale"),
             ("D", "Capitoli autonomi: bastano le basi di Analisi 1")]
    for r, lab in lanes:
        out.append(text(16, rows[r] - 14, lab, "rl"))
    for n in pos:
        x, y = box(n)
        out.append(node(n, x, y, NW, NH))
    out.append(text(464 + NW, 416 + NH + 30, "La barra: quesiti per prova d’esame, in media", "ts", "end"))
    wide = svg(W, 530, "".join(out), "Mappa del corso: i dieci capitoli, da quali dipendono e quanto pesano all'esame", "route-w")

    # narrow drawing: one column, prerequisites as arcs on the left
    NW2, NH2, X2, G = 300, 58, 52, 12
    y = 12
    ys = {}
    out = []
    groups = {1: "Calcolo differenziale", 4: "Calcolo vettoriale e integrale", 9: "Capitoli autonomi"}
    for n in range(1, 11):
        if n in groups:
            out.append(text(X2, y + 16, groups[n], "rl"))
            y += 28
        ys[n] = y
        y += NH2 + G
    for a, b in edges:
        ya, yb = ys[a] + NH2 / 2, ys[b] + NH2 / 2
        depth = 14 + 5 * (b - a)
        out.append(f'<path class="m" d="M{X2 - 2} {F(ya)} C{F(X2 - depth * 2)} {F(ya)} {F(X2 - depth * 2)} {F(yb)} {X2 - 9} {F(yb)}"/>')
        out.append(head(X2 - 2, yb, 0, "m", 8))
    for n in range(1, 11):
        out.append(node(n, X2, ys[n], NW2, NH2, 27))
    out.append(text(X2 + NW2, y + 8, "Barra: quesiti per prova, in media", "ts", "end"))
    narrow = svg(360, int(y + 20), "".join(out), "Mappa del corso in colonna", "route-n")
    return wide + narrow


# --------------------------------------------------------------------- chapter 1
def raggi():
    O, S = (220, 150), 125
    out = [axes(30, 16, 410, 284, *O)]
    for deg in range(0, 180, 15):
        t = math.radians(deg)
        v = math.sin(2 * t) / 2
        dx, dy = math.cos(t) * S, -math.sin(t) * S
        cls = "c1 w" if deg == 45 else "c2 w" if deg == 135 else "k" if deg in (0, 90) else "m"
        if deg not in (0, 90):
            out.append(line(O[0] - dx, O[1] - dy, O[0] + dx, O[1] + dy, cls))
        else:
            out.append(line(O[0] - dx, O[1] - dy, O[0] + dx, O[1] + dy, "k w"))
    out.append(circle(*O, 5, "hole"))
    out.append(text(O[0] + 96, O[1] - 104, "f = 1/2", "t c1t"))
    out.append(text(O[0] - 96, O[1] - 104, "f = −1/2", "t c2t", "end"))
    out.append(text(O[0] + 130, O[1] - 8, "f = 0", "t"))
    out.append(text(O[0] + 8, O[1] - 128, "f = 0", "t"))
    out.append(text(O[0] + 10, 299, "su ogni retta un valore diverso", "ts"))
    return svg(440, 306, "".join(out), "Funzione xy/(x^2+y^2): costante su ogni retta per l'origine, con valori diversi")


def topologia():
    def blob(t):
        r = 1 + 0.12 * math.sin(3 * t) + 0.06 * math.cos(5 * t)
        return 175 + 125 * r * math.cos(t), 125 - 80 * r * math.sin(t)
    pts = [blob(2 * math.pi * i / 240) for i in range(240)]
    out = [path(pts, "k w fl", True), text(70, 70, "E", "ti big")]
    out.append(circle(150, 130, 26, "c1 d") + circle(150, 130, 3.5, "dot c1"))
    out.append(text(150, 176, "interno", "t", "middle"))
    bx, by = blob(0.0)
    out.append(circle(bx, by, 26, "c2 d") + circle(bx, by, 3.5, "dot c2"))
    out.append(text(bx + 6, by + 46, "di frontiera", "t", "middle"))
    out.append(circle(385, 46, 22, "m d") + circle(385, 46, 3.5, "dot k"))
    out.append(text(385, 88, "esterno", "t", "middle"))
    return svg(440, 250, "".join(out), "Punto interno, punto di frontiera e punto esterno di un insieme E")


# --------------------------------------------------------------------- chapter 2
def gradiente():
    O, S = (220, 145), 78
    X = lambda x: O[0] + S * x
    Y = lambda y: O[1] - S * y
    out = [axes(24, 12, 416, 278, *O)]
    for c in (0.35, 1, 2, 3.2):
        pts = [(X(math.sqrt(c) * math.cos(t)), Y(math.sqrt(c / 2) * math.sin(t)))
               for t in (2 * math.pi * i / 120 for i in range(121))]
        out.append(path(pts, "c1" if c == 2 else "m"))
    c = 2
    for t in (0.55, 2.3, 4.3):
        x, y = math.sqrt(c) * math.cos(t), math.sqrt(c / 2) * math.sin(t)
        gx, gy = 2 * x, 4 * y
        L = math.hypot(gx, gy)
        ux, uy = gx / L, gy / L
        out.append(arrow(X(x), Y(y), X(x) + 46 * ux, Y(y) - 46 * uy, "c2 w", 10))
        out.append(circle(X(x), Y(y), 3.5, "dot k"))
        if t == 0.55:
            tx, ty = -uy, ux
            out.append(line(X(x) - 52 * tx, Y(y) + 52 * ty, X(x) + 52 * tx, Y(y) - 52 * ty, "k d"))
            s = 9
            out.append(path([(X(x) + s * ux, Y(y) - s * uy), (X(x) + s * ux + s * tx, Y(y) - s * uy - s * ty),
                             (X(x) + s * tx, Y(y) - s * ty)], "k"))
            out.append(text(X(x) + 46 * ux + 6, Y(y) - 46 * uy - 4, "∇f", "ti c2t"))
    out.append(text(X(-1.75), Y(1.32), "curve di livello f = c", "ts"))
    return svg(440, 290, "".join(out), "Curve di livello di x^2+2y^2 con il gradiente perpendicolare")


def implicazioni():
    B = {}

    def bx(key, cx, cy, w, label, cls="rn-b"):
        B[key] = (cx, cy, w)
        return (f'<rect class="{cls}" x="{F(cx - w / 2)}" y="{F(cy - 20)}" width="{w}" height="40" rx="8"/>'
                + text(cx, cy + 6, label, "t", "middle"))
    out = [bx("c1", 200, 30, 150, "f di classe C¹"),
           bx("dif", 200, 112, 180, "f differenziabile"),
           bx("con", 82, 204, 150, "f continua"),
           bx("dir", 282, 204, 220, "derivate in ogni direzione"),
           bx("par", 282, 290, 170, "derivate parziali")]
    out.append(arrow(200, 52, 200, 89, "k w", 10))
    out.append(arrow(176, 134, 110, 181, "k w", 10))
    out.append(arrow(226, 134, 268, 181, "k w", 10))
    out.append(arrow(282, 226, 282, 267, "k w", 10))
    out.append(f'<path class="c2 d w" d="M196 290 C 110 290 82 262 82 230"/>')
    out.append(head(82, 228, -math.pi / 2, "c2", 10))
    out.append(text(64, 262, "✗", "t c2t big", "middle"))
    out.append(text(110, 316, "non basta per la continuità", "ts c2t", "start"))
    return svg(400, 330, "".join(out), "Mappa delle implicazioni tra C1, differenziabilita, continuita e derivate")


# --------------------------------------------------------------------- chapter 3
def sella():
    out = []
    for k, (ox, title, sub) in enumerate([(110, "minimo", "H definita positiva"), (330, "sella", "H indefinita")]):
        oy, S = 112, 30
        out.append(line(ox - 92, oy, ox + 92, oy, "ax") + line(ox, oy - 92, ox, oy + 92, "ax"))
        if k == 0:
            for c in (0.4, 1.2, 2.4, 4, 6):
                r = math.sqrt(c) * S
                out.append(circle(ox, oy, r, "c1"))
            out.append(circle(ox, oy, 4, "dot c1"))
        else:
            for c in (0.5, 1.6, 3.2, 5.4):
                a = math.sqrt(c)
                for sgn in (1, -1):
                    pts = [(ox + sgn * S * a * math.cosh(u), oy - S * a * math.sinh(u)) for u in [i / 40 - 1.4 for i in range(113)]]
                    pts = [p for p in pts if abs(p[1] - oy) < 92 and abs(p[0] - ox) < 92]
                    out.append(path(pts, "c1"))
                    pts = [(ox + S * a * math.sinh(u), oy - sgn * S * a * math.cosh(u)) for u in [i / 40 - 1.4 for i in range(113)]]
                    pts = [p for p in pts if abs(p[1] - oy) < 92 and abs(p[0] - ox) < 92]
                    out.append(path(pts, "c2"))
            out.append(line(ox - 86, oy - 86, ox + 86, oy + 86, "m d") + line(ox - 86, oy + 86, ox + 86, oy - 86, "m d"))
            out.append(circle(ox, oy, 4, "dot k"))
        out.append(text(ox, 232, title, "t strong", "middle"))
        out.append(text(ox, 252, sub, "ts", "middle"))
    return svg(440, 262, "".join(out), "Curve di livello vicino a un minimo (cerchi) e a una sella (iperboli)")


# --------------------------------------------------------------------- chapter 4
def polari():
    O, S = (64, 272), 1.0
    out = [arrow(40, O[1], 420, O[1], "ax", 8), arrow(O[0], 296, O[0], 20, "ax", 8)]
    for r in (80, 160, 240):
        pts = [(O[0] + r * math.cos(math.radians(a)), O[1] - r * math.sin(math.radians(a))) for a in range(0, 91, 3)]
        out.append(path(pts, "m"))
    for a in range(15, 90, 15):
        t = math.radians(a)
        out.append(line(*O, O[0] + 250 * math.cos(t), O[1] - 250 * math.sin(t), "m"))
    # patch between rho 170..200, theta 50..58 degrees
    r1, r2, t1, t2 = 168, 204, math.radians(48), math.radians(60)
    arc = lambda r, a, b: [(O[0] + r * math.cos(a + (b - a) * i / 12), O[1] - r * math.sin(a + (b - a) * i / 12)) for i in range(13)]
    out.append(path(arc(r1, t1, t2) + arc(r2, t1, t2)[::-1], "c2 fl2", True))
    mx, my = O[0] + 214 * math.cos((t1 + t2) / 2), O[1] - 214 * math.sin((t1 + t2) / 2)
    out.append(text(mx + 10, my - 6, "ρ dθ", "ti c2t"))
    ex, ey = O[0] + 186 * math.cos(t1), O[1] - 186 * math.sin(t1)
    out.append(text(ex + 14, ey + 14, "dρ", "ti c2t"))
    # point P
    tp = math.radians(28)
    P = (O[0] + 230 * math.cos(tp), O[1] - 230 * math.sin(tp))
    out.append(line(*O, *P, "c1 w") + circle(*P, 4.5, "dot c1"))
    out.append(text(P[0] + 8, P[1] - 6, "P", "ti"))
    out.append(text(O[0] + 120 * math.cos(tp) + 2, O[1] - 120 * math.sin(tp) - 10, "ρ", "ti c1t"))
    out.append(path([(O[0] + 52 * math.cos(math.radians(a)), O[1] - 52 * math.sin(math.radians(a))) for a in range(0, 29, 2)], "c1"))
    out.append(text(O[0] + 60, O[1] - 10, "θ", "ti c1t"))
    out.append(text(O[0] - 10, O[1] + 20, "O", "ti", "end"))
    return svg(440, 304, "".join(out), "Coordinate polari: il rettangolino polare ha lati d rho e rho d theta")


def proj3(x, y, z, O=(170, 220), S=150):
    return O[0] + S * (y - 0.5 * x), O[1] - S * (z - 0.32 * x)


def sferiche():
    P3 = lambda x, y, z: proj3(x, y, z)
    O = P3(0, 0, 0)
    out = [arrow(*O, *P3(1.35, 0, 0), "ax", 8), arrow(*O, *P3(0, 1.45, 0), "ax", 8), arrow(*O, *P3(0, 0, 1.25), "ax", 8)]
    out.append(text(*[a + b for a, b in zip(P3(1.35, 0, 0), (-4, 20))], "x", "ti"))
    out.append(text(*[a + b for a, b in zip(P3(0, 1.45, 0), (-6, 22))], "y", "ti"))
    out.append(text(*[a + b for a, b in zip(P3(0, 0, 1.25), (-18, 10))], "z", "ti"))
    phi, th = math.radians(52), math.radians(48)
    p = (math.sin(phi) * math.cos(th), math.sin(phi) * math.sin(th), math.cos(phi))
    P, Q = P3(*p), P3(p[0], p[1], 0)
    out.append(line(*O, *P, "c1 w") + circle(*P, 4.5, "dot c1") + text(P[0] + 8, P[1] - 6, "P", "ti"))
    out.append(line(*P, *Q, "k d") + line(*O, *Q, "k d") + circle(*Q, 3, "dot k"))
    out.append(text(*[a + b for a, b in zip(P3(p[0] / 2, p[1] / 2, p[2] / 2), (-16, -2))], "r", "ti c1t"))
    a1 = [P3(0.3 * math.sin(math.radians(f)) * math.cos(th), 0.3 * math.sin(math.radians(f)) * math.sin(th), 0.3 * math.cos(math.radians(f))) for f in range(0, 53, 3)]
    out.append(path(a1, "c2 w"))
    out.append(text(*[a + b for a, b in zip(P3(0.08, 0.14, 0.42), (2, 0))], "φ", "ti c2t"))
    a2 = [P3(0.34 * math.cos(math.radians(t)), 0.34 * math.sin(math.radians(t)), 0) for t in range(0, 49, 3)]
    out.append(path(a2, "c3 w"))
    out.append(text(*[a + b for a, b in zip(P3(0.4, 0.2, 0), (-2, 18))], "θ", "ti c3t"))
    out.append(text(268, 40, "φ si misura dall’asse z,", "ts"))
    out.append(text(268, 58, "θ nel piano xy", "ts"))
    return svg(440, 290, "".join(out), "Coordinate sferiche: r distanza, phi angolo dall'asse z, theta angolo nel piano xy")


# --------------------------------------------------------------------- chapter 5
def normale():
    O, S = (52, 268), 100
    X = lambda x: O[0] + S * x
    Y = lambda y: O[1] - S * y
    g1 = lambda x: 0.45 + 0.28 * math.sin(1.3 * x - 0.4)
    g2 = lambda x: 1.95 + 0.35 * math.sin(1.1 * x + 0.9)
    a, b = 0.45, 3.4
    out = [axes(24, 10, 420, 290, *O)]
    out.append(path(plot(g1, a, b, X, Y) + plot(g2, a, b, X, Y)[::-1], "fl", True))
    out.append(path(plot(g1, a, b, X, Y), "k w") + path(plot(g2, a, b, X, Y), "k w"))
    for v in (a, b):
        out.append(line(X(v), Y(0), X(v), Y(g2(v)), "m d"))
    out.append(text(X(a), Y(0) + 20, "a", "ti", "middle") + text(X(b), Y(0) + 20, "b", "ti", "middle"))
    xs, w = 2.15, 0.13
    out.append(path([(X(xs), Y(g1(xs))), (X(xs + w), Y(g1(xs + w))), (X(xs + w), Y(g2(xs + w))), (X(xs), Y(g2(xs)))], "c1 fl1", True))
    out.append(arrow(X(xs + w / 2), Y(g1(xs + w / 2)) - 4, X(xs + w / 2), Y(g2(xs + w / 2)) + 6, "c1 w", 9))
    out.append(line(X(xs + w / 2), Y(0), X(xs + w / 2), Y(g1(xs + w / 2)), "c1 d"))
    out.append(text(X(xs + w / 2), Y(0) + 20, "x", "ti c1t", "middle"))
    out.append(text(X(3.0), Y(g2(3.0)) - 12, "y = g₂(x)", "ti", "middle"))
    out.append(text(X(1.0), Y(g1(1.0)) + 26, "y = g₁(x)", "ti", "middle"))
    out.append(text(X(1.3), Y(1.25), "D", "ti big", "middle"))
    return svg(440, 300, "".join(out), "Dominio normale rispetto a x con la striscia verticale a x fissato")


def strati():
    cx, cy, W, H = 190, 262, 120, 180
    E = lambda R, z: f'<ellipse class="{{}}" cx="{F(cx)}" cy="{F(cy - z * H)}" rx="{F(R * W)}" ry="{F(R * W * 0.28)}"/>'
    out = [arrow(cx, cy + 20, cx, 8, "ax", 8), text(cx - 12, 20, "z", "ti", "end")]
    sil = [(cx + r * W, cy - r * r * H) for r in [i / 40 for i in range(41)]]
    out.append(path([(cx - x + cx, y) for x, y in sil][::-1] + sil, "k w"))
    out.append(E(1, 1).format("k w fl"))
    zs = 0.45
    out.append(E(math.sqrt(zs), zs).format("c1 w fl1"))
    out.append(line(cx, cy - zs * H, cx + math.sqrt(zs) * W, cy - zs * H, "c1"))
    out.append(text(cx + math.sqrt(zs) * W / 2, cy - zs * H - 6, "√z", "ti c1t", "middle"))
    out.append(text(cx + math.sqrt(zs) * W + 14, cy - zs * H - 2, "quota z:", "ts") + text(cx + math.sqrt(zs) * W + 14, cy - zs * H + 15, "disco di raggio √z", "ts"))
    out.append(text(cx + W + 14, cy - H + 6, "z = 1", "ti"))
    out.append(text(cx + 0.62 * W + 14, cy - 0.62 ** 2 * H + 30, "z = x² + y²", "ti"))
    return svg(440, 280, "".join(out), "Solido tra il paraboloide z = x^2+y^2 e il piano z = 1, sezionato a quota z")


# --------------------------------------------------------------------- chapter 6
def curva():
    r = lambda t: (50 + 330 * t, 220 - 150 * t - 55 * math.sin(2 * math.pi * t))
    out = [path([r(i / 150) for i in range(151)], "k w")]
    ts = [i / 6 for i in range(7)]
    out.append(path([r(t) for t in ts], "c2 d"))
    for t in ts:
        out.append(circle(*r(t), 3, "dot c2"))
    A, Bp = r(0), r(1)
    out.append(text(A[0] - 8, A[1] + 24, "r(a)", "ti"))
    out.append(text(Bp[0] - 6, Bp[1] - 14, "r(b)", "ti"))
    t0 = 0.62
    h = 1e-4
    (x0, y0), (x1, y1) = r(t0), r(t0 + h)
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    out.append(arrow(x0, y0, x0 + 80 * ux, y0 + 80 * uy, "c1 w", 10) + circle(x0, y0, 4, "dot c1"))
    out.append(text(x0 + 80 * ux + 8, y0 + 80 * uy + 4, "r′(t)", "ti c1t"))
    out.append(text(60, 40, "poligonale inscritta", "ts c2t"))
    return svg(440, 260, "".join(out), "Curva con il vettore tangente e una poligonale inscritta")


# --------------------------------------------------------------------- chapter 7
def green():
    O, S = (210, 140), 1
    outer = lambda t: (O[0] + (150 + 18 * math.sin(3 * t)) * math.cos(t), O[1] - (100 + 12 * math.cos(2 * t)) * math.sin(t))
    inner = lambda t: (O[0] + 30 + 42 * math.cos(t), O[1] + 4 - 32 * math.sin(t))
    n = 200
    po = [outer(2 * math.pi * i / n) for i in range(n)]
    pi_ = [inner(-2 * math.pi * i / n) for i in range(n)]
    d = ("M" + " L".join(f"{F(x)} {F(y)}" for x, y in po) + " Z M" + " L".join(f"{F(x)} {F(y)}" for x, y in pi_) + " Z")
    out = [f'<path class="k w fl" fill-rule="evenodd" d="{d}"/>']

    def heads(fun, ts, sgn):
        h = []
        for t in ts:
            (x0, y0), (x1, y1) = fun(t), fun(t + sgn * 1e-3)
            h.append(head(x1, y1, math.atan2(y1 - y0, x1 - x0), "c1", 12))
        return "".join(h)
    out.append(heads(outer, [0.4, 1.9, 3.4, 5.0], 1))
    out.append(heads(lambda t: inner(t), [-0.8, -2.9, -4.9], -1))
    out.append(text(O[0] - 80, O[1] + 10, "D", "ti big"))
    return svg(440, 280, "".join(out), "Dominio con un buco e bordo orientato positivamente: il dominio resta a sinistra")


# --------------------------------------------------------------------- chapter 8
def superficie():
    f = lambda u, v: 0.3 - 0.1 * (u * u + v * v) + 0.05 * u
    P3 = lambda x, y, z: proj3(x, y, z, (205, 200), 125)
    T = [j / 20 - 1 for j in range(41)]
    edge = ([P3(u, -1, f(u, -1)) for u in T] + [P3(1, v, f(1, v)) for v in T]
            + [P3(u, 1, f(u, 1)) for u in T[::-1]] + [P3(-1, v, f(-1, v)) for v in T[::-1]])
    out = [path(edge, "fl", True)]
    grid = [i / 4 - 1 for i in range(1, 8)]
    for u in grid:
        out.append(path([P3(u, v, f(u, v)) for v in T], "m"))
    for v in grid:
        out.append(path([P3(u, v, f(u, v)) for u in T], "m"))
    out.append(path(edge, "k w", True))
    u0, v0 = 0.1, 0.15
    p = (u0, v0, f(u0, v0))
    ru = (1, 0, -0.2 * u0 + 0.05)
    rv = (0, 1, -0.2 * v0)
    n = (ru[1] * rv[2] - ru[2] * rv[1], ru[2] * rv[0] - ru[0] * rv[2], ru[0] * rv[1] - ru[1] * rv[0])
    s = 0.55
    A = P3(*p)
    for vec, cls, lab, off in ((ru, "c3 w", "rᵤ", (-26, 6)), (rv, "c3 w", "rᵥ", (8, 6)), (n, "c1 w", "n = rᵤ × rᵥ", (10, 4))):
        L = math.sqrt(sum(c * c for c in vec))
        q = tuple(p[i] + s * vec[i] / L for i in range(3))
        B = P3(*q)
        out.append(arrow(*A, *B, cls, 10))
        out.append(text(B[0] + off[0], B[1] + off[1], lab, "ti hl " + ("c1t" if cls.startswith("c1") else "c3t")))
    out.append(circle(*A, 4, "dot k"))
    return svg(440, 290, "".join(out), "Superficie parametrica con i vettori tangenti r_u, r_v e la normale")


# --------------------------------------------------------------------- chapter 9
def pendenze():
    t0, t1, y0, y1 = -2.2, 1.4, -2.2, 2.0
    L, R, T, Bm = 36, 420, 14, 286
    X = lambda t: L + (t - t0) / (t1 - t0) * (R - L)
    Y = lambda y: Bm - (y - y0) / (y1 - y0) * (Bm - T)
    out = [axes(L - 6, T, R, Bm, X(0), Y(0), "t", "y")]
    for i in range(16):
        for j in range(13):
            t = t0 + (i + 0.5) * (t1 - t0) / 16
            y = y0 + (j + 0.5) * (y1 - y0) / 13
            m = y + t
            dx, dy = (R - L) / (t1 - t0), (Bm - T) / (y1 - y0)
            vx, vy = dx, -m * dy
            Lh = math.hypot(vx, vy)
            vx, vy = 8 * vx / Lh, 8 * vy / Lh
            out.append(line(X(t) - vx, Y(y) - vy, X(t) + vx, Y(y) + vy, "m"))
    for C in (-1.0, -0.5, 0.0, 0.5, 1.0, 1.5):
        pts = [(X(t), Y(C * math.exp(t) - t - 1)) for t in [t0 + (t1 - t0) * k / 200 for k in range(201)]]
        pts = [p for p in pts if T <= p[1] <= Bm]
        out.append(path(pts, "c1 w" if C == 1.0 else "k"))
    out.append(circle(X(0), Y(0), 5, "dot c1"))
    return svg(440, 300, "".join(out), "Campo delle pendenze di y' = y + t con alcune soluzioni; in blu quella per l'origine")


# --------------------------------------------------------------------- chapter 10
def intervallo():
    X = lambda x: 40 + (x + 3) * 36
    y = 70
    out = [arrow(20, y, 425, y, "ax", 8)]
    for k in range(-3, 8):
        out.append(line(X(k), y - 5, X(k), y + 5, "m"))
        out.append(text(X(k), y + 24, str(k).replace("-", "−"), "ts", "middle"))
    out.append(line(X(-1), y, X(5), y, "c1 thick"))
    out.append(circle(X(-1), y, 6.5, "dot c1"))
    out.append(circle(X(5), y, 6.5, "open c1"))
    out.append(circle(X(2), y, 4, "dot k"))
    out.append(text(X(2), y - 40, "centro x₀ = 2,  raggio R = 3", "t", "middle"))
    out.append(arrow(X(2), y - 22, X(5) - 2, y - 22, "k", 7) + arrow(X(2), y - 22, X(-1) + 2, y - 22, "k", 7))
    out.append(text(X(-1), y + 50, "x = −1: converge", "ts c1t", "middle"))
    out.append(text(X(-1), y + 68, "(Leibniz)", "ts", "middle"))
    out.append(text(X(5), y + 50, "x = 5: diverge", "ts c2t", "middle"))
    out.append(text(X(5), y + 68, "(armonica)", "ts", "middle"))
    out.append(text(X(-2.7), y - 14, "diverge", "ts"))
    out.append(text(X(6.9), y - 14, "diverge", "ts", "end"))
    return svg(440, 150, "".join(out), "Insieme di convergenza della serie di (x-2)^n/(n 3^n): l'intervallo da -1 incluso a 5 escluso")


FIGS = {k: v for k, v in globals().items() if callable(v) and k in {
    "raggi", "topologia", "gradiente", "implicazioni", "sella", "polari", "sferiche", "normale", "strati",
    "curva", "green", "superficie", "pendenze", "intervallo"}}


def get(name):
    if name not in FIGS:
        raise SystemExit(f"unknown figure {name!r}")
    return FIGS[name]()
