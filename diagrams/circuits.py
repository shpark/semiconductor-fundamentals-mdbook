"""The nine circuit figures, drawn with Schemdraw 0.23 and turned into theme-aware inline SVG.

Run: python circuits.py     (writes ../src/diagrams/NAME.html)

One Schemdraw unit is 36 px in every figure, so symbols and the 14 px text have the same
size everywhere. The viewBox is cut to the drawing, and max-width stops small circuits
from being blown up. Coordinates below are Schemdraw units, y up.
"""
import math
import re
from html import escape
from pathlib import Path
from xml.etree import ElementTree

import schemdraw
import schemdraw.elements as elm
import schemdraw.logic as logic
from schemdraw.segments import SegmentText

schemdraw.use("svg")
schemdraw.svgconfig.text = "text"

OUT = Path(__file__).resolve().parent.parent / "src" / "diagrams"
NS = "{http://www.w3.org/2000/svg}"
PAD = 8
# Schemdraw has colours but no CSS classes. These marker colours carry the class of a text.
CLASS = {"#000001": "sig", "#000002": "note", "#000003": ""}
MARK = {v: k for k, v in CLASS.items()}


def num(v):
    s = f"{float(v):.1f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def css(style):
    return dict(p.split(":", 1) for p in style.split(";") if ":" in p)


class Circuit:
    def __init__(self, name, title, desc, caption):
        self.name, self.title, self.desc, self.caption = name, title, desc, caption
        self.d = schemdraw.Drawing(show=False, fontsize=14, unit=2, lw=2)

    # drawing helpers
    def add(self, e):
        self.d.add(e)
        return e

    def text(self, x, y, s, align="center", cls=""):
        e = elm.Element()          # not elm.Label, which moves its text by a small offset
        e.segments.append(SegmentText((0, 0), s, align=(align, "center"), fontsize=14, color=MARK[cls]))
        self.add(e.at((x, y)).right())

    def wire(self, *pts, arrow=False):
        for i, (a, b) in enumerate(zip(pts, pts[1:])):
            last = arrow and i == len(pts) - 2
            self.add((elm.Arrow(arrowwidth=.24, arrowlength=.34) if last else elm.Line()).at(a).to(b))

    def dot(self, x, y):
        self.add(elm.Dot(radius=.08).at((x, y)))

    def box(self, x, y, w, h, name, pins=()):
        """Rectangle with its lower left corner at (x, y). pins: (label, side, slot[, invert]).
        Slot "1/2" is 0.5 above y and "2/2" is 0.5 below the top."""
        ps = [elm.IcPin(name=p[0], side=p[1], slot=p[2], anchorname="p" + str(i),
                        invert=len(p) > 3 and p[3]) for i, p in enumerate(pins)]
        lead = .5 if any(p.invert for p in ps) else 0      # an inverting circle needs a lead
        self.add(elm.Ic(pins=ps, size=(w, h), leadlen=lead, plblsize=14).at((x, y)).right())
        if name:
            self.text(x + w / 2, y + h / 2, name)

    def flipflop(self, x, y, name):
        """Edge-triggered flip-flop, 2 x 2. D and Q at y + 1.5, clock triangle at y + 0.5."""
        self.box(x, y, 2, 2, "", [("D", "left", "2/2"), (">", "left", "1/2"), ("Q", "right", "2/2")])
        self.text(x + 1.1, y + .5, name, cls="sig")

    def fet(self, kind, x, y):
        """Transistor channel from (x, y) down to (x, y - 1.5); its gate is at (x - 1.37, y - 0.75)."""
        e = elm.PFet() if kind == "P" else elm.NFet()
        self.add(e.right().reverse().anchor("source" if kind == "P" else "drain").at((x, y)))
        return x - 1.37, y - .75

    def supply(self, x, y):
        self.add(elm.Vdd().at((x, y)))
        self.text(x, y + .75, "supply (1)")

    def ground(self, x, y):
        self.add(elm.Ground().at((x, y)))
        self.text(x, y - 1.0, "ground (0)")

    # conversion to the house style
    def svg(self):
        root = ElementTree.fromstring(self.d.get_imagedata("svg"))
        body, xs, ys = [], [], []
        for n in root:
            tag, a = n.tag.replace(NS, ""), n.attrib
            if tag == "text":
                s = "".join(n.itertext()).strip()
                if not s:
                    continue
                assert a["dominant-baseline"] == "central" and len(n) == 1, f"{self.name}: {s}"
                x, y = float(a["x"]), float(a["y"]) + float(n[0].get("dy"))
                cls, anchor = CLASS.get(a["fill"], ""), a["text-anchor"]
                w = len(s) * 7.6
                left = x - {"start": 0, "middle": w / 2, "end": w}[anchor]
                xs += [left, left + w]
                ys += [y - 9, y + 9]
                c = f' class="{cls}"' if cls else ""
                body.append(f'<text{c} x="{num(x)}" y="{num(y + 5)}" text-anchor="{anchor}">{escape(s)}</text>')
                continue
            st = css(a["style"])
            solid = st["fill"] != "none"
            look = 'fill="currentColor" stroke="none"' if solid else 'class="wave" stroke-linecap="round"'
            dash = st.get("stroke-dasharray", "-")
            if dash not in ("-", "none"):
                look += ' stroke-dasharray="5 5"'
            if tag == "circle":
                cx, cy, r = (float(a[k]) for k in ("cx", "cy", "r"))
                r += solid
                xs += [cx - r, cx + r]
                ys += [cy - r, cy + r]
                body.append(f'<circle {look} cx="{num(cx)}" cy="{num(cy)}" r="{num(r)}"/>')
            elif tag == "path":
                t = re.findall(r"[A-Za-z]|-?[\d.]+(?:e-?\d+)?", a["d"])
                assert set(c for c in t if c.isalpha()) <= set("MLCQZ"), a["d"]
                v = [float(c) for c in t if not c.isalpha()]
                xs += v[::2]
                ys += v[1::2]
                body.append(f'<path {look} d="{" ".join(c if c.isalpha() else num(c) for c in t)}"/>')
            else:
                raise ValueError(f"{self.name}: unexpected <{tag}>")
        x0, y0 = math.floor(min(xs) - PAD), math.floor(min(ys) - PAD)
        w, h = math.ceil(max(xs) + PAD) - x0, math.ceil(max(ys) + PAD) - y0
        assert w <= 760, f"{self.name} is {w} px wide"
        # The style sheet lets a 760 px figure shrink to 680 px; the same ratio is used here.
        self.min = round(w * 680 / 760)
        i = self.name
        return (f'<svg class="dia" viewBox="{x0} {y0} {w} {h}" style="max-width:{w}px" '
                f'role="img" aria-labelledby="{i}-t {i}-d" xmlns="http://www.w3.org/2000/svg">\n'
                f'<title id="{i}-t">{escape(self.title)}</title>\n<desc id="{i}-d">{escape(self.desc)}</desc>\n'
                + "\n".join(body) + "\n</svg>")

    def write(self):
        svg = self.svg()
        html = (f'<figure class="diagram" style="--min:{self.min}px">\n{svg}\n<figcaption>{escape(self.caption)}</figcaption>\n</figure>\n')
        assert "\n\n" not in html and "black" not in html
        (OUT / f"{self.name}.html").write_text(html)


