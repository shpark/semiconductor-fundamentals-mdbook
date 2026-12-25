"""Timing diagrams as theme-aware inline SVG. Python standard library only.

All positions come from real edge times. `scale` maps time to x: a list of
(time, x) knots, linear between them, so a long quiet interval can be made short.
Edges are sloped: a signal change is drawn SLOPE units to each side of its time, so the
labelled time is the middle of the edge. The slope itself is not to scale.
Say "not to scale" in the caption when the knots are not on one straight line.
"""
import math
import re
from html import escape

LEFT, ROW, GAP, AMP = 120, 34, 26, 24      # label column, row height, gap, signal swing
SLOPE = 4       # half the width of a rising or falling edge



def rich(s):
    """Escape a label. {V_DD} becomes V with the subscript DD."""
    out, low = "", False
    for part in re.split(r"(\{[^}]+\})", s):
        m = re.fullmatch(r"\{([^_}]+)_([^}]+)\}", part)
        if m:
            out += (f'<tspan dy="-4">{escape(m[1])}</tspan>' if low else escape(m[1])) + f'<tspan class="sub" dy="4">{escape(m[2])}</tspan>'
            low = True
        elif part:
            out += f'<tspan dy="-4">{escape(part)}</tspan>' if low else escape(part)
            low = False
    return out


def tip(x, y, dx, dy):
    """Filled arrowhead with its point at (x, y), looking in the direction (dx, dy)."""
    n = math.hypot(dx, dy)
    u, v = dx / n, dy / n
    p = [(x, y), (x - 9 * u - 3.8 * v, y - 9 * v + 3.8 * u), (x - 9 * u + 3.8 * v, y - 9 * v - 3.8 * u)]
    return '<path class="dot" d="M' + " L".join(f"{round(a, 1):g} {round(b, 1):g}" for a, b in p) + ' Z"/>'


def n(v):
    return f"{round(v, 1):g}"


