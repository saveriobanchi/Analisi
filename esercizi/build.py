#!/usr/bin/env python3
"""Build the exercise portal of Analisi 2.

    python3 esercizi/build.py          (from the repository root; needs `npm install` for tools/math.js)

Sources
  content/teoria.txt     theorems and definitions cited by the corrections (@key | name | section)
  content/*.txt          exercises written by hand (@ex id ... / @open id ...)
  gen/g*.py              generators of exam-type exercises; each module has exercises() -> list of dicts

Output (dist/)
  index.html             full page for a local web server (python3 -m http.server in dist/)
  esercizi.html          the same page without doctype/head/body, for Artifacts
  data/teoria.json       the theory library, data/cNN.json one file per chapter (fetched when needed)

Formulas are drawn to SVG here, once: the page needs no math library. Every file is pure ASCII.
"""
import html
import importlib.util
import json
import os
import re
import subprocess
import sys
from collections import OrderedDict, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DIST = HERE / "dist"

CHAPTERS = {
    1: "Limiti e continuità",
    2: "Derivate e differenziabilità",
    3: "Massimi e minimi",
    4: "Funzioni vettoriali e operatori",
    5: "Integrali doppi e tripli",
    6: "Curve e integrali curvilinei",
    7: "Campi vettoriali e Green",
    8: "Superfici, flusso, Gauss e Stokes",
    9: "Equazioni differenziali",
    10: "Serie",
}
NONE_OPT = "Nessuna delle precedenti"
SECTIONS = {
    "1.1": "Norma, distanza e stime", "1.2": "Aperti, chiusi, compatti", "1.3": "Dominio e curve di livello",
    "1.4": "Definizione di limite e restrizioni", "1.5": "Gradi e limiti che non esistono", "1.6": "Limiti che esistono: stime e polari",
    "1.7": "Continuità e Weierstrass",
    "2.1": "Derivate parziali", "2.2": "Derivate direzionali e gradiente", "2.3": "Differenziabilità", "2.4": "Implicazioni tra le proprietà",
    "2.5": "Piano tangente", "2.6": "Funzioni definite a tratti", "2.7": "Composte, derivate seconde, Schwarz",
    "3.1": "Fermat e punti critici", "3.2": "Matrici 2×2 e forme quadratiche", "3.3": "Test dell'Hessiana", "3.4": "Casi dubbi e valori assoluti",
    "3.5": "Estremi assoluti su un compatto",
    "4.1": "Funzioni vettoriali e jacobiana", "4.2": "Regola della catena", "4.3": "Coordinate polari ed ellittiche",
    "4.4": "Cilindriche e sferiche", "4.5": "Gradiente, divergenza, rotore",
    "5.1": "Fubini sul rettangolo", "5.2": "Domini normali e scambio dell'ordine", "5.3": "Cambio di variabili e polari",
    "5.4": "Integrali tripli per fili e per strati", "5.5": "Cilindriche e sferiche", "5.6": "Simmetrie, masse, baricentri",
    "6.1": "Curve parametriche", "6.2": "Lunghezza", "6.3": "Integrale di prima specie",
    "7.1": "Lavoro di un campo", "7.2": "Campi conservativi e potenziale", "7.3": "Irrotazionale e conservativo", "7.4": "Formula di Green",
    "8.1": "Superfici e normale", "8.2": "Area e integrali di superficie", "8.3": "Flusso", "8.4": "Teorema della divergenza",
    "8.5": "Teorema di Stokes",
    "9.1": "Cauchy, esistenza e unicità", "9.2": "Variabili separabili", "9.3": "Lineari del primo ordine",
    "9.4": "Lineari del secondo ordine omogenee", "9.5": "Non omogenee: somiglianza",
    "10.1": "Serie numeriche", "10.2": "Criteri per termini positivi", "10.3": "Assoluta e Leibniz",
    "10.4": "Serie di potenze", "10.5": "Taylor e sviluppi notevoli",
}


# ---------------------------------------------------------------- ASCII output
def html_ascii(s):
    return re.sub(r"[^\x00-\x7f]", lambda m: "&#x%x;" % ord(m.group()), s)


def js_ascii(s):
    def units(ch):
        b = ch.encode("utf-16-be")
        return "".join("\\u%04x" % int.from_bytes(b[i:i + 2], "big") for i in range(0, len(b), 2))
    return re.sub(r"[^\x00-\x7f]", lambda m: units(m.group()), s)