def inverter():
    c = Circuit("ch01-inverter", "CMOS inverter built from two transistors",
                "A PMOS transistor connects the supply, which is 1, to the output. Below it, an NMOS transistor connects "
                "the output to ground, which is 0. The input drives the gates of both. The PMOS conducts when the input "
                "is 0, and the NMOS conducts when the input is 1.",
                "Input 0: PMOS on, NMOS off, so the output is 1. Input 1: PMOS off, NMOS on, so the output is 0. "
                "This is an inverter, also called NOT. The small circle on the PMOS means: on when its control is 0. "
                "In each transistor symbol, the wire from the left is the control, and the switch is between the upper "
                "and the lower wire. A filled dot means that wires are connected.")
    c.supply(0, 0)
    gx, gp = c.fet("P", 0, 0)
    c.wire((0, -1.5), (0, -2.3))
    _, gn = c.fet("N", 0, -2.3)
    c.ground(0, -3.8)
    mid, bus = -1.9, gx - .4
    c.wire((gx, gp), (bus, gp), (bus, gn), (gx, gn))
    c.wire((bus - 1, mid), (bus, mid))
    c.dot(bus, mid)
    c.text(bus - 1.15, mid, "in", "right", "sig")
    c.dot(0, mid)
    c.wire((0, mid), (2, mid))
    c.text(2.15, mid, "out", "left", "sig")
    c.text(.4, gp, "PMOS: on when in = 0", "left")
    c.text(.4, gn, "NMOS: on when in = 1", "left")
    return c


