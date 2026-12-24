"""Shared parts for plots, block diagrams, circuits and sketches in the house style.

A drawing is built in pixels. svg() cuts the picture to its contents, so all margins are equal.
Line width, letters and greys come from theme/diagrams.css. Black and grey only: a second curve
is dashed, a third is dotted, and a grey area is explained by a label or the caption.
"""
import re

from svgkit import SLOPE, rich, tip

PAD, LINE = 8, 18      # margin around the drawing; distance between two lines of text


def n(v):
    return f"{round(v, 1):g}"


class Fig:
    def __init__(self):
        self.o, self.xs, self.ys = [], [], []

    def _see(self, *pts):
        self.xs += [p[0] for p in pts]
        self.ys += [p[1] for p in pts]

    # lines and shapes
    def line(self, *pts, cls="wave", arrow=""):
        """Straight pieces through pts. arrow: '', 'end' or 'both'."""
        self._see(*pts)
        pts = [tuple(p) for p in pts]
        heads = []
        if arrow:
            (a, b), (c, d) = pts[-2:]
            heads.append(tip(c, d, c - a, d - b))
            pts[-1] = self._back((a, b), (c, d))
        if arrow == "both":
            (a, b), (c, d) = pts[1], pts[0]
            heads.append(tip(c, d, c - a, d - b))
            pts[0] = self._back((a, b), (c, d))
        self.o.append(f'<path class="{cls}" fill="none" d="M ' + " L ".join(f"{n(x)} {n(y)}" for x, y in pts) + '"/>')
        self.o += heads

    @staticmethod
    def _back(a, b, by=6):
        """The point `by` px before b, so that the line does not show beside the arrowhead."""
        d = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** .5
        return b[0] - (b[0] - a[0]) * by / d, b[1] - (b[1] - a[1]) * by / d

    def path(self, d, cls="wave"):
        """SVG path with absolute M, L, H, V, C, A and Z only."""
        x = y = 0
        for c, a in re.findall(r"([MLHVCAZ])([^MLHVCAZ]*)", d):
            v = [float(k) for k in re.findall(r"-?[\d.]+", a)]
            if c == "H":
                x = v[-1]
            elif c == "V":
                y = v[-1]
            elif v:
                x, y = v[-2:]
            self._see((x, y))
        self.o.append(f'<path class="{cls}" d="{d}"/>')

    def bend(self, a, c1, c2, b, arrow=True):
        """Curved arrow from a to b with two control points, for example in a state diagram."""
        e = self._back(c2, b) if arrow else b
        self.path("M " + n(a[0]) + " " + n(a[1]) + " C " + " ".join(n(v) for p in (c1, c2, e) for v in p))
        self._see(*[tuple(.125 * a[i] + .375 * c1[i] + .375 * c2[i] + .125 * b[i] for i in (0, 1))])
        if arrow:
            self.o.append(tip(*b, b[0] - c2[0], b[1] - c2[1]))

    def rect(self, x, y, w, h, cls="wave", rx=0):
        self._see((x, y), (x + w, y + h))
        self.o.append(f'<rect class="{cls}" x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"' + (f' rx="{rx}"' if rx else "") + "/>")

    def circle(self, x, y, r, cls="wave"):
        self._see((x - r, y - r), (x + r, y + r))
        self.o.append(f'<circle class="{cls}" cx="{n(x)}" cy="{n(y)}" r="{n(r)}"/>')

    def dot(self, x, y, r=3):
        """Joined wires: r = 3. Data points: r = 4."""
        self.circle(x, y, r, "dot")

    # text
    def text(self, x, y, s, anchor="middle", cls="", turn=False):
        w = len(re.sub(r"\{([^_}]+)_([^}]+)\}", r"\1\2", s)) * (6.4 if "small" in cls else 7.4)
        if turn:
            self._see((x - 11, y - w / 2), (x + 5, y + w / 2))
        else:
            left = x - {"start": 0, "middle": w / 2, "end": w}[anchor]
            self._see((left, y - 12), (left + w, y + 4))
        c = f' class="{cls}"' if cls else ""
        t = f' transform="rotate(-90 {n(x)} {n(y)})"' if turn else ""
        self.o.append(f'<text{c} x="{n(x)}" y="{n(y)}" text-anchor="{anchor}"{t}>{rich(s)}</text>')

    def box(self, x, y, w, h, *lines, cls="wave", name=False):
        """Box with centred lines of text. name=True: the first line is a bold name."""
        self.rect(x, y, w, h, cls)
        top = y + h / 2 + 5 - (len(lines) - 1) * LINE / 2
        for i, s in enumerate(lines):
            self.text(x + w / 2, top + i * LINE, s, cls="name" if name and i == 0 else "")

    def state(self, x, y, name, *lines, r=36):
        """State of a state machine."""
        self.circle(x, y, r)
        top = y + 5 - len(lines) * 8
        self.text(x, top, name, cls="name")
        for i, s in enumerate(lines):
            self.text(x, top + 17 + 15 * i, s, cls="small")

    # plots
    def axes(self, x0, x1, y0, y1, xt=(), yt=(), xl="", yl="", grid="xy"):
        """Plot frame. y0 is the bottom and y1 the top. xt, yt: ticks as (pixel, label)."""
        for p, _ in xt:
            if "x" in grid and p != x0:
                self.line((p, y0), (p, y1), cls="grid")
        for p, _ in yt:
            if "y" in grid and p != y0:
                self.line((x0, p), (x1, p), cls="grid")
        self.line((x0, y1), (x0, y0), (x1, y0))
        for p, s in xt:
            self.line((p, y0), (p, y0 + 5), cls="axis")
            self.text(p, y0 + 21, s, cls="num")
        for p, s in yt:
            self.line((x0 - 5, p), (x0, p), cls="axis")
            self.text(x0 - 10, p + 5, s, "end", "num")
        if xl:
            self.text((x0 + x1) / 2, y0 + (45 if xt else 25), xl)
        if yl:
            w = max((len(s) for _, s in yt), default=0) * 7.4
            self.text(x0 - 10 - w - (12 if yt else 4), (y0 + y1) / 2, yl, turn=True)

    def smooth(self, pts, cls="wave"):
        """Smooth curve through data points that never swings past them (monotone cubic)."""
        k = [(q[1] - p[1]) / (q[0] - p[0]) for p, q in zip(pts, pts[1:])]
        m = [k[0]] + [0 if a * b <= 0 else 2 * a * b / (a + b) for a, b in zip(k, k[1:])] + [k[-1]]
        d = f"M {n(pts[0][0])} {n(pts[0][1])}"
        for i, (p, q) in enumerate(zip(pts, pts[1:])):
            h = (q[0] - p[0]) / 3
            d += f" C {n(p[0] + h)} {n(p[1] + m[i] * h)} {n(q[0] - h)} {n(q[1] - m[i + 1] * h)} {n(q[0])} {n(q[1])}"
        self.path(d, cls)

    def lab(self, x, y, s, anchor="middle"):
        """Label inside a plot: it hides the grid behind it."""
        self.text(x, y, s, anchor, "lab")

    # waveforms that are not on an exact time scale
    def steps(self, x0, level, changes, x1, cls="wave"):
        """Level signal with sloped edges. changes: (x at the middle of the edge, new level)."""
        p = [(x0, level)]
        for x, v in changes:
            p += [(x - SLOPE, level), (x + SLOPE, v)]
            level = v
        self.line(*p, (x1, level), cls=cls)

    def time_axis(self, x0, x1, y, ticks, title):
        """Time axis above the waveforms, as in svgkit."""
        self.line((x0, y), (x1, y), cls="axis")
        self.text(x0 - 12, y - 13, title, "end", "num")
        for p, s in ticks:
            self.line((p, y - 7), (p, y), cls="axis")
            self.text(p, y - 13, s, cls="num")

    # circuit symbols, 1.6 px lines, one size
    def resistor(self, x, y, upright=False):
        """Zigzag, 48 px long, around (x, y). Wires end 24 px from the centre."""
        p = ((-24, 0), (-20, -8), (-12, 8), (-4, -8), (4, 8), (12, -8), (20, 8), (24, 0))
        self.line(*[(x + b, y + a) if upright else (x + a, y + b) for a, b in p])

    def ground(self, x, y):
        for w, d in ((12, 0), (7.5, 5), (3, 10)):
            self.line((x - w, y + d), (x + w, y + d))

    def buffer(self, x, y, invert=False):
        """Triangle from x to x + 34 (43 with the inverting circle)."""
        self.path(f"M {x} {y - 20} L {x} {y + 20} L {x + 34} {y} Z")
        if invert:
            self.circle(x + 38.5, y, 4.5)

    def svg(self, title_desc, ident):
        x0, y0 = int(min(self.xs) - PAD), int(min(self.ys) - PAD)
        w, h = int(max(self.xs) + PAD + 1) - x0, int(max(self.ys) + PAD + 1) - y0
        assert w <= 780, f"{ident} is {w} px wide"
        self.min = round(w * 680 / 760)
        return (f'<svg class="dia" viewBox="{x0} {y0} {w} {h}" style="max-width:{w}px" role="img" '
                f'aria-labelledby="{ident}-t {ident}-d" xmlns="http://www.w3.org/2000/svg">\n{title_desc}\n' + "\n".join(self.o) + "\n</svg>")


def replace_drawing(text, ident, fig):
    """Put the drawing into the figure `ident` in text. Title, description and caption stay as they are."""
    m = re.search(rf'<figure class="diagram"[^>]*>\s*<svg[^>]*aria-labelledby="{ident}-t {ident}-d"[^>]*>\s*(<title.*?</desc>).*?</svg>', text, re.S)
    assert m, f"no figure {ident}"
    svg = fig.svg(m[1], ident)
    return text[:m.start()] + f'<figure class="diagram" style="--min:{fig.min}px">\n{svg}' + text[m.end():]