def css_ascii(s):
    return re.sub(r"[^\x00-\x7f]", lambda m: "\\%x " % ord(m.group()), s)


# ---------------------------------------------------------------- formulas
REL = (r"=|\\le(?![a-zA-Z])|\\ge(?![a-zA-Z])|\\leq(?![a-zA-Z])|\\geq(?![a-zA-Z])|<|>|\\ne(?![a-zA-Z])"
       r"|\\sim(?![a-zA-Z])|\\Rightarrow|\\iff|\\approx|\\to(?![a-zA-Z])")
MATH_RE = re.compile(r"(\$\$[\s\S]+?\$\$|\$[^$]+\$)")


def split_top(tex, sep, drop=False, parens=False, after=False):
    """Split TeX at top-level matches of `sep` (outside braces, \\left..\\right, environments).
    drop: the separator disappears; after: it closes the previous piece (inline text breaks after a sign);
    otherwise it opens the next piece (display formulas break before a sign)."""
    pieces, cur, depth, i = [], "", 0, 0
    sep_re = re.compile(sep)

    def cut(m):
        nonlocal cur
        if drop:
            pieces.append(cur)
            cur = ""
        elif after:
            if not cur.strip():
                return False
            pieces.append(cur + m.group(0) + "{}")
            cur = ""
        else:
            pieces.append(cur)
            cur = "{}" + m.group(0)
        return True
    while i < len(tex):
        c = tex[i]
        if c == "\\":
            m = re.match(r"\\not\s*(\\[a-zA-Z]+|[^\s\\])", tex[i:])
            if m:  # a negated relation is one symbol: never cut between \not and what it negates
                cur += m.group(0)
                i += len(m.group(0))
                continue
            m = re.match(r"\\(left|right|begin|end)(?![a-zA-Z])", tex[i:])
            if m:
                depth += 1 if m.group(1) in ("left", "begin") else -1
                cur += m.group(0)
                i += len(m.group(0))
                continue
            if depth == 0:
                m = sep_re.match(tex, i)
                if m and cut(m):
                    i = m.end()
                    continue
            m = re.match(r"\\([a-zA-Z]+|.)", tex[i:])
            cur += m.group(0)
            i += len(m.group(0))
            continue
        if c == "{" or (parens and c in "(["):
            depth += 1
        elif c == "}" or (parens and c in ")]"):
            depth -= 1
        elif depth == 0 and not c.isspace() and (not parens or len(cur.strip()) > 6):
            m = sep_re.match(tex, i)
            if m and cut(m):
                i = m.end()
                continue
        cur += c
        i += 1
    pieces.append(cur)
    if depth != 0:
        return [tex]
    return pieces


STYLE_RE = re.compile(r"\\(displaystyle|textstyle|scriptstyle|scriptscriptstyle)(?![a-zA-Z])")


def top_style(tex):
    """The last style switch at brace depth 0 (it lasts to the end of the formula), or None."""
    depth, last, i = 0, None, 0
    while i < len(tex):
        c = tex[i]
        if c == "\\":
            m = re.match(r"\\([a-zA-Z]+|.)", tex[i:])
            if depth == 0 and STYLE_RE.match(m.group(0)):
                last = m.group(0)
            i += len(m.group(0))
            continue
        depth += (c == "{") - (c == "}")
        i += 1
    return last


def carry_style(parts):
    """A style switch such as \\displaystyle lasts to the end of the formula: when the formula is cut into
    pieces, every later piece must start with it too, or its fractions and integrals shrink back."""
    out, style = [], None
    for p in parts:
        if style and not re.match(r"\s*(\{\})?\s*" + STYLE_RE.pattern, p):
            lead = re.match(r"\s*(\{\})?", p).group(0)  # keep the {} that gives a leading sign its spacing
            p = lead + style + " " + p[len(lead):]
        out.append(p)
        style = top_style(p) or style
    return out