def nand():
    c = Circuit("ch01-nand", "CMOS NAND gate built from four transistors",
                "Two PMOS transistors, A and B, are side by side. Each one connects the supply, which is 1, to the output. "
                "Two NMOS transistors, A and B, are one after the other between the output and ground, which is 0. "
                "Input A drives PMOS A and NMOS A. Input B drives PMOS B and NMOS B.",
                "Input A drives both transistors marked A, and input B drives both marked B. "
                "The wires between them are not drawn.")
    for x, s in ((0, "A"), (4.4, "B")):
        c.supply(x, 0)
        gx, gy = c.fet("P", x, 0)
        c.text(gx - .15, gy, s, "right", "sig")
        c.text(x + .35, gy, "PMOS " + s, "left")
    bar, n = -1.9, 2
    c.wire((0, -1.5), (0, bar), (n, bar))
    c.wire((n, bar), (4.4, bar))
    c.wire((4.4, -1.5), (4.4, bar))
    c.wire((4.4, bar), (6.2, bar))
    c.dot(n, bar)
    c.dot(4.4, bar)
    c.text(6.35, bar, "out", "left", "sig")
    c.wire((n, bar), (n, -2.3))
    for y, s in ((-2.3, "A"), (-3.8, "B")):
        gx, gy = c.fet("N", n, y)
        c.text(gx - .15, gy, s, "right", "sig")
        c.text(n + .35, gy, "NMOS " + s, "left")
    c.ground(n, -5.3)
    c.text(7, -.55, "one of the two is enough", "left", "note")
    c.text(7, -.95, "to pull the output to 1", "left", "note")
    c.text(4.6, -3.6, "both are needed", "left", "note")
    c.text(4.6, -4.0, "to pull the output to 0", "left", "note")
    return c


def reconvergent():
    c = Circuit("ch02-reconvergent", "Two routes from A that meet again at an XOR gate",
                "Signal A splits. The short route goes directly to the first input of an XOR gate. The long route goes "
                "through two inverters, one after the other, to the second input. The output of the XOR gate is Y.",
                "INV is an inverter. The triangle with a small circle is its symbol.")
    top, low = 0, -1.6
    c.text(-.15, top, "A", "right", "sig")
    c.wire((0, top), (1, top))
    c.dot(1, top)
    x = 8.2
    c.wire((1, top), (x - .6, top), (x - .6, -.55), (x, -.55))
    c.wire((1, top), (1, low), (1.4, low))
    c.add(logic.Not().at((1.4, low)).right())
    c.wire((3.4, low), (3.8, low))
    c.add(logic.Not().at((3.8, low)).right())
    c.wire((5.8, low), (x - .6, low), (x - .6, -1.05), (x, -1.05))
    c.add(logic.Xor().anchor("in1").at((x, -.55)).right())
    c.text(x + .95, -1.6, "XOR")
    c.wire((x + 1.9, -.8), (x + 2.7, -.8), arrow=True)
    c.text(x + 2.85, -.8, "Y", "left", "sig")
    c.text(2.4, low - .8, "INV")
    c.text(4.8, low - .8, "INV")
    c.text(4.2, top + .35, "short route", cls="note")
    c.text(6.55, low + .35, "long route", cls="note")
    return c


def loop():
    c = Circuit("ch03-loop", "Two inverters in a loop",
                "The left wire drives the first inverter, and its output is the right wire. The right wire drives the second "
                "inverter, and its output is the left wire again. There is no other input.",
                "Left wire 1 makes the right wire 0, and right wire 0 makes the left wire 1 again. "
                "The loop confirms itself for as long as it has power.")
    l, r, t, b = 0, 4.4, 0, -1.8
    c.wire((l, b), (l, t), (1.2, t))
    c.add(logic.Not().at((1.2, t)).right())
    c.wire((3.2, t), (r, t), (r, b), (3.2, b))
    c.add(logic.Not().at((3.2, b)).left())
    c.wire((1.2, b), (l, b))
    c.wire((.5, t), (1.2, t), arrow=True)
    c.wire((3.9, b), (3.2, b), arrow=True)
    c.text(l - .2, -.9, "left", "right", "sig")
    c.text(r + .2, -.9, "right", "left", "sig")
    return c


