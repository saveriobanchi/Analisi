#!/usr/bin/env python3
"""Build the theory guide (guida/) into one self-contained HTML page.

  guida/content/NN-*.md   chapters, in a small Markdown dialect (see README in this folder)
  guida/figures.py        SVG figures, referenced with :::fig name
  guida/page.html         template; guida/style.css and guida/app.js are inlined

Outputs guida/dist/index.html (full document) and guida/dist/guida.html (for claude.ai Artifacts).
Formulas are rendered to SVG with ../tools/math.js (run `npm install` in the repository root once).
The output is pure ASCII.
"""
import html, json, pathlib, re, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import figures  # noqa: E402

MATH_RE = re.compile(r"(\$\$[\s\S]+?\$\$|\$[^$\n]+?\$)")


def math_key(tex, display):
    return ("D:" if display else "I:") + re.sub(r"\s+", " ", tex).strip()


# ---------------------------------------------------------------- ASCII escapes
def _units(ch):
    b = ch.encode("utf-16-be")
    return [int.from_bytes(b[i:i + 2], "big") for i in range(0, len(b), 2)]


def js_ascii(s):
    return re.sub(r"[^\x00-\x7f]", lambda m: "".join("\\u%04x" % u for u in _units(m.group())), s)


def css_ascii(s):
    return re.sub(r"[^\x00-\x7f]", lambda m: "\\%x " % ord(m.group()), s)


def html_ascii(s):
    return re.sub(r"[^\x00-\x7f]", lambda m: "&#x%x;" % ord(m.group()), s)


# ---------------------------------------------------------------- inline markup
class Ctx:
    def __init__(self):
        self.keys = set()
        self.svg = {}

    def one(self, tex, display):
        k = math_key(tex, display)
        self.keys.add(k)
        return "\x00M" + k + "\x00"          # placeholder, replaced after rendering

    def math(self, tex, display):
        """A long formula is cut at its natural joints so that it can wrap on a phone:
        display formulas at top-level \\qquad / \\quad (each piece stays a display formula, side by side
        when there is room), inline formulas after top-level relation signs."""
        size = lambda t: len(re.sub(r"\s+", "", t))
        if display:
            parts = [p for p in split_top(tex, r"\\qquad|\\quad", drop=True) if p.strip()]
            if len(parts) > 1:
                return '<span class="mxg">' + "".join(self.one(p, True) for p in parts) + "</span>"
            if size(tex) > 50:
                parts = [p for p in split_top(tex, REL) if p.strip()]
                if len(parts) > 1:
                    return '<span class="mxg rel">' + "".join(self.one(p, True) for p in parts) + "</span>"
            return self.one(tex, True)
        if size(tex) > 26:
            parts = [p for p in split_top(tex, REL, after=True) if p.strip()]
            fine = []
            for p in parts:
                fine += [q for q in split_top(p, r"\+|-", parens=True, after=True) if q.strip()] if size(p) > 34 else [p]
            if len(fine) > 1:
                return "<wbr>".join(self.one(p, False) for p in fine)
        return self.one(tex, False)


REL = r"=|\\le(?![a-zA-Z])|\\ge(?![a-zA-Z])|\\leq(?![a-zA-Z])|\\geq(?![a-zA-Z])|<|>|\\ne(?![a-zA-Z])|\\sim(?![a-zA-Z])|\\Rightarrow|\\iff|\\approx"


def split_top(tex, sep, drop=False, parens=False, after=False):
    """Split TeX at top-level matches of `sep` (outside braces, \\left..\\right and environments).
    With drop the separator disappears; otherwise it starts the next piece, preceded by {} so that
    TeX keeps the spacing of a relation. With after it ends the previous piece instead (followed by {}):
    inline text breaks after a sign, display formulas before it."""
    pieces, cur, depth, i = [], "", 0, 0
    sep_re = re.compile(sep)

    def cut(m):
        nonlocal cur
        if drop:
            pieces.append(cur)
            cur = ""
        elif after:
            if not cur.strip():
                return False            # a leading sign (unary minus) stays with what follows
            pieces.append(cur + m.group(0) + "{}")
            cur = ""
        else:
            pieces.append(cur)
            cur = "{}" + m.group(0)
        return True
    while i < len(tex):
        c = tex[i]
        if c == "\\":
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


