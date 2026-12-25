#!/usr/bin/env python3
"""Waveforms of chapters 5 to 8 and the exit check. Writes ../src/diagrams/NAME.html."""
from html import escape
from pathlib import Path

from svgkit import AMP, GAP, LEFT, ROW, SLOPE, Wave, n

OUT = Path(__file__).resolve().parent.parent / "src" / "diagrams"
NTS = "Not to scale; use the times."
GREY = "Grey: the value may be changing."


class W(Wave):
    def drop(self, t, y2, y1=31):
        """Guide from the time axis down to a chosen height, so that it never crosses a label."""
        self.o.insert(0, f'<line class="guide" x1="{self.x(t)}" y1="{y1}" x2="{self.x(t)}" y2="{y2}"/>')

    def label(self, row, a, b, s, cls="", dy=AMP / 2 + 5):
        """Text inside a row, centred between two times."""
        self.text(round((self.x(a) + self.x(b)) / 2, 1), self.rows[row] + dy, s, "middle", cls)

    def settle(self, label, start, end, final):
        """Old value 0, then undecided from start to end, then the final value."""
        y = self._row(label)
        x0, xa, xb, x1 = (self.x(t) for t in (self.t0, start, end, self.t1))
        low, yf, back = y + AMP, y if final else y + AMP, y + AMP if final else y
        rise, a, b, c = f"{n(xa - SLOPE)} {low}L{n(xa + SLOPE)} {y}", n(xa - SLOPE), n(xb - SLOPE), n(xb + SLOPE)
        self.o.append(f'<path class="wave" d="M{x0} {low}H{b}M{rise}H{b}"/>')
        self.o.append(f'<path class="unknown" style="stroke:none" d="M{rise}H{b}L{c} {yf}L{b} {low}Z"/>')
        self.o.append(f'<path class="wave" d="M{b} {back}L{c} {yf}M{b} {yf}H{x1}"/>')
        self.label(label, start, end, "undecided")

    def bottom(self, row):
        return self.rows[row] + AMP + 5

    def save(self, caption):
        svg = self.svg().rstrip("\n")
        html = f'<figure class="diagram">\n{svg}\n<figcaption>{escape(caption)}</figcaption>\n</figure>\n'
        assert "\n\n" not in html
        (OUT / f"{self.name}.html").write_text(html)


def data_row(w, label, change, stable, old_from, new_from, grey=None):
    """D: old value, may be changing, new value. Labels sit between guides, not on them."""
    w.bus(label, [(w.t0, change, "stable", ""), (change, stable, "changing", ""),
                  (stable, w.t1, "stable", "")])
    w.label(label, *(grey or (change, stable)), "may be changing")
    w.label(label, old_from, change, "old value")
    w.label(label, new_from, w.t1, "new value")


def ch05_slacks():
    w = W("ch05-slacks", "Worked example: setup and hold at FF B",
          "CLK rises at 0 and 500 ps. D of FF B holds the old value until 35 ps, may change from 35 to 475 ps, and "
          "holds the new value from 475 ps. Hold needs the old value from 0 to 28 ps, so there are 7 ps to spare. "
          "Setup needs the new value from 470 to 500 ps, so the data is 5 ps too late.",
          [(-30, 0), (0, 50), (28, 170), (35, 215), (470, 395), (475, 440), (500, 540), (540, 630)],
          ticks=[0, 28, 35, 470, 475, 500])
    w.bit("CLK", 0, [0, 250, 500])
    data_row(w, "D of FF B", 35, 475, 0, 500, grey=(35, 470))
    w.band("D of FF B", 0, 28, "window")
    w.band("D of FF B", 470, 500, "window")
    w.strip(12)
    y1 = w.y - 4
    w.span(0, 28, "hold 28 ps")
    w.span(470, 500, "setup 30 ps")
    w.strip(28)
    y2 = w.y - 4
    w.span(28, 35, "7 ps to spare", side="right")
    w.span(470, 475, "5 ps too late", side="right")
    for t in (0, 500):
        w.drop(t, y1)
    for t in (28, 35, 470):
        w.drop(t, y2)
    w.drop(475, w.bottom("D of FF B"))
    w.drop(475, y2, y1)
    w.strip(8)
    w.save(f"{NTS} {GREY} Dotted boxes: where D must be stable.")


def ch06_skew():
    w = W("ch06-skew", "Worked example with a skew of +10 ps",
          "Clock at A rises at 0 and 500 ps. Clock at B rises at 10 and 510 ps. D of FF B holds the old value until "
          "35 ps, may change from 35 to 475 ps, and holds the new value from 475 ps. Hold needs the old value from "
          "10 to 38 ps, so the change is 3 ps too early. Setup needs the new value from 480 to 510 ps, so there are "
          "5 ps to spare.",
          [(-15, 0), (0, 30), (10, 70), (35, 185), (38, 225), (250, 275), (260, 310), (475, 360), (480, 400),
           (500, 480), (510, 520), (550, 630)],
          ticks=[0, 10, 35, 38, 475, 480, 500, 510])
    w.bit("clock at A", 0, [0, 250, 500])
    w.bit("clock at B", 0, [10, 260, 510])
    d = "D of FF B"
    data_row(w, d, 35, 475, 10, 510, grey=(38, 475))
    w.band(d, 10, 38, "window")
    w.band(d, 480, 510, "window")
    w.strip(12)
    y1 = w.y - 4
    w.span(10, 38, "hold 28 ps")
    w.span(480, 510, "setup 30 ps")
    w.strip(28)
    y2 = w.y - 4
    w.span(35, 38, "3 ps too early", side="left")
    w.span(475, 480, "5 ps to spare", side="right")
    for t in (0, 500):
        w.drop(t, w.bottom("clock at A"))
    for t in (10, 510):
        w.drop(t, y1)
    for t in (38, 475, 480):
        w.drop(t, y2)
    w.drop(35, w.bottom(d))
    w.drop(35, y2, y1)
    w.strip(8)
    w.save(f"{NTS} {GREY} Dotted boxes: where D must be stable.")


