"""Waveforms of chapters 1 to 4. Run: python3 waves_a.py (writes ../src/diagrams/NAME.html)."""
import re
from pathlib import Path

from svgkit import AMP, Wave

OUT = Path(__file__).resolve().parent.parent / "src" / "diagrams"
W = 620     # drawing width in x units, right of the label column


class Fig(Wave):
    def dashed(self, t, y1, y2):
        """Dashed vertical line between two heights."""
        self.o.insert(0, f'<line class="guide" x1="{self.x(t)}" y1="{y1}" x2="{self.x(t)}" y2="{y2}"/>')

    def edge_times(self, label, times):
        """Write the time of each change just below a row."""
        for t in times:
            self.text(self.x(t), self.rows[label] + AMP + 15, f"{t:,}", "middle", "num")


def write(fig, caption=None):
    if not caption:     # no empty strip between the last row (or its edge times) and the next text
        fig.y = max(int(y) for s in fig.o for y in re.findall(r' y2?="(\d+)"', s)) + 4
    cap = f"<figcaption>{caption}</figcaption>\n" if caption else ""
    html = f'<figure class="diagram">\n{fig.svg()}{cap}</figure>\n'
    assert "\n\n" not in html
    (OUT / f"{fig.name}.html").write_text(html)


def ch01_ex_nand():
    f = Fig("ch01-ex-nand", "The two inputs of a NAND gate from 0 to 600 ps",
            "Input A starts at 0, rises at 100 ps and falls at 400 ps. "
            "Input B starts at 0, rises at 200 ps and falls at 500 ps. The output is not drawn.",
            [(0, 0), (600, W)], ticks=range(0, 601, 100))
    f.bit("A", 0, [100, 400])
    f.bit("B", 0, [200, 500])
    for t in range(100, 501, 100):
        f.guide(t)
    write(f)


def ch02_two_delays():
    f = Fig("ch02-two-delays", "Contamination delay and propagation delay of one output",
            "The input changes once. The output keeps its old value for the time tcd after the input change. "
            "Then it may be changing. From the time tpd after the input change, it shows the new value and stays there. "
            "Both delays are measured from the input change, and tpd is longer than tcd.",
            [(-30, 0), (125, W)])
    tcd, tpd = 35, 90
    f.bit("input", 0, [0])
    f.bus("output", [(-30, tcd, "stable", "old value"), (tcd, tpd, "changing", "may be changing"),
                     (tpd, 125, "stable", "new value")])
    out = f.rows["output"] + AMP
    f.strip(4)
    f.span(0, tcd, "tcd (minimum)")
    y1 = f.y
    f.strip(34)
    f.span(0, tpd, "tpd (maximum)")
    f.dashed(0, f.rows["input"] + AMP, f.rows["output"])
    f.dashed(0, out, f.y)
    f.dashed(tcd, out, y1)
    f.dashed(tpd, out, f.y)
    f.strip(6)
    write(f, "Grey box: the output may be changing. Do not trust it.")


def ch02_glitch():
    f = Fig("ch02-glitch", "A false pulse, because the two inputs do not arrive together",
            "The direct input of the XOR rises at 100 ps. The input through the two inverters rises at 116 ps. "
            "Between these times the inputs differ. Output Y answers 20 ps later: it rises at 120 ps and falls at 136 ps.",
            [(88, 0), (148, W)], ticks=[100, 116, 120, 136])
    f.bit("direct input", 0, [100])
    f.bit("delayed input", 0, [116])
    f.bit("Y", 0, [120, 136])
    f.text((f.x(120) + f.x(136)) / 2, f.rows["Y"] + AMP / 2 + 5, "16 ps", "middle", "val")
    f.dashed(100, 31, f.rows["delayed input"] + AMP + 5)
    f.dashed(116, 31, f.rows["delayed input"] + AMP + 5)
    f.dashed(120, 31, f.rows["Y"] + AMP)
    f.dashed(136, 31, f.rows["Y"] + AMP)
    f.strip(-4)
    write(f, "The inputs differ from 100 to 100 + 8 + 8 = 116 ps. The XOR shows this 20 ps later, "
             "so Y is wrongly 1 from 120 to 136 ps.")


def ch02_ex_glitches():
    f = Fig("ch02-ex-glitches", "One measurement of an input and an output",
            "The input rises at 0 ps and stays 1. The output starts at 0. "
            "It rises at 18 ps, falls at 25 ps, rises at 33 ps and falls at 47 ps. Then it stays 0.",
            [(-8, 0), (56, W)], ticks=[0, 18, 25, 33, 47])
    f.bit("input", 0, [0])
    f.bit("output", 0, [18, 25, 33, 47])
    for t in (0, 18, 25, 33, 47):
        f.guide(t)
    write(f)


def clocked(name, title, desc):
    f = Fig(name, title, desc, [(0, 0), (60, W)], unit="ns", ticks=range(0, 61, 10))
    f.bit("CLK / EN", 0, [10, 20, 30, 40, 50])
    return f