def esc(s):
    return html.escape(s, quote=False)


def inline(s, ctx):
    # formulas become opaque tokens first, so bold/italic/links may contain them
    parts = MATH_RE.split(s)
    text, maths = [], []
    for i, p in enumerate(parts):
        if i % 2:
            d = p.startswith("$$")
            maths.append(ctx.math(p[2:-2] if d else p[1:-1], d))
            text.append("\x01%d\x01" % (len(maths) - 1))
        else:
            text.append(esc(p))
    h = "".join(text)
    h = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", h)
    h = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", h)
    h = re.sub(r"\[([^\]]+)\]\((#[\w-]+)\)", r'<a href="\2">\1</a>', h)
    return re.sub(r"\x01(\d+)\x01", lambda m: maths[int(m.group(1))], h)


# ---------------------------------------------------------------- blocks
BOX = {
    "def": ("Definizione", "def"),
    "thm": ("Teorema", "thm"),
    "ex": ("Esempio", "ex"),
    "exam": ("All\u2019esame", "exam"),
}
PORTAL = "https://claude.ai/artifact/6wdv2iHeqEXoFAPd8o5tWR"


def blocks(lines, ctx):
    """Parse a list of lines into HTML."""
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        h = re.match(r"^(#{1,3})\s+(.+)$", line)
        if h:                                   # headings (front and back matter only)
            lvl = len(h.group(1)) + 1
            out.append(f"<h{lvl}>{inline(h.group(2), ctx)}</h{lvl}>")
            i += 1
            continue
        m = re.match(r"^:::(\w+)\s*(.*)$", line)
        if m:                                   # box until the matching ':::'
            kind, head = m.group(1), m.group(2).strip()
            depth, j, body = 1, i + 1, []
            while j < len(lines):
                if re.match(r"^:::\w", lines[j]):
                    depth += 1
                elif lines[j].strip() == ":::":
                    depth -= 1
                    if depth == 0:
                        break
                body.append(lines[j])
                j += 1
            out.append(box(kind, head, body, ctx))
            i = j + 1
            continue
        if line.startswith("|"):                # table
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            out.append(table(rows, ctx))
            continue
        if re.match(r"^\s*-\s", line):          # bullet list
            items = []
            while i < len(lines) and (re.match(r"^\s*-\s", lines[i]) or (lines[i].startswith("  ") and lines[i].strip())):
                if re.match(r"^\s*-\s", lines[i]):
                    items.append(re.sub(r"^\s*-\s", "", lines[i]))
                else:
                    items[-1] += " " + lines[i].strip()
                i += 1
            out.append("<ul>" + "".join(f"<li>{inline(t, ctx)}</li>" for t in items) + "</ul>")
            continue
        if re.match(r"^\d+\.\s", line):         # numbered list = a sequence of steps
            items = []
            while i < len(lines) and (re.match(r"^\d+\.\s", lines[i]) or (lines[i].startswith("  ") and lines[i].strip())):
                if re.match(r"^\d+\.\s", lines[i]):
                    items.append(re.sub(r"^\d+\.\s", "", lines[i]))
                else:
                    items[-1] += " " + lines[i].strip()
                i += 1
            out.append('<ol class="steps">' + "".join(f"<li>{inline(t, ctx)}</li>" for t in items) + "</ol>")
            continue
        if line.startswith("+ ") or line.startswith("= "):   # worked steps of an example
            steps, ans = [], None
            while i < len(lines) and (lines[i].startswith("+ ") or lines[i].startswith("= ") or (lines[i].startswith("  ") and lines[i].strip())):
                L = lines[i]
                if L.startswith("+ "):
                    steps.append(L[2:])
                elif L.startswith("= "):
                    ans = L[2:]
                elif ans is not None:
                    ans += "\n" + L.strip()
                else:
                    steps[-1] += "\n" + L.strip()
                i += 1
            h = '<ol class="work">' + "".join(f"<li>{inline(t, ctx)}</li>" for t in steps) + "</ol>"
            if ans:
                h += f'<p class="result">{inline(ans, ctx)}</p>'
            out.append(h)
            continue
        para = []                               # paragraph (display math may span lines)
        while i < len(lines) and lines[i].strip() and not re.match(r"^(:::|\||\s*-\s|\d+\.\s|\+ |= )", lines[i]):
            para.append(lines[i])
            i += 1
        text = "\n".join(para)
        if re.fullmatch(r"\s*\$\$[\s\S]+?\$\$\s*", text):
            out.append('<div class="eq">' + inline(text.strip(), ctx) + "</div>")
        else:
            out.append("<p>" + inline(text, ctx) + "</p>")
    return "\n".join(out)