def display_fracs(tex):
    """Inline fractions at text size have numerator and denominator at script size, too small to read on a
    screen. Turn \\frac into \\dfrac where it stands in the main line of the formula; inside exponents,
    subscripts, other fractions, environments (cases, matrices) and set braces it stays as it is."""
    out, i, stack, want, env, lr = [], 0, [], [], 0, []
    depth = lambda: len(stack)  # noqa: E731

    def take(kind_if_group=None):
        """The next argument at this depth was consumed: return the kind it was expected as, if any."""
        if want and want[0][1] == depth():
            return want.pop(0)[0]
        return kind_if_group
    while i < len(tex):
        c = tex[i]
        if c.isspace():
            out.append(c)
            i += 1
            continue
        if c == "\\":
            m = re.match(r"\\([a-zA-Z]+|.)", tex[i:])
            tok = m.group(0)
            i += len(tok)
            if tok in ("\\begin", "\\end"):
                env += 1 if tok == "\\begin" else -1
            if tok == "\\left":  # set-builder braces \\left\\{ ... \\right\\}: conditions stay at text size
                lr.append(tex.startswith("\\{", i) or tex.startswith(" \\{", i))
            elif tok == "\\right" and lr:
                lr.pop()
            if tok == "\\frac":
                as_script = bool(want) and want[0] == ("script", depth())
                inside = any(k in ("script", "frac") for k in stack)
                take()
                if not (as_script or inside or env or any(lr)):
                    tok = "\\dfrac"
                want[:0] = [("frac", depth()), ("frac", depth())]
            elif tok in ("\\dfrac", "\\tfrac", "\\binom"):
                take()
                want[:0] = [("frac", depth()), ("frac", depth())]
            elif re.match(r"\\[a-zA-Z]", tok) and tok not in ("\\left", "\\right") or len(tok) == 2:
                take()
            out.append(tok)
            continue
        if c == "{":
            stack.append(take("plain") or "plain")
        elif c == "}":
            if stack:
                stack.pop()
        elif c in "^_":
            want.insert(0, ("script", depth()))
        else:
            take()
        out.append(c)
        i += 1
    return "".join(out)


class Math:
    """Collects formulas; each becomes a placeholder replaced after rendering."""

    def __init__(self):
        self.keys = set()

    def one(self, tex, display):
        k = ("D:" if display else "I:") + re.sub(r"\s+", " ", tex).strip()
        self.keys.add(k)
        return "\x00M" + k + "\x00"

    def __call__(self, tex, display):
        # length of the source without spaces and style switches: long formulas are cut where they may wrap
        size = lambda t: len(re.sub(r"\s+|\\(displaystyle|textstyle)(?![a-zA-Z])", "", t.replace("\\dfrac", "\\frac")))  # noqa: E731
        if display:
            parts = carry_style([p for p in split_top(tex, r"\\qquad|\\quad", drop=True) if p.strip()])
            if len(parts) > 1:
                return '<span class="mxg">' + "".join(self.one(p, True) for p in parts) + "</span>"
            if size(tex) > 46:
                parts = carry_style([p for p in split_top(tex, REL) if p.strip()])
                if len(parts) > 1:
                    return '<span class="mxg rel">' + "".join(self.one(p, True) for p in parts) + "</span>"
            return self.one(tex, True)
        tex = display_fracs(tex)
        if size(tex) > 24:
            parts = [p for p in split_top(tex, REL, after=True) if p.strip()]
            fine = []
            for p in parts:
                fine += ([q for q in split_top(p, r"\+|-", parens=True, after=True) if q.strip()]
                         if size(p) > 30 else [p])
            fine = carry_style(fine)
            if len(fine) > 1:
                return "<wbr>".join(self.one(p, False) for p in fine)
        return self.one(tex, False)


MATH = Math()


def render_math(keys):
    r = subprocess.run(["node", str(ROOT / "tools" / "math.js")], input=json.dumps(sorted(keys)),
                       capture_output=True, text=True, cwd=ROOT)
    if r.returncode:
        sys.exit("tools/math.js failed (run `npm install` in the repository root)\n" + r.stderr)
    data = json.loads(r.stdout)
    if data["errors"]:
        for e in data["errors"]:
            print("TeX error:", e["key"], "->", e["message"], file=sys.stderr)
        sys.exit(f"{len(data['errors'])} formulas do not compile")
    return data


# ---------------------------------------------------------------- inline markup
class Cites:
    """Theory citations of one exercise, numbered in order of first appearance."""

    def __init__(self, lib, where):
        self.lib, self.where, self.order = lib, where, []

    def chip(self, key):
        if key not in self.lib:
            sys.exit(f"{self.where}: unknown theory key [[{key}]]")
        if key not in self.order:
            self.order.append(key)
        n = self.order.index(key) + 1
        return f'<a class="tc" href="#" data-t="{key}"><b>{n}</b>{esc(self.lib[key]["name"])}</a>'