def flipflop():
    c = Circuit("ch03-flipflop", "A flip-flop made from two latches",
                "Input D goes to the first latch. Its output is the wire m, which goes to the second latch. The output of "
                "the second latch is Q. One clock wire, CLK, drives the enable input EN of both latches. The enable of the "
                "first latch has an inverting circle, so this latch is open while CLK = 0. The second latch is open while CLK = 1.",
                "The small circle at the first EN inverts the clock. So the two latches are never open together.")
    rail = -.8
    c.text(-1.75, 1.5, "D", "right", "sig")
    c.wire((-1.6, 1.5), (0, 1.5), arrow=True)
    c.box(0, 0, 3.4, 2, "", [("D", "left", "2/2"), ("EN", "left", "1/2", True), ("Q", "right", "2/2")])
    c.text(1.7, 1, "first latch", cls="sig")
    c.wire((3.4, 1.5), (6.4, 1.5), arrow=True)
    c.text(4.9, 1.85, "m", cls="sig")
    c.box(6.4, 0, 3.4, 2, "", [("D", "left", "2/2"), ("EN", "left", "1/2"), ("Q", "right", "2/2")])
    c.text(8.1, 1, "second latch", cls="sig")
    c.wire((9.8, 1.5), (11.2, 1.5), arrow=True)
    c.text(11.35, 1.5, "Q", "left", "sig")
    c.text(1.7, 2.4, "open while CLK = 0")
    c.text(8.1, 2.4, "open while CLK = 1")
    c.text(-1.75, rail, "CLK", "right", "sig")
    c.wire((-1.6, rail), (-.8, rail))
    c.dot(-.8, rail)
    c.wire((-.8, rail), (-.8, .5), (-.5, .5))
    c.wire((-.8, rail), (5.6, rail), (5.6, .5), (6.4, .5))
    return c


def routes(c, xg, xb):
    """FF A, both routes and the last gate at xg; FF B at xb. Shared by chapters 5 and 7."""
    c.flipflop(0, 0, "FF A")
    c.wire((2, 1.5), (2.8, 1.5))
    c.dot(2.8, 1.5)
    c.wire((2.8, 1.5), (2.8, 2.5), (3.5, 2.5))
    c.box(3.5, 2, 6.7, 1, "long route (slowest)")
    c.wire((10.2, 2.5), (xg - .6, 2.5), (xg - .6, 1.8), (xg, 1.8), arrow=True)
    c.box(xg, .9, 1.4, 1.2, "gate")
    c.flipflop(xb, 0, "FF B")


def path():
    c = Circuit("ch05-path", "Two flip-flops with logic between them",
                "Output Q of flip-flop A splits into two routes: a long route, which is the slowest, and a short route, "
                "which is the fastest. Both routes end at one last gate, and the output of this gate goes to input D of "
                "flip-flop B. One clock wire drives the clock inputs of both flip-flops.",
                "The box “gate” is where the two routes meet. Its delay is a part of both routes. "
                "The small triangle in each flip-flop marks the clock input, which reacts to an edge.")
    xg, xb = 11.6, 14.4
    routes(c, xg, xb)
    c.wire((2.8, 1.5), (2.8, .5), (4.6, .5))
    c.box(4.6, 0, 4.4, 1, "short route (fastest)")
    c.wire((9, .5), (xg - .6, .5), (xg - .6, 1.2), (xg, 1.2), arrow=True)
    c.wire((xg + 1.4, 1.5), (xb, 1.5), arrow=True)
    rail = -.9
    c.text(-1.55, rail, "clock", "right", "sig")
    c.wire((-1.4, rail), (-.7, rail))
    c.dot(-.7, rail)
    c.wire((-.7, rail), (-.7, .5), (0, .5))
    c.wire((-.7, rail), (xb - .7, rail), (xb - .7, .5), (xb, .5))
    return c