def question(name, title, clocks, d, change, stable, scale, desc):
    """An exercise: only the given times. No requirement, slack or verdict is drawn."""
    ticks = sorted({t for _, a, _, b in clocks for t in (a, b)} | {change, stable})
    w = W(name, title, desc, scale, ticks=ticks)
    for label, *edges in clocks:
        w.bit(label, 0, edges)
    data_row(w, d, change, stable, clocks[-1][1], clocks[-1][3])
    for label, a, _, b in clocks:
        w.drop(a, w.bottom(label))
        w.drop(b, w.bottom(label))
    for t in (change, stable):
        w.drop(t, w.bottom(d))
    w.strip(-18)
    w.save(f"{NTS} {GREY}")


def questions():
    question("ch05-ex-slacks", "Exercise: clock and D input of the capturing flip-flop",
             [("CLK", 0, 400, 800)], "D", 60, 730,
             [(-40, 0), (0, 50), (60, 190), (730, 400), (800, 510), (870, 630)],
             "CLK rises at 0 and 800 ps. D holds the old value until 60 ps, may change from 60 to 730 ps, and holds "
             "the new value from 730 ps.")
    question("ch06-ex-skew", "Exercise: two clocks and the D input of FF B",
             [("clock at A", 0, 300, 600), ("clock at B", 15, 315, 615)], "D of FF B", 40, 590,
             [(-20, 0), (0, 40), (15, 95), (40, 195), (300, 265), (315, 320), (590, 390), (600, 435), (615, 490),
              (660, 630)],
             "Clock at A rises at 0 and 600 ps. Clock at B rises at 15 and 615 ps. D of FF B holds the old value "
             "until 40 ps, may change from 40 to 590 ps, and holds the new value from 590 ps.")
    question("ch07-ex-setup", "Exercise: clock and D input of FF B",
             [("CLK", 0, 280, 560)], "D of FF B", 32, 540,
             [(-30, 0), (0, 50), (32, 180), (540, 430), (560, 500), (600, 630)],
             "CLK rises at 0 and 560 ps. D of FF B holds the old value until 32 ps, may change from 32 to 540 ps, "
             "and holds the new value from 540 ps.")
    question("exit-hold", "Question 5: clock and D input",
             [("CLK", 0, 200, 400)], "D", 22, 370,
             [(-30, 0), (0, 50), (22, 160), (370, 410), (400, 500), (440, 630)],
             "CLK rises at 0 and 400 ps. D holds the old value until 22 ps, may change from 22 to 370 ps, and holds "
             "the new value from 370 ps.")


def ch08_undecided():
    # No numbers in the text: the times here only set the drawing order.
    w = W("ch08-undecided", "Three of the possible results when D changes inside the window",
          "D rises from 0 to 1 just before a clock edge, inside the forbidden window. Three of the possible results are drawn. "
          "Normal: Q changes to 1 on time. Late, ends at 1: Q is undecided for a while, then becomes 1. "
          "Late, ends at 0: Q is undecided for a while, then goes back to 0. "
          "Q may also simply stay at 0.",
          [(0, 0), (100, 630)], unit="")
    w.y = 12
    w.bit("CLK", 0, [22, 62])
    w.bit("D", 0, [18])
    w.band("D", 12, 27, "shade")
    w.label("D", 27, 100, "changes inside the forbidden window (shaded)")
    w.bit("Q, normal", 0, [32])
    w.label("Q, normal", 58, 100, "new value, on time")
    w.settle("Q, ends at 1", 32, 58, 1)
    w.label("Q, ends at 1", 58, 100, "new value, but late")
    w.settle("Q, ends at 0", 32, 58, 0)
    w.label("Q, ends at 0", 58, 100, "back to the old value")
    w.drop(22, w.bottom("D"), 12)
    w.drop(32, w.bottom("Q, ends at 0"), w.rows["Q, normal"] - 8)
    w.strip(-16)
    w.save("Three of the possible results of one clock edge. Q may also simply stay at the old value. Not to scale.")


def ch08_counter():
    w = W("ch08-ex-counter", "Exercise: a 3-bit counter goes from 3 to 4",
          "Bit 2 rises from 0 to 1 at 100 ps. Bit 1 falls from 1 to 0 at 104 ps. Bit 0 falls from 1 to 0 at 109 ps. "
          "A dashed line marks the capture at 106 ps.",
          [(95, 25), (115, 625)], ticks=[95, 100, 104, 106, 109, 115])
    for t in range(95, 116):
        w.line(w.x(t), 27, w.x(t), 31, "axis")
    w.bit("bit 2", 0, [100])
    w.bit("bit 1", 1, [104])
    w.bit("bit 0", 1, [109])
    w.drop(106, w.bottom("bit 0") + 6)
    w.strip(2)
    w.note(106, "capture at 106 ps")
    w.strip(-14)
    w.save("To scale: each small step on the time axis is 1 ps.")


def main():
    ch05_slacks()
    ch06_skew()
    questions()
    ch08_undecided()
    ch08_counter()


if __name__ == "__main__":
    main()