def esc(s):
    return html.escape(s, quote=False)


def inline(s, cites=None):
    parts = MATH_RE.split(s)
    text, maths = [], []
    for i, p in enumerate(parts):
        if i % 2:
            d = p.startswith("$$")
            maths.append(MATH(p[2:-2] if d else p[1:-1], d))
            text.append("\x01%d\x01" % (len(maths) - 1))
        else:
            text.append(esc(p))
    h = "".join(text)
    h = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", h)
    h = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", h)
    if cites is not None:
        h = re.sub(r"\[\[([\w-]+)\]\]([.,;:)]*)", lambda m: (
            '<span class="nb">' + cites.chip(m.group(1)) + m.group(2) + "</span>" if m.group(2) else cites.chip(m.group(1))), h)
    elif "[[" in h:
        sys.exit("theory citation outside an exercise: " + s[:80])

    def glue(m):
        """Punctuation touching an inline formula goes to the same line as it: no '(' left at a line end."""
        pre, body, post = m.group(1), maths[int(m.group(2))], m.group(3)
        if not (pre or post) or body.startswith("<span") or body.startswith("\x00MD:"):
            return pre + body + post
        pieces = body.split("<wbr>")
        if pre:
            pieces[0] = '<span class="nb">' + pre + pieces[0] + "</span>"
        if post:
            pieces[-1] = '<span class="nb">' + pieces[-1] + post + "</span>"
        return "<wbr>".join(pieces)
    return re.sub(r"([(\[\u00ab\u201c]*)\x01(\d+)\x01([.,;:!?)\]\u00bb\u201d]*)", glue, h)


def paras(s, cites=None):
    """Blank lines separate paragraphs; a paragraph made only of $$...$$ stays a display block."""
    out = []
    for p in re.split(r"\n\s*\n", s.strip()):
        p = " ".join(l.strip() for l in p.split("\n"))
        if p:
            out.append("<p>" + inline(p, cites) + "</p>")
    return "".join(out)


# ---------------------------------------------------------------- theory library
def parse_theory(path):
    lib, cur = OrderedDict(), None
    for raw in path.read_text(encoding="utf-8").split("\n"):
        if raw.startswith("#"):
            continue
        m = re.match(r"^@([\w-]+)\s*\|\s*(.+?)\s*\|\s*(\d+\.\d+)\s*$", raw)
        if m:
            cur = lib[m.group(1)] = {"name": m.group(2), "sec": m.group(3), "src": []}
            continue
        if cur is not None:
            cur["src"].append(raw)
    for k, v in lib.items():
        v["html"] = paras("\n".join(v.pop("src")))
    return lib


# ---------------------------------------------------------------- exercises written by hand
KEYS = {"ch", "sec", "k", "src", "t", "Q", "O", "A", "K"}


def parse_exercises(path):
    items, cur, field = [], None, None
    for n, raw in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
        line = raw.rstrip()
        if line.startswith("#"):
            continue
        m = re.match(r"^@(ex|open)\s+(\S+)\s*$", line)
        if m:
            cur = {"block": m.group(1), "id": m.group(2), "opts": [], "steps": [], "check": [],
                   "where": f"{path.name}:{n}"}
            items.append(cur)
            field = None
            continue
        if cur is None:
            continue
        if not line.strip():
            if field == ("A",) and cur["block"] == "open":
                cur["A"] += "\n\n"
            else:
                field = None
            continue
        m = re.match(r"^([A-Za-z]+):\s?(.*)$", line)
        if m and m.group(1) in KEYS:
            key, val = m.group(1), m.group(2)
            if key == "O":
                cur["opts"].append(val)
                field = ("O", len(cur["opts"]) - 1)
            elif key == "K":
                cur["check"].append(val)
                field = ("K", len(cur["check"]) - 1)
            else:
                cur[key] = val
                field = (key,)
            continue
        m = re.match(r"^([+>=!])\s?(.*)$", line)
        if m:
            sym, val = m.group(1), m.group(2)
            if sym == "+":
                cur["steps"].append(val)
                field = ("+", len(cur["steps"]) - 1)
            else:
                name = {">": "idea", "=": "res", "!": "trap"}[sym]
                cur[name] = val
                field = (name,)
            continue
        if field is None:
            sys.exit(f"{path.name}:{n}: stray line: {line[:60]}")
        if field[0] == "O":
            cur["opts"][field[1]] += "\n" + line
        elif field[0] == "K":
            cur["check"][field[1]] += "\n" + line
        elif field[0] == "+":
            cur["steps"][field[1]] += "\n" + line
        else:
            cur[field[0]] = cur.get(field[0], "") + "\n" + line
    return items