def buffer():
    c = Circuit("ch07-buffer", "Two possible positions for one added buffer",
                "Output Q of flip-flop A splits into a long route and a short route. Both end at one last gate, and the "
                "output of this gate goes to input D of flip-flop B. Position 1 is in the short route only, before the "
                "two routes meet. Position 2 is after the gate where the routes meet, so both routes pass through it.",
                "The dashed triangles are the two possible places. Only one buffer is added: at position 1, in the short "
                "route only, or at position 2, where both routes pass. The clock wires are not drawn.")
    xg, xb = 11.6, 16.3
    routes(c, xg, xb)
    c.wire((2.8, 1.5), (2.8, .5), (3.5, .5))
    c.box(3.5, 0, 4.3, 1, "short route (fastest)")
    c.wire((7.8, .5), (8.2, .5))
    c.add(logic.Buf().at((8.2, .5)).right().linestyle("--"))
    c.wire((10.2, .5), (xg - .6, .5), (xg - .6, 1.2), (xg, 1.2), arrow=True)
    c.wire((xg + 1.4, 1.5), (13.6, 1.5))
    c.add(logic.Buf().at((13.6, 1.5)).right().linestyle("--"))
    c.wire((15.6, 1.5), (xb, 1.5), arrow=True)
    c.text(9.2, -.45, "position 1", cls="sig")
    c.text(14.6, .55, "position 2", cls="sig")
    return c


def synchronizer():
    c = Circuit("ch08-synchronizer", "Two-flip-flop synchronizer",
                "The asynchronous input goes to input D of flip-flop 1. Its output s1 goes only to input D of flip-flop 2. "
                "The output s2 of flip-flop 2 goes to the rest of the logic. One clock wire drives both flip-flops.",
                "FF 1 takes the risk, and FF 2 looks at the result one cycle later. Nothing else may use s1.")
    rail = -.8
    c.text(-1.75, 1.5, "asynchronous input", "right", "sig")
    c.wire((-1.6, 1.5), (0, 1.5), arrow=True)
    c.flipflop(0, 0, "FF 1")
    c.wire((2, 1.5), (5.2, 1.5), arrow=True)
    c.text(3.6, 1.85, "s1", cls="sig")
    c.flipflop(5.2, 0, "FF 2")
    c.wire((7.2, 1.5), (9.4, 1.5), arrow=True)
    c.text(8.3, 1.85, "s2", cls="sig")
    c.text(9.55, 1.5, "rest of the logic", "left")
    c.text(-1.75, rail, "clock", "right", "sig")
    c.wire((-1.6, rail), (-.8, rail))
    c.dot(-.8, rail)
    c.wire((-.8, rail), (-.8, .5), (0, .5))
    c.wire((-.8, rail), (4.4, rail), (4.4, .5), (5.2, .5))
    return c


def kelvin():
    c = Circuit("kelvin-shunt", "Kelvin connection of a shunt",
                "The load current of 25 A flows from left to right through solder and copper, then through the shunt of 1 "
                "milliohm, then through solder and copper again. Two thin sense wires start directly at the two ends of the "
                "shunt and go down to a meter, which shows 25 mV.",
                "The sense wires start directly at the shunt and carry almost no current. If they start further out, the "
                "meter also sees the voltage lost in solder and copper.")
    c.text(-.2, .45, "25 A", "center", "sig")
    c.wire((-1, 0), (.8, 0), arrow=True)
    c.wire((.8, 0), (1.2, 0))
    c.add(elm.Resistor().at((1.2, 0)).to((3.6, 0)))
    c.wire((3.6, 0), (4.8, 0))
    c.add(elm.Resistor().at((4.8, 0)).to((8, 0)))
    c.wire((8, 0), (9.2, 0))
    c.add(elm.Resistor().at((9.2, 0)).to((11.6, 0)))
    c.wire((11.6, 0), (13.4, 0), arrow=True)
    c.text(2.4, .85, "solder, copper", cls="note")
    c.text(6.4, .85, "shunt, 1 mΩ", cls="sig")
    c.text(10.4, .85, "solder, copper", cls="note")
    c.text(13.6, 0, "to the chip", "left")
    c.dot(4.8, 0)
    c.dot(8, 0)
    c.wire((4.8, 0), (4.8, -2), (5.3, -2))
    c.wire((8, 0), (8, -2), (7.5, -2))
    c.box(5.3, -2.5, 2.2, 1, "25 mV")
    c.text(6.4, -2.9, "meter", cls="note")
    c.text(4.6, -1.2, "sense wire", "right", "note")
    c.text(8.2, -1.2, "sense wire", "left", "note")
    return c


def main():
    for f in (inverter, nand, reconvergent, loop, flipflop, path, buffer, synchronizer, kelvin):
        f().write()


if __name__ == "__main__":
    main()