def table(rows, ctx):
    head, body = rows[0], rows[1:]
    two = len(head) <= 2
    th = "".join(f"<th>{inline(h, ctx)}</th>" for h in head)
    trs = []
    for r in body:
        tds = []
        for j, c in enumerate(r):
            lab = f'<span class="tl">{inline(head[j], ctx)}</span>' if j and not two and j < len(head) else ""
            tds.append(f"<td>{lab}{inline(c, ctx)}</td>")
        trs.append("<tr>" + "".join(tds) + "</tr>")
    return f'<div class="tw"><table class="{"two" if two else ""}"><thead><tr>{th}</tr></thead><tbody>{"".join(trs)}</tbody></table></div>'


def box(kind, head, body, ctx):
    if kind == "fig":
        name = head.split()[0]
        cap = blocks(body, ctx) if body else ""
        return f'<figure class="fig fig-{name}">{figures.get(name)}{f"<figcaption>{cap}</figcaption>" if cap else ""}</figure>'
    if kind not in BOX:
        sys.exit(f"unknown block :::{kind} (allowed: {', '.join(BOX)}, fig)")
    label, cls = BOX[kind]
    theory = "[teoria]" in head
    head = head.replace("[teoria]", "").strip()
    tag = '<span class="tag">domanda di teoria</span>' if theory else ""
    title = f'<span class="bt">{inline(head, ctx)}</span>' if head else ""
    return (f'<div class="blk {cls}"><p class="bh"><span class="bl">{label}</span>{title}{tag}</p>'
            f'{blocks(body, ctx)}</div>')


# ---------------------------------------------------------------- chapters
def parse_chapter(path, ctx):
    txt = path.read_text()
    m = re.match(r"^---\n([\s\S]+?)\n---\n", txt)
    meta = dict(re.findall(r"^(\w+):\s*(.*)$", m.group(1), re.M))
    body = txt[m.end():].split("\n")
    n = int(meta["n"])
    sections, cur, chunks = [], None, []
    pre = []
    for line in body:
        h = re.match(r"^##\s+(\d+\.\d+)\s+(.+)$", line)
        if h:
            if cur:
                cur["lines"] = chunks
            cur = {"num": h.group(1), "title": h.group(2).strip()}
            sections.append(cur)
            chunks = []
            continue
        (chunks if cur else pre).append(line)
    if cur:
        cur["lines"] = chunks
    secs_html = []
    for s in sections:
        sid = "s-" + s["num"].replace(".", "-")
        s["id"] = sid
        secs_html.append(f'<section class="sec" id="{sid}"><h3><span class="sn">{s["num"]}</span> {inline(s["title"], ctx)}</h3>{blocks(s["lines"], ctx)}</section>')
    weight = meta.get("weight", "").replace(".", ",")
    meta_line = f'<p class="ch-meta">All&rsquo;esame: in media {weight} quesiti per prova su questo capitolo.</p>' if weight else ""
    head = f'''<header class="ch-head">
  <div class="ch-num" aria-hidden="true">{n}</div>
  <div class="ch-ttl"><h2><span class="vh">Capitolo {n}. </span>{inline(meta["title"], ctx)}</h2>
  <p class="ch-lead">{inline(meta.get("lead", ""), ctx)}</p>{meta_line}</div>
</header>'''
    intro = blocks(pre, ctx)
    end = (f'<div class="ch-end"><button type="button" class="done-btn" data-done="{n}" aria-pressed="false">Segna il capitolo come letto</button>'
           f'<a href="{PORTAL}#capitolo-{n}" target="_blank" rel="noopener">Esercizi del capitolo {n}</a>'
           f'<a href="{"#cap-" + str(n + 1) if n < 10 else "#teoria"}">{"Capitolo " + str(n + 1) if n < 10 else "Le domande di teoria"}</a></div>')
    html_ = f'<article class="chapter" id="cap-{n}" data-ch="{n}">{head}{intro}{"".join(secs_html)}{end}</article>'
    return {"n": n, "meta": meta, "sections": sections, "html": html_}