def load_generators():
    out = []
    for p in sorted((HERE / "gen").glob("g*.py")):
        spec = importlib.util.spec_from_file_location(p.stem, p)
        mod = importlib.util.module_from_spec(spec)
        sys.path.insert(0, str(HERE / "gen"))
        spec.loader.exec_module(mod)
        for e in mod.exercises():
            e.setdefault("where", p.name)
            e.setdefault("block", "ex")
            out.append(e)
    return out


# ---------------------------------------------------------------- papers (real exams)
MONTHS = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto", "settembre",
          "ottobre", "novembre", "dicembre"]


def paper_of(src):
    """'11 giugno 2025, fila A, n. 7' -> ('2025-06-11-a', '11 giugno 2025, fila A', 7)."""
    m = re.match(r"(esempio )?(\d+ )?(\w+) (\d{4})(?:, fila ([A-Z0-9]))?, n\. (\d+)", src or "")
    if not m:
        return None
    day = int(m.group(2) or 28)
    mon = MONTHS.index(m.group(3)) + 1
    fila = (m.group(5) or "").lower()
    pid = f"{m.group(4)}-{mon:02d}-{day:02d}" + (f"-{fila}" if fila else "")
    label = src.rsplit(", n.", 1)[0]
    return pid, label[0].upper() + label[1:], int(m.group(6))


def big_opt(o):
    """Fractions, integrals and sums in an answer option read better at display size."""
    return re.sub(r"(?<!\$)\$(?!\$)([^$]*?\\(?:frac|int|iint|iiint|oint|sum)[^$]*)\$",
                  lambda m: "$" + ("" if "\\displaystyle" in m.group(1) else "\\displaystyle ") + m.group(1) + "$", o)


# ---------------------------------------------------------------- one exercise -> data
def compile_ex(e, lib):
    where = f"{e.get('where', '?')} [{e['id']}]"
    cites = Cites(lib, where)
    for key in ("ch", "k", "Q", "t"):
        if not str(e.get(key, "")).strip():
            sys.exit(f"{where}: missing {key}")
    ch = int(e["ch"])
    kind = e["k"].strip()
    sec = str(e.get("sec", "")).strip()
    if not re.match(rf"^{ch}\.\d$", sec) or sec not in SECTIONS:
        sys.exit(f"{where}: section {sec!r} does not belong to chapter {ch}")
    d = {"id": e["id"], "ch": ch, "sec": sec, "k": kind, "t": e["t"].strip(), "src": (e.get("src") or "").strip()}
    d["q"] = paras(e["Q"], cites)
    if kind == "mc":
        if len(e["opts"]) not in (4, 5) or e["opts"][-1].strip() != NONE_OPT:
            sys.exit(f"{where}: a multiple choice needs 3 or 4 options + '{NONE_OPT}'")
        d["o"] = [inline(big_opt(" ".join(o.split("\n"))), cites) for o in e["opts"]]
        a = str(e["A"]).strip()
        if len(a) != 1 or not "1" <= a <= str(len(e["opts"])):
            sys.exit(f"{where}: answer must be 1-{len(e['opts'])}")
        d["a"] = int(a)
    elif kind == "vf":
        a = str(e["A"]).strip()
        if a not in ("V", "F"):
            sys.exit(f"{where}: answer must be V or F")
        d["a"] = a
    elif kind == "open":
        d["a"] = paras(e["A"], cites)
        d["kc"] = [inline(c, cites) for c in e["check"]]
        if not d["kc"]:
            sys.exit(f"{where}: open question without checklist")
    else:
        sys.exit(f"{where}: unknown kind {kind}")
    if kind != "open":
        if not e["steps"]:
            sys.exit(f"{where}: no solution steps")
        if not str(e.get("res", "")).strip():
            sys.exit(f"{where}: no result line")
    if e.get("idea"):
        d["idea"] = inline(" ".join(e["idea"].split("\n")), cites)
    d["st"] = [paras(s, cites) for s in e["steps"]]
    if e.get("res"):
        d["res"] = inline(" ".join(e["res"].split("\n")), cites)
    if e.get("trap"):
        d["trap"] = inline(" ".join(e["trap"].split("\n")), cites)
    d["th"] = cites.order
    p = paper_of(d["src"])
    if d["src"] and not p:
        sys.exit(f"{where}: cannot read the source {d['src']!r}")
    if p:
        d["p"], d["pl"], d["n"] = p
    return d


