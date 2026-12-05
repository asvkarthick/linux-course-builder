#!/usr/bin/env python3
"""btrfs course block diagrams (SVG). Run: python3 make_diagrams.py"""
from html import escape
import os

OUT = os.path.dirname(os.path.abspath(__file__))

C = {
    "user": ("#e8f0fe", "#1a56db"),
    "kern": ("#fff1e0", "#c2570c"),
    "shm": ("#f3e8ff", "#7e22ce"),
    "ok": ("#e7f6ec", "#15803d"),
    "bad": ("#fde8e8", "#b91c1c"),
    "gray": ("#f3f4f6", "#4b5563"),
    "dev": ("#ecfeff", "#0e7490"),
}

STYLE = """<style>
text{font-family:'Segoe UI',Helvetica,Arial,sans-serif;fill:#1f2937}
.t{font-size:13px}.s{font-size:11px}.h{font-size:16px;font-weight:700}
.b{font-weight:600}.m{font-family:'DejaVu Sans Mono',Consolas,monospace;font-size:11.5px}
.ttl{font-size:19px;font-weight:700}
</style>"""


class SVG:
    def __init__(self, w, h, title):
        self.w, self.h = w, h
        self.parts = []
        self.title = title
        self.text(w / 2, 28, title, cls="ttl", anchor="middle")

    def rect(self, x, y, w, h, kind="gray", rx=8, dash=False, sw=1.6):
        fill, stroke = C[kind]
        d = ' stroke-dasharray="6 4"' if dash else ""
        self.parts.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def text(self, x, y, s, cls="t", anchor="start", color=None, weight=None):
        st = f' fill="{color}"' if color else ""
        st += f' font-weight="{weight}"' if weight else ""
        self.parts.append(f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}"{st}>{escape(s)}</text>')

    def box(self, x, y, w, h, lines, kind="gray", cls="t", dash=False, bold_first=True):
        self.rect(x, y, w, h, kind, dash=dash)
        n = len(lines)
        lh = 16 if cls != "m" else 15
        y0 = y + h / 2 - (n - 1) * lh / 2 + 4.5
        for i, ln in enumerate(lines):
            c = cls + (" b" if (i == 0 and bold_first and n > 1) else "")
            self.text(x + w / 2, y0 + i * lh, ln, cls=c, anchor="middle")

    def arrow(self, x1, y1, x2, y2, label=None, color="#374151", dash=False, lx=None, ly=None,
              anchor="middle", lcls="s"):
        d = ' stroke-dasharray="5 4"' if dash else ""
        mid = f"a{abs(hash(color)) % 100000}"
        self.parts.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="1.7"{d} marker-end="url(#{mid})"/>')
        self.markers.add((mid, color))
        if label:
            self.text(lx if lx is not None else (x1 + x2) / 2 + 4,
                      ly if ly is not None else (y1 + y2) / 2 - 4, label, cls=lcls, anchor=anchor)

    def path(self, d, color="#374151", dash=False, arrow=True):
        mid = f"a{abs(hash(color)) % 100000}"
        da = ' stroke-dasharray="5 4"' if dash else ""
        me = f' marker-end="url(#{mid})"' if arrow else ""
        self.parts.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.7"{da}{me}/>')
        self.markers.add((mid, color))

    markers = set()

    def save(self, name):
        defs = "".join(
            f'<marker id="{m}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>'
            for m, c in sorted(self.markers))
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" role="img" aria-label="{escape(self.title)}">'
               f'{STYLE}<defs>{defs}</defs><rect width="100%" height="100%" fill="#ffffff"/>' + "".join(self.parts) + "</svg>\n")
        with open(os.path.join(OUT, name), "w") as f:
            f.write(svg)
        SVG.markers = set()


def legend(s, x, y, items):
    for i, (kind, label) in enumerate(items):
        s.rect(x + i * 150, y, 16, 14, kind, rx=3)
        s.text(x + i * 150 + 22, y + 11.5, label, cls="s")


