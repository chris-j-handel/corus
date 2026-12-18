"""v451 reader · the artboard page of the bare frames' drawings: words, shapes, the page and its picture.

A maker builds a Board, lays its words and its shapes, and calls `finish`: the page is written as html, its words are
read for the released words and for the word set aside outside italics, and the picture is made from the page by a
headless Chrome at one pixel a pixel. No picture is made with a released word or with an is-not of its check.

Do no harm: it writes the page and the picture at the paths given, in this session's folder, and in no other file.
"""
import html as _html, os, re, shutil, subprocess, tempfile

INK, GREY, SLATE, PALE, LINE = "#1f2430", "#4a5160", "#7b8494", "#eef0f5", "#c9ced8"
ACCENT = "#c2410c"
SANS = "font-family: Inter, 'Inter Display', system-ui, sans-serif"


def esc(t):
    """Words with <i>…</i> kept as italics and all else escaped."""
    parts = re.split(r"(<i>|</i>|<br>|<b>|</b>)", t)
    return "".join(p if p in ("<i>", "</i>", "<br>", "<b>", "</b>") else _html.escape(p, quote=False) for p in parts)


class Board:
    def __init__(self, w, h):
        self.w, self.h, self.shapes, self.words, self.plain = w, h, [], [], []

    # ---------- words ----------
    def text(self, x, y, w, t, size=14, weight=400, color=INK, align="left", lh=None, italic=False):
        lh = lh or round(size * 1.4)
        style = (f"position:absolute; left:{x:.0f}px; top:{y:.0f}px; width:{w:.0f}px; line-height:{lh}px; {SANS}; "
                 f"font-size:{size}px; font-weight:{weight}; color:{color}; text-align:{align};"
                 + (" font-style:italic;" if italic else ""))
        self.words.append(f'<div style="{style}">{esc(t)}</div>')
        self.plain.append(("<i>" + t + "</i>") if italic else t)

    # ---------- shapes ----------
    def svg(self, s):
        self.shapes.append(s)

    def line(self, x1, y1, x2, y2, color=INK, width=2, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.svg(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{width}"{d} stroke-linecap="round"/>')

    def arrow(self, x1, y1, x2, y2, color=INK, width=2, dash=None, head=11, hollow=False):
        import math
        a = math.atan2(y2 - y1, x2 - x1)
        bx, by = x2 - head * math.cos(a), y2 - head * math.sin(a)
        self.line(x1, y1, bx, by, color, width, dash)
        p1 = (x2, y2)
        p2 = (bx + head * 0.5 * math.sin(a), by - head * 0.5 * math.cos(a))
        p3 = (bx - head * 0.5 * math.sin(a), by + head * 0.5 * math.cos(a))
        fill = "#ffffff" if hollow else color
        self.svg(f'<polygon points="{p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} {p3[0]:.1f},{p3[1]:.1f}" '
                 f'fill="{fill}" stroke="{color}" stroke-width="{1.5 if hollow else 1}" stroke-linejoin="round"/>')

    def curve(self, x1, y1, cx, cy, x2, y2, color=INK, width=2, dash=None, head=10):
        """A quadratic curve with a head at its end."""
        import math
        d = f' stroke-dasharray="{dash}"' if dash else ""
        a = math.atan2(y2 - cy, x2 - cx)
        bx, by = x2 - head * math.cos(a), y2 - head * math.sin(a)
        self.svg(f'<path d="M{x1:.1f},{y1:.1f} Q{cx:.1f},{cy:.1f} {bx:.1f},{by:.1f}" fill="none" stroke="{color}" stroke-width="{width}"{d} stroke-linecap="round"/>')
        p2 = (bx + head * 0.5 * math.sin(a), by - head * 0.5 * math.cos(a))
        p3 = (bx - head * 0.5 * math.sin(a), by + head * 0.5 * math.cos(a))
        self.svg(f'<polygon points="{x2:.1f},{y2:.1f} {p2[0]:.1f},{p2[1]:.1f} {p3[0]:.1f},{p3[1]:.1f}" fill="{color}" stroke="{color}" stroke-width="1"/>')

    def circle(self, cx, cy, r, stroke=INK, width=2, fill="none", dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.svg(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"{d}/>')

    def rect(self, x, y, w, h, stroke=INK, width=1.5, fill="none", rx=3, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.svg(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"{d}/>')

    def wires(self, x, y, on, w=64, h=14, gap=6, color=INK):
        """Wires as bars, the first wire on top; a wire on is filled."""
        for i, o in enumerate(on):
            self.rect(x, y + i * (h + gap), w, h, stroke=color if o else "#8a92a2", width=1.5, fill=color if o else "#ffffff", rx=3)

    # ---------- the page ----------
    def page(self, title, aria):
        svg = (f'<svg role="img" aria-label="{_html.escape(aria)}" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}" '
               f'style="position:absolute; left:0; top:0">' + "".join(self.shapes) + "</svg>")
        return ('<!doctype html><html><head><meta charset="utf-8"><title>' + _html.escape(title) + '</title>'
                '<style>body{margin:0;background:#ffffff}</style></head><body>'
                f'<div style="position:relative; width:{self.w}px; height:{self.h}px; overflow:hidden; background:#ffffff">'
                + svg + "\n" + "\n".join(self.words) + "</div></body></html>")


def released(root):
    p = os.path.join(root, "kits", "Living_File_Registry_TWENTY-SIX_Improving_Kit", "released_words.txt")
    return [w.strip() for w in open(p, encoding="utf-8") if w.strip() and not w.startswith("#")]


def words_outside_italics(t):
    return re.sub(r"<i>.*?</i>", " ", t, flags=re.S)


def word_check(board, root):
    """The released words and the word set aside, outside italics, at none of the board's words."""
    rel = re.compile(r"\b(" + "|".join(map(re.escape, released(root))) + r")\b", re.I)
    found = []
    for t in board.plain:
        s = words_outside_italics(t).replace("<br>", " ")
        for m in rel.finditer(s): found.append((m.group(1), t[:80]))
        if re.search(r"\bnothing\b", s, re.I): found.append(("nothing", t[:80]))
        if re.search(r"no-thing", s, re.I): found.append(("no-thing outside the origin sentence", t[:80]))
    return found


def chrome():
    for c in ("google-chrome", "chromium", "chromium-browser"):
        if shutil.which(c): return shutil.which(c)
    return None


def finish(board, title, aria, html_path, png_path, root):
    bad = word_check(board, root)
    assert not bad, f"released words at the drawing's words: {bad}"
    page = board.page(title, aria)
    os.makedirs(os.path.dirname(html_path), exist_ok=True); os.makedirs(os.path.dirname(png_path), exist_ok=True)
    open(html_path, "w", encoding="utf-8").write(page)
    c = chrome()
    if not c:
        print("no Chrome here: the page is written and the picture is not made"); return page
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "p.png")
        subprocess.run([c, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        f"--window-size={board.w},{board.h}", f"--screenshot={out}", "file://" + os.path.abspath(html_path)],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120, check=True)
        shutil.copyfile(out, png_path)
    print(len(page), "bytes of page;", os.path.getsize(png_path), "bytes of picture")
    return page