# ---------------------------------------------------------------- formulas -> per-file tables
def bind_math(obj, svg_of):
    """Replace formula placeholders in every string of obj with <!--mN--> and return the table."""
    table, index = [], {}

    def sub(m):
        k = m.group(1)
        if k not in index:
            index[k] = len(table)
            table.append(svg_of[k])
        return f"<!--m{index[k]}-->"

    def walk(x):
        if isinstance(x, str):
            return re.sub(r"\x00M([\s\S]+?)\x00", sub, x)
        if isinstance(x, list):
            return [walk(v) for v in x]
        if isinstance(x, dict):
            return {k: walk(v) for k, v in x.items()}
        return x
    return walk(obj), table


# ---------------------------------------------------------------- study layer (percorsi di studio)
STUDY_FIELDS = ("breve", "t", "liv", "quando", "ricorda", "gem")


def parse_study(path):
    """content/studio-NN.txt. Per ogni punto (sezione) un 'breve'; per ogni caso (un quesito reale scelto tra i
    gemelli) titolo, livello, come si riconosce, il perche' di ciascun passo (~N), da ricordare, quesiti gemelli."""
    puntos, casi = OrderedDict(), OrderedDict()
    sec = cur = fld = None
    for n, raw in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
        line, where = raw.rstrip(), f"{path.name}:{n}"
        if not line.strip() or line.startswith("#"):
            continue
        m = re.match(r"^@(punto|caso)\s+(\S+)\s*$", line)
        if m:
            if m.group(1) == "punto":
                if m.group(2) not in SECTIONS:
                    sys.exit(f"{where}: unknown section {m.group(2)}")
                sec, cur = m.group(2), {"breve": ""}
                if sec in puntos:
                    sys.exit(f"{where}: section {sec} twice")
                puntos[sec] = cur
            else:
                if sec is None:
                    sys.exit(f"{where}: @caso before any @punto")
                if m.group(2) in casi:
                    sys.exit(f"{where}: case {m.group(2)} twice")
                cur = {"id": m.group(2), "sec": sec, "t": "", "liv": "", "quando": "", "n": {}, "ricorda": "", "gem": "", "where": where}
                casi[m.group(2)] = cur
            fld = None
            continue
        if cur is None:
            sys.exit(f"{where}: text before @punto")
        m = re.match(r"^~(\d+)\s+(.*)$", line)
        if m:
            fld = ("n", int(m.group(1)))
            cur["n"][fld[1]] = m.group(2).strip()
            continue
        m = re.match(r"^(\w+):\s*(.*)$", line)
        if m and m.group(1) in STUDY_FIELDS:
            fld = m.group(1)
            cur[fld] = m.group(2).strip()
            continue
        if fld is None:
            sys.exit(f"{where}: cannot read this line: {line[:60]!r}")
        if isinstance(fld, tuple):
            cur["n"][fld[1]] += " " + line.strip()
        else:
            cur[fld] = (cur[fld] + " " + line.strip()).strip()
    return puntos, casi