CLOCK = "CLK, which is also the latch enable EN, is 1 from 10 to 20 ns, from 30 to 40 ns and from 50 to 60 ns. "


def guides(f):
    for t in range(10, 51, 10):
        f.guide(t)


def ch03_latch_vs_flop():
    f = clocked("ch03-latch-vs-flop", "The same clock and D, read by a latch and by a flip-flop",
                CLOCK + "D is 1 from 14 to 17 ns and from 26 to 44 ns. "
                "The latch output is 1 from 14 to 17 ns and from 30 to 50 ns. "
                "The flip-flop output is 1 from 30 to 50 ns only, so it ignores the short pulse.")
    f.bit("D", 0, [14, 17, 26, 44])
    f.edge_times("D", [14, 17, 26, 44])
    f.bit("Q latch", 0, [14, 17, 30, 50])
    f.edge_times("Q latch", [14, 17])
    f.bit("Q flip-flop", 0, [30, 50])
    guides(f)
    write(f)


EX_D = [8, 13, 18, 35, 55]


def ch03_ex_question():
    f = clocked("ch03-ex-question", "Clock and D for the exercise",
                CLOCK + "D is 1 from 8 to 13 ns, from 18 to 35 ns, and from 55 ns onwards. Q is not drawn.")
    f.bit("D", 0, EX_D)
    f.edge_times("D", EX_D)
    guides(f)
    write(f)


def ch03_ex_answer():
    f = clocked("ch03-ex-answer", "Solution: the outputs of the latch and of the flip-flop",
                CLOCK + "D is 1 from 8 to 13 ns, from 18 to 35 ns, and from 55 ns onwards. "
                "The latch output rises at 10, falls at 13, rises at 18, falls at 35 and rises at 55 ns. "
                "The flip-flop output rises at 10 ns and falls at 50 ns.")
    f.bit("D", 0, EX_D)
    f.edge_times("D", EX_D)
    f.bit("Q latch", 0, [10, 13, 18, 35, 55])
    f.edge_times("Q latch", [13, 18, 35, 55])
    f.bit("Q flip-flop", 0, [10, 50])
    guides(f)
    write(f)


def ch04_window():
    # Real values of the worked example: setup 30, hold 28, clock-to-Q 25 to 50, edge at 0.
    f = Fig("ch04-window", "Setup time, hold time and clock-to-Q around one rising clock edge",
            "D must be stable from the time tsetup before the clock edge until the time thold after it. "
            "Outside this interval, D may change. "
            "Q keeps its old value until tcq_min after the clock edge. Then it may be changing. "
            "From tcq_max after the clock edge, Q shows the new value.",
            [(-75, 0), (80, W)])
    f.bus("D", [(-75, -30, "changing", "may change"), (-30, 28, "stable", "must be stable"),
                (28, 80, "changing", "may change")])
    f.band("D", -30, 0, "setup")
    f.band("D", 0, 28, "hold")
    f.strip(2)
    f.span(-30, 0, "tsetup", "setup")
    f.span(0, 28, "thold", "hold")
    f.strip(18)
    f.bit("CLK", 0, [0])
    f.bus("Q", [(-75, 25, "stable", "old value"), (25, 50, "changing", "may change"),
                (50, 80, "stable", "new value")])
    q = f.rows["Q"] + AMP
    f.strip(4)
    f.span(0, 25, "tcq_min")
    y1 = f.y
    f.strip(34)
    f.span(0, 50, "tcq_max")
    f.dashed(0, f.rows["D"] + AMP + 5, f.rows["CLK"])
    f.dashed(0, f.rows["CLK"] + AMP, f.y)
    f.dashed(25, q, y1)
    f.dashed(50, q, f.y)
    f.strip(6)
    write(f, "Grey boxes: the signal may change there. The dashed line in the middle is the clock edge.")


def ch04_ex_edges():
    # The same 1.6 units per ps near every clock edge; the quiet parts between them are shorter.
    f = Fig("ch04-ex-edges", "Three clock edges and three changes of D",
            "CLK rises at 1,000 ps, 1,500 ps and 2,000 ps. D starts as V0. "
            "It changes to V1 at 955 ps, to V2 at 1,480 ps and to V3 at 2,060 ps.",
            [(900, 0), (930, 30), (1030, 190), (1450, 255), (1530, 383), (1970, 448), (2080, 624), (2090, 630)],
            ticks=[1000, 1500, 2000])
    f.bit("CLK", 0, [1000, 1250, 1500, 1750, 2000])
    f.bus("D", [(900, 955, "stable", "V0"), (955, 1480, "stable", "V1"),
                (1480, 2060, "stable", "V2"), (2060, 2090, "stable", "V3")])
    f.edge_times("D", [955, 1480, 2060])
    for t in (1000, 1500, 2000):
        f.guide(t)
    write(f, "Not to scale; use the times.")


def main():
    for make in (ch01_ex_nand, ch02_two_delays, ch02_glitch, ch02_ex_glitches, ch03_latch_vs_flop,
                 ch03_ex_question, ch03_ex_answer, ch04_window, ch04_ex_edges):
        make()


if __name__ == "__main__":
    main()
