"""Waveforms of chapters 17 and 45. Writes ../src/diagrams/NAME.html."""
from svgkit import AMP
from waves_b import NTS, W


def corner_pulse():
    w = W("corner-pulse", "One clock pulse before and after ten buffers, at TT and at SF",
          "The input pulse is high from 0 to 250 ps. After ten buffers at TT it is high from 400 to 650 ps, which is "
          "still 250 ps. After ten buffers at SF it is high from 440 to 610 ps, which is only 170 ps. It starts 40 ps "
          "later and ends 40 ps earlier than at TT.",
          [(-20, 0), (760, 630)], ticks=[0, 250, 400, 440, 610, 650])
    for label, a, b in (("clock in", 0, 250), ("out at TT", 400, 650), ("out at SF", 440, 610)):
        w.bit(label, 0, [a, b])
        w.label(label, a, b, f"{b - a} ps")
    w.strip(-4)
    y1 = w.y - 4
    w.span(400, 440, "40 ps late", side="left")
    w.span(610, 650, "40 ps early", side="right")
    for t in (400, 440, 610, 650):
        w.drop(t, y1)
    w.strip(8)
    w.save("To scale. Only one clock pulse is drawn. At SF the start and the end move by 40 ps in opposite "
           "directions, so the average delay stays typical while the pulse becomes 80 ps shorter.")


def half_cycle():
    w = W("capstone-half-cycle", "The path has only the high time of the clock",
          "Both clocks rise at 0 and at 625 ps. The clock of the good part falls at 312.5 ps. The clock of part 17 falls "
          "at 268.75 ps. The data is ready at 285 ps, with setup included. This is 27.5 ps before the falling edge of the "
          "good part, and 16.25 ps after the falling edge of part 17.",
          [(-20, 0), (0, 30), (268.75, 215), (285, 295), (312.5, 415), (625, 570), (650, 620)],
          ticks=[0, (268.75, "268.75"), 285, (312.5, "312.5"), 625])
    w.bit("clock, good", 0, [0, 312.5, 625])
    w.bit("clock, part 17", 0, [0, 268.75, 625])
    w.bus("data", [(-20, 0, "stable", ""), (0, 285, "changing", "on its way"), (285, 650, "stable", "ready")])
    y1 = w.y - 4
    w.span(268.75, 285, "16.25 ps too late", side="left")
    w.strip(28)
    y2 = w.y - 4
    w.span(285, 312.5, "27.5 ps to spare", side="right")
    w.drop(0, w.rows["data"] + AMP + 5)
    w.drop(268.75, y1)
    w.drop(285, y2)
    w.drop(312.5, y2)
    w.strip(8)
    w.save(f"{NTS} The falling edge captures the data. “Ready” means 285 ps: clock-to-Q, logic and setup together.")


def main():
    corner_pulse()
    half_cycle()


if __name__ == "__main__":
    main()
