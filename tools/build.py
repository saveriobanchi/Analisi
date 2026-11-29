#!/usr/bin/env python3
"""Build Monte Analisi into one self-contained HTML file.

Outputs:
  dist/index.html     full document (open locally or serve with GitHub Pages)
  dist/artifact.html  same page without <!doctype>/<html>/<head>/<body> wrappers,
                      as required by claude.ai Artifacts (they add the skeleton).

Formulas are rendered to SVG here (tools/math.js, needs `npm install` once), so the page loads no math
library and shows every symbol even offline. The output is pure ASCII: every other character is written
as an escape, so the page reads the same whatever encoding the viewer assumes.
"""
import json, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
DIST = ROOT / "dist"

CSS_FILES = ["css/app.css"]
JS_FILES = ["js/core.js", "js/plot.js", "js/map.js", "js/quiz.js", "js/labs.js", "js/views.js", "js/main.js"]

# same delimiters as inline() in core.js
MATH_RE = re.compile(r"(\$\$[\s\S]+?\$\$|\$[^$\n]+?\$)")
# TeX kept in JS string literals (the Fubini lab): tex: '...'
JS_TEX_RE = re.compile(r"\btex:\s*'((?:[^'\\]|\\.)*)'")


def math_key(tex, display):
    return ("D:" if display else "I:") + re.sub(r"\s+", " ", tex).strip()


# ---------------------------------------------------------------- ASCII escapes, one per context
def _units(ch):
    b = ch.encode("utf-16-be")
    return [int.from_bytes(b[i:i + 2], "big") for i in range(0, len(b), 2)]


def js_ascii(s):
    return re.sub(r"[^\x00-\x7f]", lambda m: "".join("\\u%04x" % u for u in _units(m.group())), s)


def css_ascii(s):
    return re.sub(r"[^\x00-\x7f]", lambda m: "\\%x " % ord(m.group()), s)


def html_ascii(s):
    return re.sub(r"[^\x00-\x7f]", lambda m: "&#x%x;" % ord(m.group()), s)


# ---------------------------------------------------------------- parts
def icon_sprite():
    out = []
    for f in sorted((ROOT / "assets" / "icons").glob("*.svg")):
        s = f.read_text()
        vb = re.search(r'viewBox="([^"]+)"', s).group(1)
        inner = re.sub(r"^<svg[^>]*>|</svg>\s*$", "", s.strip())
        out.append(f'<symbol id="i-{f.stem}" viewBox="{vb}">{inner}</symbol>')
    return '<svg xmlns="http://www.w3.org/2000/svg" style="display:none" aria-hidden="true">' + "".join(out) + "</svg>"


def content_files():
    return sorted((SRC / "content").glob("ch*.txt"))


def content_blocks():
    out = []
    for f in content_files():
        txt = f.read_text()
        if "</script" in txt.lower():
            sys.exit(f"{f.name}: contains </script")
        if "&#x" in txt:
            sys.exit(f"{f.name}: contains '&#x', reserved for the ASCII escapes")
        # loadContent() turns &#xHH; back into the character
        out.append(f'<script type="text/plain" class="chapter-src" data-file="{f.stem}">\n{html_ascii(txt)}\n</script>')
    return "\n".join(out)


def collect_math(js):
    keys = set()
    for f in content_files():
        for m in MATH_RE.findall(f.read_text()):
            display = m.startswith("$$")
            keys.add(math_key(m[2:-2] if display else m[1:-1], display))
    for m in JS_TEX_RE.finditer(js):
        keys.add(math_key(re.sub(r"\\(.)", r"\1", m.group(1)), True))
    return sorted(keys)


def render_math(keys):
    try:
        r = subprocess.run(["node", str(ROOT / "tools" / "math.js")], input=json.dumps(keys),
                           capture_output=True, text=True, cwd=ROOT)
    except FileNotFoundError:
        sys.exit("node is required to render the formulas")
    if r.returncode:
        sys.exit("tools/math.js failed (did you run `npm install`?)\n" + r.stderr)
    data = json.loads(r.stdout)
    if data["errors"]:
        for e in data["errors"]:
            print("TeX error:", e["key"], "->", e["message"], file=sys.stderr)
        sys.exit(f"{len(data['errors'])} formulas do not compile")
    return data


def math_parts(data):
    paths = "".join(f'<path id="{k}" d="{v}"/>' for k, v in data["glyphs"].items())
    defs = ('<svg id="mj-glyphs" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false" '
            'style="position:absolute;width:0;height:0;overflow:hidden"><defs>' + paths + "</defs></svg>")
    db = json.dumps({"t": data["tokens"], "f": data["items"]}, ensure_ascii=True, separators=(",", ":"))
    db = db.replace("</", "<\\/")
    return defs + '\n<script type="application/json" id="math-db">' + db + "</script>"


def main():
    tpl = (SRC / "index.html").read_text()
    css = "\n".join((SRC / p).read_text() for p in CSS_FILES)
    js = "\n;\n".join((SRC / p).read_text() for p in JS_FILES)
    if "</script" in js.lower():
        sys.exit("JS contains </script")
    keys = collect_math(js)
    data = render_math(keys)
    page = (html_ascii(tpl).replace("/*@CSS@*/", css_ascii(css))
            .replace("<!--@ICONS@-->", icon_sprite())
            .replace("<!--@MATH@-->", math_parts(data))
            .replace("<!--@CONTENT@-->", content_blocks())
            .replace("/*@JS@*/", js_ascii(js)))
    if not page.isascii():
        sys.exit("output is not pure ASCII")
    DIST.mkdir(exist_ok=True)
    full = ("<!doctype html>\n<html lang=\"it\">\n<head>\n<meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1,viewport-fit=cover\">\n"
            "</head>\n<body>\n" + page + "\n</body>\n</html>\n")
    (DIST / "index.html").write_text(full)
    (DIST / "artifact.html").write_text(page)
    kb = len(page.encode()) / 1024
    print(f"built dist/index.html and dist/artifact.html ({kb:.0f} KB, {len(keys)} formulas, "
          f"{len(data['glyphs'])} glyphs)")


if __name__ == "__main__":
    main()