def attach_study(exs, lib, puntos, casi):
    """Link the study layer to the exercises; return (html for each section, order of cases for each section)."""
    by_id = {d["id"]: d for d in exs}
    problems = []
    covered = set()
    twins_of = {}
    for cid, c in casi.items():
        d = by_id.get(cid)
        if not d or not d.get("p"):
            problems.append(f"{c['where']}: {cid} is not a real exercise")
            continue
        if d["sec"] != c["sec"]:
            problems.append(f"{c['where']}: {cid} is in section {d['sec']}, not {c['sec']}")
        if c["liv"] not in ("1", "2", "3"):
            problems.append(f"{c['where']}: liv must be 1, 2 or 3")
        for k in ("t", "quando", "ricorda"):
            if not c[k]:
                problems.append(f"{c['where']}: {cid} has no '{k}'")
        bad = [k for k in c["n"] if not 1 <= k <= len(d["st"])]
        if bad:
            problems.append(f"{c['where']}: {cid} has {len(d['st'])} steps, notes for {bad}")
        gem = c["gem"].split()
        for g in gem:
            gd = by_id.get(g)
            if not gd or not gd.get("p") or gd["sec"] != c["sec"] or g in casi or g in covered:
                problems.append(f"{c['where']}: bad twin {g}")
        twins_of[cid] = gem
        covered.add(cid)
        covered.update(gem)
    missing = [d["id"] for d in exs if d.get("p") and d["sec"] in puntos and d["id"] not in covered]
    for sec in puntos:
        if not puntos[sec]["breve"]:
            problems.append(f"section {sec}: no 'breve'")
    if problems:
        sys.exit("study layer:\n  " + "\n  ".join(problems[:40]))
    if missing:
        print(f"study layer: {len(missing)} real exercises of described sections are not covered yet:", ", ".join(missing[:12]), file=sys.stderr)
        if os.environ.get("STRICT"):
            sys.exit(1)
    for cid, c in casi.items():
        d = by_id[cid]
        notes = [inline(c["n"][i]) if i in c["n"] else "" for i in range(1, len(d["st"]) + 1)]
        d["sd"] = {"t": inline(c["t"]), "l": int(c["liv"]), "q": inline(c["quando"]), "n": notes,
                   "r": inline(c["ricorda"]), "g": twins_of[cid]}
    html_of = {sec: {"b": inline(p["breve"])} for sec, p in puntos.items()}
    order = defaultdict(list)
    for cid, c in casi.items():
        order[c["sec"]].append([cid] + twins_of[cid])
    # sections without a direct real question: the real questions that use their theory
    uses = defaultdict(list)
    for d in sorted(exs, key=lambda d: (d.get("p", ""), d.get("n", 0)), reverse=True):
        if d.get("p"):
            for sec in {lib[k]["sec"] for k in d["th"]}:
                uses[sec].append(d["id"])
    out = {}
    for sec in puntos:
        out[sec] = {"c": order.get(sec, [])}
        if not out[sec]["c"]:
            out[sec]["u"] = uses.get(sec, [])[:8]
    return html_of, out