def nav_html(chs, ctx):
    items = []
    for c in chs:
        subs = "".join(f'<li><a href="#{s["id"]}"><span>{s["num"]}</span>{inline(s["title"], ctx)}</a></li>' for s in c["sections"])
        items.append(f'<li class="nc" data-ch="{c["n"]}"><a class="nch" href="#cap-{c["n"]}"><b>{c["n"]}</b><span>{inline(c["meta"]["short"], ctx)}</span></a><ol>{subs}</ol></li>')
    return '<ol class="toc">' + "".join(items) + '<li class="nc" data-ch="0"><a class="nch q" href="#teoria"><b></b><span>Domande di teoria</span></a></li></ol>'


# ---------------------------------------------------------------- math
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
    tok = data["tokens"]
    svg = {}
    for k, s in data["items"].items():
        full = re.sub(r"[~\[\]{}|]", lambda m: tok[m.group()], s)
        if k.startswith("D:"):
            svg[k] = f'<span class="mxd">{full}</span>'
        else:
            va = re.match(r"^<svg style='vertical-align:([-\d.]+ex)'", s)
            svg[k] = f'<span class="mx" style="vertical-align:{va.group(1) if va else 0}">{full}</span>'
    paths = "".join(f'<path id="{k}" d="{v}"/>' for k, v in data["glyphs"].items())
    defs = ('<svg id="mj-glyphs" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false" '
            'style="position:absolute;width:0;height:0;overflow:hidden"><defs>' + paths + "</defs></svg>")
    return svg, defs


def main():
    ctx = Ctx()
    only = [int(c) for c in sys.argv[1:]]          # preview: build only these chapters
    chs = [parse_chapter(p, ctx) for p in sorted((HERE / "content").glob("[0-9][0-9]-*.md"))
           if not only or int(p.name[:2]) in only]
    chs.sort(key=lambda c: c["n"])
    extra = {}
    for p in sorted((HERE / "content").glob("_*.md")):          # front and back matter
        extra[p.stem[1:]] = blocks(p.read_text().split("\n"), ctx)
    route = figures.route([(c["n"], c["meta"].get("map", c["meta"]["short"]), float(c["meta"].get("weight", 0) or 0), c["meta"].get("family", "")) for c in chs])
    page = (HERE / "page.html").read_text()
    page = (page.replace("<!--@NAV@-->", nav_html(chs, ctx))
                .replace("<!--@ROUTE@-->", route)
                .replace("<!--@INTRO@-->", extra.get("intro", ""))
                .replace("<!--@CHAPTERS@-->", "\n".join(c["html"] for c in chs))
                .replace("<!--@THEORY@-->", extra.get("teoria", "")))
    svg, defs = render_math(ctx.keys)
    page = re.sub(r"\x00M([\s\S]+?)\x00", lambda m: svg[m.group(1)], page)
    page = page.replace("<!--@GLYPHS@-->", defs)
    css = css_ascii((HERE / "style.css").read_text())
    js = js_ascii((HERE / "app.js").read_text())
    if "</script" in js.lower():
        sys.exit("JS contains </script")
    page = html_ascii(page).replace("/*@CSS@*/", css).replace("/*@JS@*/", js)
    if not page.isascii():
        sys.exit("output is not ASCII")
    dist = HERE / "dist"
    dist.mkdir(exist_ok=True)
    (dist / "guida.html").write_text(page)
    full = ('<!doctype html>\n<html lang="it">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n</head>\n<body>\n'
            + page + "\n</body>\n</html>\n")
    (dist / "index.html").write_text(full)
    words = len(re.findall(r"\w+", re.sub(r"<[^>]+>", " ", re.sub(r"<svg[\s\S]*?</svg>", " ", "".join(c["html"] for c in chs)))))
    print(f"built guida/dist ({len(page.encode()) / 1024:.0f} KB, {len(chs)} chapters, {len(ctx.keys)} formulas, ~{words} words)")


if __name__ == "__main__":
    main()