class Wave:
    def __init__(self, name, title, desc, scale, unit="ps", ticks=None, width=760, axis="time"):
        assert all(a[0] < b[0] and a[1] < b[1] for a, b in zip(scale, scale[1:])), "scale must increase"
        self.name, self.title, self.desc, self.scale = name, title, desc, scale
        self.width, self.unit, self.o, self.y = width, unit, [], 14
        self.rows, self.t0, self.t1 = {}, scale[0][0], scale[-1][0]
        if ticks:
            self.y = 40
            self.text(LEFT - 12, 18, f"{axis} ({unit})", "end", "num")
            for t in ticks:
                t, lab = t if isinstance(t, tuple) else (t, f"{t:,}")
                self.text(self.x(t), 18, lab, "middle", "num")
                self.line(self.x(t), 24, self.x(t), 31, "axis")
            self.line(LEFT, 31, self.x(self.t1), 31, "axis")

    def x(self, t):
        assert self.t0 <= t <= self.t1, f"{self.name}: time {t} is outside the scale"
        for (a, p), (b, q) in zip(self.scale, self.scale[1:]):
            if t <= b:
                return round(LEFT + p + (t - a) * (q - p) / (b - a), 1)

    # primitives
    def line(self, x1, y1, x2, y2, cls):
        self.o.append(f'<line class="{cls}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>')

    def text(self, x, y, s, anchor="middle", cls=""):
        self.o.append(f'<text class="{cls}" x="{x}" y="{y}" text-anchor="{anchor}">{rich(s)}</text>')

    def _row(self, label):
        y = self.y
        self.rows[label] = y
        self.text(LEFT - 12, y + AMP / 2 + 5, label, "end")
        self.y += ROW + GAP
        return y

    # rows
    def bit(self, label, start, changes, cls="wave"):
        """changes: times at which the signal flips; start: 0 or 1."""
        y, v = self._row(label), start
        lev = lambda v: y if v else y + AMP
        d = f"M{self.x(self.t0)} {lev(v)}"
        xs = [self.x(t) for t in (self.t0, *changes, self.t1)]
        assert all(q - p >= 2 * SLOPE for p, q in zip(xs, xs[1:])), f"{self.name}: edges of {label} are too close"
        for x in xs[1:-1]:
            v = 1 - v
            d += f"H{round(x - SLOPE, 1)}L{round(x + SLOPE, 1)} {lev(v)}"
        self.o.append(f'<path class="{cls}" d="{d}H{self.x(self.t1)}"/>')

    def bus(self, label, parts):
        """parts: (from, to, kind, text); kind: 'stable', 'changing' or 'unknown' (undecided).

        Where one part follows another, the lines cross in an X. Its middle is the labelled time.
        """
        y = self._row(label)
        mid, low, xs = y + AMP / 2, y + AMP, [(self.x(p[0]), self.x(p[1])) for p in parts]

        def half(i):      # half the width of the X before part i; 0 if no part touches it
            if not 0 < i < len(parts) or parts[i - 1][1] != parts[i][0]:
                return 0
            return min(SLOPE, *((b - a) / 2 for a, b in xs[i - 1:i + 1]))
        for i, ((a, b, kind, s), (xa, xb)) in enumerate(zip(parts, xs)):
            p, q = half(i), half(i + 1)
            top = (f"M{n(xa)} {n(mid)}L{n(xa + p)} " if p else f"M{n(xa)} ") + f"{n(y)}H{n(xb - q)}" + (f"L{n(xb)} {n(mid)}" if q else "")
            bottom = (f"M{n(xa)} {n(mid)}L{n(xa + p)} " if p else f"M{n(xa)} ") + f"{n(low)}H{n(xb - q)}" + (f"L{n(xb)} {n(mid)}" if q else "")
            if kind != "stable":
                back = f"L{n(xb - q)} {n(low)}" if q else f"V{n(low)}"
                self.o.append(f'<path class="{kind}" style="stroke:none" d="{top}{back}H{n(xa + p)}Z"/>')
            ends = (f"M{n(xa)} {n(y)}V{n(low)}" if a > self.t0 and not p else "") + (f"M{n(xb)} {n(y)}V{n(low)}" if b < self.t1 and not q else "")
            self.o.append(f'<path class="wave" d="{top}{bottom}{ends}"/>')
            if s:
                self.text(round((xa + xb) / 2, 1), y + AMP / 2 + 5, s, "middle", "lab" if kind == "stable" else "")

    # annotations
    def guide(self, t, cls="guide"):
        """Vertical dashed line through all rows drawn so far."""
        self.o.insert(0, f'<line class="{cls}" x1="{self.x(t)}" y1="31" x2="{self.x(t)}" y2="{self.y - GAP + 2}"/>')

    def band(self, label, a, b, cls):
        """Interval behind one row. cls: 'window' (setup or hold time) or 'shade'."""
        y = self.rows[label]
        self.o.insert(0, f'<rect class="{cls}" x="{self.x(a)}" y="{y - 5}" width="{round(self.x(b) - self.x(a), 1)}" height="{AMP + 10}"/>')

    def span(self, a, b, s, cls="dimline", side=None):
        """Dimension line with end bars, and arrows if there is room, in its own strip below the last row. side: None, 'left' or 'right'."""
        y, xa, xb = self.y - 4, self.x(a), self.x(b)
        self.line(xa, y, xb, y, cls)
        for v in (xa, xb):
            self.line(v, y - 5, v, y + 5, cls)
        if xb - xa >= 36:
            self.o += [tip(xa, y, -1, 0), tip(xb, y, 1, 0)]
        if side == "right":
            self.text(xb + 8, y + 5, s, "start", "num")
        elif side == "left":
            self.text(xa - 8, y + 5, s, "end", "num")
        else:
            self.text(round((xa + xb) / 2, 1), y - 8, s, "middle", "num")

    def strip(self, h=26):
        """Move down, to make room for the next span or note."""
        self.y += h

    def note(self, t, s, anchor="middle", cls=""):
        self.text(self.x(t), self.y, s, anchor, cls)
        self.y += 20

    def svg(self):
        h = round(self.y + 4)
        body = "\n".join(self.o)
        return (f'<svg class="dia" viewBox="0 0 {self.width} {h}" role="img" aria-labelledby="{self.name}-t {self.name}-d" xmlns="http://www.w3.org/2000/svg">\n'
                f'<title id="{self.name}-t">{escape(self.title)}</title>\n<desc id="{self.name}-d">{escape(self.desc)}</desc>\n{body}\n</svg>\n')