def main():
    lib = parse_theory(HERE / "content" / "teoria.txt")
    raw = []
    for p in sorted((HERE / "content").glob("*.txt")):
        if p.name != "teoria.txt" and not p.name.startswith("studio-"):
            raw += parse_exercises(p)
    raw += load_generators()
    seen = set()
    exs = []
    for e in raw:
        if e["id"] in seen:
            sys.exit(f"duplicate id {e['id']} ({e.get('where')})")
        seen.add(e["id"])
        exs.append(compile_ex(e, lib))

    puntos, casi = OrderedDict(), OrderedDict()
    for p in sorted((HERE / "content").glob("studio-*.txt")):
        pu, ca = parse_study(p)
        for k in pu:
            if k in puntos:
                sys.exit(f"section {k} described in two study files")
        puntos.update(pu)
        casi.update(ca)
    pt_html, pt_boot = attach_study(exs, lib, puntos, casi)

    data = render_math(MATH.keys)
    svg_of = {}
    for k, s in data["items"].items():
        if k.startswith("D:"):
            svg_of[k] = ["d", s]
        else:
            va = re.match(r"^<svg style='vertical-align:([-\d.]+ex)'", s)
            svg_of[k] = ["i", va.group(1) if va else "0", s]

    out = DIST / "data"
    out.mkdir(parents=True, exist_ok=True)
    order = {"vf": 0, "mc": 1, "open": 2}
    by_ch = defaultdict(list)
    for d in exs:
        by_ch[d["ch"]].append(d)
    meta = []
    for ch in sorted(by_ch):
        items = sorted(by_ch[ch], key=lambda d: (d["sec"], 0 if d.get("p") else 1, order[d["k"]], d["id"]))
        pts = {sec: v for sec, v in pt_html.items() if int(sec.split(".")[0]) == ch}
        bound, table = bind_math({"x": items, "p": pts}, svg_of)
        blob = json.dumps({"m": table, "x": bound["x"], "p": bound["p"]}, ensure_ascii=True, separators=(",", ":"))
        (out / f"c{ch:02d}.json").write_text(blob)
        for d in items:
            m = {"i": d["id"], "c": ch, "s": d["sec"], "k": d["k"], "t": d["t"]}
            if d.get("p"):
                m.update(p=d["p"], n=d["n"])
            meta.append(m)
    theory = {k: {"n": v["name"], "s": v["sec"], "h": v["html"]} for k, v in lib.items()}
    theory_b, table = bind_math(theory, svg_of)
    (out / "teoria.json").write_text(json.dumps({"m": table, "x": theory_b}, ensure_ascii=True, separators=(",", ":")))

    papers = OrderedDict()
    for d in sorted(exs, key=lambda d: (d.get("p", ""), d.get("n", 0))):
        if d.get("p"):
            papers.setdefault(d["p"], {"id": d["p"], "l": d["pl"], "q": [], "nn": []})
            papers[d["p"]]["q"].append(d["id"])
            papers[d["p"]]["nn"].append(d["n"])
    rules = json.loads((HERE / "content" / "prove.json").read_text(encoding="utf-8"))
    for pid, p in papers.items():
        if p.pop("nn") != list(range(1, len(p["q"]) + 1)):
            sys.exit(f"paper {pid}: questions are not numbered 1..{len(p['q'])}")
        key = rules["date"].get(pid) or rules["date"].get(pid[:10])
        if not key:
            sys.exit(f"paper {pid}: no rules in prove.json")
        p["r"] = rules["regole"][key]
        if rules["svolg"].get(pid) or rules["svolg"].get(pid[:10]):
            p["sv"] = rules["svolg"].get(pid) or rules["svolg"][pid[:10]]
        if rules.get("note", {}).get(pid):
            p["nt"] = rules["note"][pid]
    sections = sorted({(d["ch"], d["sec"]) for d in exs})
    used = defaultdict(int)
    for d in exs:
        for k in d["th"]:
            used[k] += 1
    unused = [k for k in lib if not used[k]]

    paths = "".join(f'<path id="{k}" d="{v}"/>' for k, v in data["glyphs"].items())
    glyphs = ('<svg id="mj-glyphs" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false" '
              'style="position:absolute;width:0;height:0;overflow:hidden"><defs>' + paths + "</defs></svg>")
    boot = {"chapters": CHAPTERS, "meta": meta, "papers": list(papers.values()), "tok": data["tokens"],
            "st": SECTIONS, "rules": rules["regole"], "pt": pt_boot}
    page = (HERE / "page.html").read_text(encoding="utf-8")
    css = (HERE / "style.css").read_text(encoding="utf-8")
    js = (HERE / "app.js").read_text(encoding="utf-8")
    page = (page.replace("/*@CSS@*/", css_ascii(css))
                .replace("<!--@GLYPHS@-->", glyphs)
                .replace("/*@BOOT@*/", "var BOOT=" + json.dumps(boot, ensure_ascii=True, separators=(",", ":")).replace("<", "\\u003c") + ";")
                .replace("/*@JS@*/", js_ascii(js)))
    page = html_ascii(page)
    if re.search(r"[^\x00-\x7f]", page):
        sys.exit("non-ASCII output")
    (DIST / "esercizi.html").write_text(page)
    full = ('<!doctype html>\n<html lang="it">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n</head>\n<body>\n'
            + page + "\n</body>\n</html>\n")
    (DIST / "index.html").write_text(full)

    kinds = defaultdict(int)
    for d in exs:
        kinds[d["k"]] += 1
    sizes = sum(f.stat().st_size for f in out.glob("*.json")) // 1024
    print(f"built esercizi/dist: {len(exs)} esercizi ({dict(kinds)}), {len(papers)} prove reali, "
          f"{len(MATH.keys)} formule, page {len(page)//1024} KB, data {sizes} KB")
    per = defaultdict(lambda: [0, 0])
    for d in exs:
        per[d["ch"]][0 if d.get("p") else 1] += 1
    print("per capitolo (reali, nuovi):", {c: tuple(v) for c, v in sorted(per.items())})
    if unused:
        print("enunciati mai citati:", ", ".join(unused))


if __name__ == "__main__":
    main()
