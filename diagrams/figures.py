"""Plots, block diagrams, circuits and sketches. Run: python3 figures.py

Each function below draws one figure and has the name of the figure, with _ for -. Only the drawing
is replaced in src/figures/NAME.html or in the chapter: edit title, description and caption there.
"""
import re
from pathlib import Path

from plain import Fig, replace_drawing

SRC = Path(__file__).resolve().parent.parent / "src"
FIGURES = []


def figure(f):
    FIGURES.append(f)
    return f


def ticks(start, step, labels):
    return [(start + i * step, str(s)) for i, s in enumerate(labels)]


# ---------- plots ----------

@figure
def adc_steps(f):
    f.axes(80, 500, 310, 20, ticks(80, 100, (0, 200, 400, 600, 800)), ticks(310, -38, range(8)), "Input voltage (mV)", "Output code")
    ideal, moved = [(80, 310)], [(80, 313)]
    for i in range(1, 8):
        ideal += [(80 + 50 * i, 348 - 38 * i), (80 + 50 * i, 310 - 38 * i)]
        moved += [(105 + 50 * i, 351 - 38 * i), (105 + 50 * i, 313 - 38 * i)]
    f.line(*ideal, (480, 44))
    f.line(*moved, (480, 47), cls="wave second")
    f.lab(300, 70, "ideal", "end")
    f.lab(360, 240, "50 mV offset", "start")


@figure
def ber_bathtub(f):
    f.axes(100, 600, 250, 30, ticks(100, 125, (0, 25, 50, 75, 100)), [(60, "10⁻³"), (140, "10⁻⁶"), (220, "10⁻⁹")], "Sampling time (ps)", "BER")
    for p in ([(170, 60), (190, 140), (205, 220)], [(495, 220), (510, 140), (530, 60)]):
        f.line(*p)
        for q in p:
            f.dot(*q, 4)
    f.line((180, 80), (520, 80), cls="axis", arrow="both")
    f.line((213, 204), (487, 204), cls="axis", arrow="both")
    f.lab(350, 100, "72 ps open at 10⁻³")
    f.lab(350, 194, "58 ps open at 10⁻⁹")


@figure
def corner_map(f):
    f.axes(110, 590, 350, 30, [(180, "slow"), (340, "typical"), (500, "fast")], [(302, "slow"), (190, "typical"), (78, "fast")], "NMOS speed", "PMOS speed")
    f.o.append('<ellipse class="shade" cx="340" cy="190" rx="175" ry="70" transform="rotate(-35 340 190)"/>')
    f.path("M 180 302 L 500 302 L 500 78 L 180 78 Z", "guide")
    for x, y, s, tx, ty in ((180, 302, "SS", 180, 326), (500, 78, "FF", 500, 64), (340, 190, "TT", 358, 180), (180, 78, "SF", 180, 64), (500, 302, "FS", 500, 326)):
        f.dot(x, y, 4)
        f.lab(tx, ty, s)


@figure
def correlation_plot(f):
    f.axes(80, 560, 330, 20, ticks(80, 150, (0, 200, 400, 600)), ticks(330, -100, (0, 200, 400, 600)), "Model delay (ps)", "Silicon delay (ps)")
    f.line((80, 330), (530, 30), cls="wave second")
    f.line((80, 317.5), (455, 55))
    for x, y, s in ((155, 265, "A"), (230, 214, "D"), (305, 160, "B"), (342.5, 132, "F"), (455, 55, "C")):
        f.dot(x, y, 4)
        f.lab(x - 12, y - 8, s)
    f.dot(380, 65, 4)
    f.lab(366, 62, "E")
    f.lab(420, 150, "silicon equals model", "start")


@figure
def diode_curve(f):
    f.axes(60, 580, 250, 30, [(220, "0"), (355, "0.3"), (490, "0.6")], xl="Voltage (V)", yl="Current")
    f.line((220, 250), (220, 30), cls="axis")
    p = [(420, 249), (448, 246), (464, 238), (476, 222), (486, 194), (494, 150), (500, 100), (505, 40)]
    f.smooth([(60, 252), (220, 250)] + p)
    f.smooth([(60, 256), (220, 250)] + [(x - 54, y) for x, y in p], "wave second")
    f.lab(516, 60, "25 °C", "start")
    f.lab(436, 60, "85 °C", "end")
    f.lab(130, 236, "reverse")
    f.lab(290, 236, "forward")


@figure
def droop(f):
    f.axes(120, 690, 230, 20, yt=[(200, "720"), (120, "760"), (40, "800")], yl="Voltage (mV)")
    f.path("M 120 48 L 220 48 C 232 60 236 168 252 168 C 270 168 276 74 300 72 C 322 72 334 104 360 102 C 390 98 420 88 460 88 L 690 88")
    f.steps(120, 300, [(222, 262)], 690)
    f.lab(160, 68, "796")
    f.lab(252, 188, "736: droop")
    f.lab(580, 78, "776: steady IR drop")
    f.text(108, 286, "current", "end")
    f.text(165, 292, "2 A", cls="num")
    f.text(560, 254, "12 A", cls="num")
    f.text(405, 330, "Time (some hundred nanoseconds in total)")


@figure
def eye_diagram(f):
    for s in ("M 70 70 C 130 70 180 70 340 70 C 500 70 550 70 610 70", "M 70 230 C 130 230 180 230 340 230 C 500 230 550 230 610 230",
              "M 70 70 C 110 74 120 230 230 230 L 450 230 C 560 230 570 74 610 70", "M 70 230 C 110 226 120 70 230 70 L 450 70 C 560 70 570 226 610 230",
              "M 70 86 C 126 92 140 214 250 214 L 430 214 C 544 214 556 92 610 86", "M 70 214 C 126 208 140 86 250 86 L 430 86 C 544 86 556 208 610 214",
              "M 70 78 C 118 82 130 222 240 222 L 440 222 C 552 222 562 82 610 78", "M 70 222 C 118 218 130 78 240 78 L 440 78 C 552 78 562 218 610 222",
              "M 70 90 C 136 98 152 210 262 210 L 418 210 C 532 210 548 98 610 90", "M 70 210 C 136 202 152 90 262 90 L 418 90 C 532 90 548 202 610 210"):
        f.path(s, "axis")
    f.path("M 230 150 L 285 115 L 395 115 L 450 150 L 395 185 L 285 185 Z", "changing")
    f.line((330, 150), (350, 150))
    f.line((340, 140), (340, 160))
    f.text(340, 134, "mask")
    for p in ([(340, 90), (642, 90)], [(340, 210), (642, 210)], [(147, 150), (147, 264)], [(536, 150), (536, 264)]):
        f.line(*p, cls="guide")
    f.line((634, 90), (634, 210), cls="axis", arrow="both")
    f.line((147, 256), (536, 256), cls="axis", arrow="both")
    f.text(646, 155, "eye height", "start")
    f.lab(340, 249, "eye width")
    f.line((80, 284), (600, 284))
    for x, s in ((140, "0"), (340, "50"), (540, "100")):
        f.line((x, 284), (x, 289), cls="axis")
        f.text(x, 305, s, cls="num")
    f.text(340, 329, "Time in the bit (ps)")
    f.text(60, 75, "1", "end", "num")
    f.text(60, 235, "0", "end", "num")


@figure
def life_bathtub(f):
    f.axes(80, 620, 230, 25, yl="Failure rate")
    f.line((200, 40), (200, 230), cls="guide")
    f.line((480, 40), (480, 230), cls="guide")
    f.path("M 90 45 C 110 130 150 185 200 194 C 260 200 420 200 480 194 C 540 186 580 130 605 50")
    for x, s in ((140, "early failures"), (340, "useful life"), (550, "wear-out")):
        f.text(x, 251, s)
    f.text(340, 178, "rare, random events")
    f.text(350, 279, "Time in use")


@figure
def mosfet_curves(f):
    X, Y = lambda v: 80 + 360 * v, lambda i: 270 - 1.5 * i
    f.axes(80, 540, 270, 20, [(X(v), f"{v:g}") for v in (0, .4, .8, 1.2)], [(Y(i), str(i)) for i in (0, 40, 90, 160)], "{V_DS} (V)", "{I_D} (µA)")
    for vgs in (.8, 1.0, 1.2):
        vov = vgs - .4
        sat = 250 * vov ** 2                      # square law, K = 250 µA for one volt squared
        pts = [(vov * i / 30, 250 * (2 * vov - vov * i / 30) * vov * i / 30) for i in range(31)]
        f.line(*[(X(v), Y(i)) for v, i in pts], (X(1.2), Y(sat)))
        f.text(520, Y(sat) + 5, "{V_GS} = %.1f V" % vgs, "start")
    f.line(*[(X(.8 * i / 30), Y(250 * (.8 * i / 30) ** 2)) for i in range(31)], cls="guide")
    f.lab(430, 190, "saturation")
    f.lab(120, 60, "linear")


@figure
def noise_average(f):
    f.axes(80, 620, 220, 20, yt=[(220, "490"), (120, "500"), (20, "510")], yl="Reading (mV)", grid="")
    f.line((80, 120), (620, 120), cls="guide")
    for i, y in enumerate((80, 130, 110, 50, 100, 150, 90, 120, 60, 140, 100, 70, 160, 90, 110, 40)):
        f.dot(100 + 15 * i, y, 4)
    for i, y in enumerate((98, 106, 100, 92, 102, 96, 105)):
        f.dot(400 + 30 * i, y, 4)
    f.text(616, 138, "true value", "end")
    f.text(212, 245, "single readings")
    f.text(490, 245, "averages of 16")


@figure
def power_split(f):
    f.rect(90, 195, 440, 45, "shade")
    f.axes(90, 530, 240, 10, ticks(90, 130, (0, 500, "1,000", "1,500")), [(195, "0.30"), (135, "0.70"), (75, "1.10"), (15, "1.50")], "Clock frequency (MHz)", "Current (A)")
    f.line((220, 135), (480, 15))
    f.line((90, 195), (220, 135), cls="wave second")
    for x, y in ((220, 135), (350, 75), (480, 15)):
        f.dot(x, y, 4)
    f.text(420, 223, "static part")
    f.lab(420, 160, "dynamic part")


@figure
def rc_step(f):
    X, Y = lambda t: 80 + 100 * t, lambda v: 250 - 200 * v
    e = 2.718281828
    f.axes(80, 600, 250, 25, [(80, "0"), (149, "0.69"), (180, "1"), (280, "2"), (380, "3"), (480, "4"), (580, "5")],
           [(250, "0"), (150, "50"), (123.6, "63"), (50, "100")], "Time, in time constants RC", "Voltage (%)", grid="")
    f.line((80, 50), (600, 50), cls="guide")
    f.line((180, 250), (180, 123.6), (80, 123.6), cls="guide")
    f.line((149, 250), (149, 150), (80, 150), cls="guide")
    f.line(*[(X(t / 20), Y(1 - e ** (-t / 20))) for t in range(101)])


@figure
def reflection_steps(f):
    f.axes(90, 620, 260, 30, [(90, "0"), (150, "1"), (270, "3"), (390, "5"), (510, "7")], [(260, "0"), (110, "1")], "Time, in wire delays {T_d}", "Voltage (V)", grid="")
    f.line((90, 110), (620, 110), cls="guide")
    f.steps(90, 260, [(150, 60), (270, 126.7), (390, 104.4), (510, 111.8)], 620)
    for x, y, s in ((210, 50, "1.333"), (330, 146, "0.889"), (450, 95, "1.037"), (566, 132, "0.988")):
        f.lab(x, y, s)


@figure
def rlc_ringing(f):
    f.axes(80, 580, 250, 30, [(80, "0"), (160, "1"), (320, "3"), (480, "5")], [(250, "0"), (130, "1")], "Time (ns)", "Voltage (V)", grid="")
    f.line((80, 130), (580, 130), cls="guide")
    f.path("M 80 250 C 96 250 108 215 118 160 C 128 105 140 70 160 70 C 180 70 188 100 200 130 C 212 156 222 160 240 160 C 258 160 268 142 280 130 C 292 118 304 115 320 115 C 340 115 348 124 360 130 C 372 136 384 137.5 400 137.5 C 420 137.5 440 126 480 126.3 C 520 127 540 131 580 130")
    f.path("M 80 250 C 130 240 160 185 220 158 C 290 134 380 131 580 130", "wave second")
    for x, y, s in ((160, 60, "1.5"), (240, 182, "0.75"), (320, 105, "1.125"), (445, 108, "little damping"), (445, 162, "more damping")):
        f.lab(x, y, s)


@figure
def skew_lot_map(f):
    f.axes(100, 560, 340, 20, [(170, "-10"), (330, "0"), (490, "+10")], [(320, "-10"), (180, "0"), (40, "+10")], "NMOS current compared with typical (%)", "PMOS current (%)")
    for x, y, s, tx in ((170, 320, "SS", 146), (490, 40, "FF", 516), (170, 40, "SF", 146), (490, 320, "FS", 516), (330, 180, "TT", 316)):
        f.rect(x - 6, y - 6, 12, 12)
        f.lab(tx, y + (5 if s != "TT" else -10), s)
    f.line((178, 45), (260, 92), cls="axis", arrow="end")
    for x, y in ((202, 306), (474, 68), (266, 96), (474, 292), (346, 180)):
        f.dot(x, y, 4)
    f.lab(276, 114, "-4, +6", "start")


@figure
def subthreshold(f):
    f.axes(90, 540, 290, 20, ticks(90, 100, ("0", "0.18", "0.36", "0.54", "0.72")), ticks(280, -50, ("1 nA", "10 nA", "100 nA", "1 µA", "10 µA", "100 µA")), "{V_GS} (V)", "{I_D}")
    f.line((90, 280), (270, 100))
    f.smooth([(270, 100), (300, 80), (340, 65), (400, 52), (465, 43), (540, 36)])
    f.line((90, 230), (220, 100), cls="wave second")
    f.smooth([(220, 100), (250, 80), (290, 65), (350, 52), (415, 43), (490, 36), (540, 33)], "wave second")
    f.lab(246, 160, "standard {V_t}", "start")
    f.lab(146, 120, "low {V_t}")


@figure
def temp_inversion(f):
    f.axes(90, 610, 290, 30, ticks(110, 160, ("0.5", "0.6", "0.7", "0.8")), [(266, "1"), (166, "2"), (66, "3")], "Supply voltage (V)", "Delay factor")
    f.path("M 110 59 C 150 118 210 178 270 206 C 330 233 380 247 430 257 C 490 268 540 274 590 282", "wave second")
    f.path("M 110 159 C 150 176 210 196 270 205 C 330 217 380 226 430 232 C 490 241 540 246 590 250")
    for x, y in ((110, 59), (270, 206), (430, 257), (590, 282), (110, 159), (430, 232), (590, 250)):
        f.dot(x, y, 4)
    f.lab(136, 74, "-40 °C", "start")
    f.lab(450, 220, "125 °C", "start")
    f.lab(180, 250, "cold is slower")
    f.lab(400, 190, "hot is slower")


@figure
def variation_bell(f):
    f.rect(270, 40, 140, 180, "shade")
    f.axes(90, 590, 220, 40, ticks(130, 70, (85, 90, 95, 100, 105, 110, 115)), yl="Number of dies")
    f.line(*[(130 + 3.5 * i, 220 - 160 * 2.718281828 ** (-((i - 60) / 20) ** 2 / 2)) for i in range(121)])
    for x, s in ((130, "-3 sigma"), (270, "-1 sigma"), (340, "mean"), (410, "+1 sigma"), (550, "+3 sigma")):
        f.text(x, 260, s)
    f.text(340, 285, "Path delay of the die (ps)")
    f.text(340, 28, "about 68 % inside the shaded band")


@figure
def vmin_curve(f):
    p = [(100, 240), (180, 240), (260, 240), (340, 220), (420, 186.7), (500, 146.7), (580, 93.3)]
    f.path("M " + " L ".join(f"{x} {y}" for x, y in p) + " L 580 40 L 100 40 Z", "shade")
    f.axes(90, 600, 280, 30, ticks(100, 80, ("0.8", "1.0", "1.2", "1.4", "1.6", "1.8", "2.0")), [(253.3, "0.60"), (186.7, "0.70"), (120, "0.80"), (53.3, "0.90")], "Clock frequency (GHz)", "Supply at the chip (V)")
    f.line(*p)
    for q in p:
        f.dot(*q, 4)
    f.text(220, 108, "pass")
    f.text(540, 232, "fail")
    f.lab(140, 260, "floor")


@figure
def zero_failures(f):
    f.axes(130, 600, 260, 30, ticks(130, 90, (0, 10, 20, 30, 40, 50)), xl="Highest failure share that still fits with zero failures (%, 95 % confidence)")
    for i, (parts, w, s) in enumerate(((5, 405, "45"), (10, 233, "26"), (30, 86, "9.5"), (100, 27, "3.0"), (300, 9, "1.0"))):
        y = 42 + 44 * i
        f.rect(130, y, w, 28, "blank")
        f.rect(130, y, w, 28, "changing")
        f.text(120, y + 19, f"{parts} parts", "end")
        f.lab(140 + w, y + 19, s + " %", "start")


@figure
def gr_be(f):
    f.axes(80, 560, 260, 30, ticks(80, 120, range(5)), [(260, "0"), (160, "1"), (60, "2")], "Length of the rest (ms)", "Energy (mJ)")
    f.line((305, 166), (305, 260), cls="guide")
    f.line((80, 260), (560, 60))
    f.line((80, 251), (560, 231), cls="wave second")
    f.line((80, 170), (560, 162), cls="wave third")
    f.dot(104, 250, 4)
    f.dot(305, 166.2, 4)
    f.lab(440, 98, "clock gated", "end")
    f.lab(480, 186, "power gated")
    f.lab(480, 224, "retention")
    f.lab(294, 152, "1.9 ms", "end")
    f.lab(92, 226, "0.2 ms", "start")


@figure
def hr_bal(f):
    f.axes(80, 630, 300, 30, ticks(80, 125, (25, 50, 75, 100, 125)), ticks(300, -60, (0, 10, 20, 30, 40)), "Junction temperature (°C)", "Power (W)")
    f.smooth([(80, 198), (205, 192), (330, 180), (405, 167.6), (455, 156), (505, 140.6), (555, 120.4), (605, 93.7), (630, 77.4)])
    f.line((80, 300), (630, 36), cls="wave second")
    f.line((80, 300), (630, 135), cls="wave third")
    f.dot(330, 180, 4)
    f.lab(96, 170, "heat produced", "start")
    f.lab(470, 88, "removed, 2.5 K/W", "end")
    f.lab(490, 204, "removed, 4 K/W", "start")
    f.lab(322, 166, "balance", "end")


@figure
def mp_line(f):
    f.axes(80, 600, 280, 30, ticks(80, 110, ("0", "0.5", "1.0", "1.5", "2.0")), ticks(280, -60, (0, 5, 10, 15, 20)), "Clock frequency (GHz)", "Power (W)")
    f.line((80, 232), (520, 40))
    p = [(80, 267), (190, 214.5), (300, 160), (410, 102.4), (520, 40)]
    f.line(*p, cls="wave second")
    for (x, y), s in zip(p, (28, 39, 50, 62, 75)):
        f.dot(x, y, 4)
        f.lab(x + 14, y + (8 if x == 80 else 20), f"{s} °C", "start")
    f.lab(230, 134, "held at 75 °C", "end")


@figure
def mt_cal(f):
    f.axes(80, 560, 280, 30, [(130, "25"), (383.5, "75.7"), (505, "100")], [(248.8, "22"), (124, "70"), (64.2, "93")], "True temperature (°C)", "Reading (°C)", grid="")
    f.line((130, 241), (505, 46), cls="wave second")
    f.line((130, 248.8), (505, 64.2))
    f.line((80, 124), (383.5, 124), (383.5, 280), cls="guide")
    f.dot(130, 248.8, 4)
    f.dot(505, 64.2, 4)
    f.text(416, 74, "ideal sensor", "end")
    f.text(436, 122, "real sensor", "start")


@figure
def pb_bars(f):
    f.axes(90, 600, 220, 20, yt=[(220, "0"), (130, "10"), (40, "20")], yl="Power (W)")
    for x, top, mid, dyn, leak, name, how, energy in ((130, 40, 76, "dynamic 16", "leakage 4", "A", "2.0 GHz, 0.80 V", "2 s: 40 J"), (300, 112, 148, "dynamic 8", "leakage 4", "B", "1.0 GHz, 0.80 V", "4 s: 48 J"),
                                                      (470, 164.2, 179.5, "4.5", "", "C", "1.0 GHz, 0.60 V", "4 s: 25 J")):
        f.rect(x, top, 90, 220 - top, "blank")
        f.rect(x, mid, 90, 220 - mid, "changing")
        f.rect(x, top, 90, mid - top)
        f.text(x + 45, (mid + 220) / 2 + 5, dyn)
        if leak:
            f.text(x + 45, (top + mid) / 2 + 5, leak)
        f.text(x + 45, 242, name, cls="name")
        f.text(x + 45, 261, how)
        f.text(x + 45, 280, energy)
    f.lab(568, 177, "1.7", "start")


@figure
def th_step(f):
    X, Y = lambda t: 80 + 2.8 * t, lambda c: 370 - 4 * c
    e = 2.718281828
    f.axes(80, 640, 270, 30, [(X(t), str(t)) for t in (0, 50, 100, 150, 200)], [(Y(c), s) for c, s in ((25, "25"), (35, "35"), (56.6, "56.6"), (75, "75"))], "Time after the start of the workload (s)", "Temperature (°C)", grid="")
    f.line((80, 70), (640, 70), cls="guide")
    f.line((80, 143.6), (220, 143.6), (220, 270), cls="guide")
    f.line(*[(X(t), Y(75 - 50 * e ** (-t / 50))) for t in range(0, 201, 2)])
    f.line((80, 270), *[(X(t), Y(75 - 40 * e ** (-t / 40))) for t in range(0, 201, 2)], cls="wave second")
    f.lab(200, 108, "two stages", "end")
    f.lab(300, 140, "one stage", "start")


@figure
def tc_saw(f):
    f.axes(80, 600, 250, 40, [(80, "0"), (143.5, "35"), (323.9, "136"), (387.4, "171"), (567.8, "271")], [(220, "85"), (150, "90"), (80, "95")], "Time (s)", "Temperature (°C)", grid="y")
    for p in ([(80, 220), (98, 174), (116, 133.3), (143.5, 80)], [(143.5, 80), (179.5, 123.4), (215.5, 157.1), (251.5, 183.5), (287.5, 203.9), (323.9, 220)],
              [(323.9, 220), (341.9, 174), (359.9, 133.3), (387.4, 80)], [(387.4, 80), (423.4, 123.4), (459.4, 157.1), (495.4, 183.5), (531.4, 203.9), (567.8, 220)]):
        f.smooth(p)
    f.line((80, 150), (600, 150), cls="wave second")
    for x, s in ((112, "2 GHz"), (236, "1 GHz"), (355, "2 GHz"), (480, "1 GHz")):
        f.text(x, 64, s)
    f.text(606, 155, "1.28 GHz", "start")


def cells(f, x0, y0, w, h, rows, n):
    """Shmoo: rows holds the passing columns of each row, from the top."""
    for r, ok in enumerate(rows):
        for q in range(n):
            if q in ok:
                f.rect(x0 + q * w, y0 + r * h, w, h, "shade")
            f.text(x0 + (q + .5) * w, y0 + (r + .5) * h + 4.5, "P" if q in ok else "F", cls="small")
    for r in range(1, len(rows)):
        f.line((x0, y0 + r * h), (x0 + n * w, y0 + r * h), cls="grid")
    for q in range(1, n):
        f.line((x0 + q * w, y0), (x0 + q * w, y0 + len(rows) * h), cls="grid")
    f.rect(x0, y0, n * w, len(rows) * h)


@figure
def shmoo_types(f):
    stairs = [range(k) for k in (6, 6, 5, 5, 4, 3, 2)]
    hole = [set(r) - ({2} if i in (3, 4) else set()) for i, r in enumerate(stairs)]
    for x, title, rows in ((50, "1: slope", stairs), (236, "2: top row fails", [()] + stairs[1:]), (422, "3: wall", stairs[:5] + [(), ()]), (608, "4: hole", hole)):
        cells(f, x, 40, 23, 20, rows, 6)
        f.text(x + 69, 28, title)
        for q, s in ((0, "1.0"), (5, "2.0")):
            f.text(x + 23 * q + 11.5, 199, s, cls="num")
    for y, s in ((55, "0.90"), (135, "0.70"), (175, "0.60")):
        f.text(42, y, s, "end", "num")
    f.text(398, 224, "Clock frequency (GHz)")
    f.text(0, 110, "Supply (V)", turn=True)


@figure
def capstone_shmoo(f):
    for x, title, k in ((90, "good part", (6, 6, 6, 5, 4)), (400, "part 17", (6, 6, 5, 4, 3))):
        cells(f, x, 40, 30, 26, [range(i) for i in k], 6)
        f.text(x + 90, 28, title)
        for i in range(5):
            f.text(x - 8, 58 + 26 * i, f"{.85 - .05 * i:.2f}", "end", "num")
        for q in range(6):
            f.text(x + 15 + 30 * q, 189, f"{.8 + .2 * q:.1f}", cls="num")
        f.text(x + 90, 213, "Clock frequency (GHz)")
        f.text(x - 50, 105, "Supply (V)", turn=True)


# ---------- waveforms that are not generated from exact times ----------

@figure
def dvfs_order(f):
    f.time_axis(120, 740, 31, [(120, "0"), (180, "10"), (320, "30"), (390, "40"), (600, "70"), (635, "75")], "time (µs)")
    f.rect(320, 38, 70, 172, "shade")
    f.rect(600, 38, 35, 172, "shade")
    f.line((120, 112), (180, 112), (320, 62), (635, 62), (740, 99.5))
    f.steps(120, 204, [(390, 154), (600, 204)], 740)
    f.text(108, 94, "voltage", "end")
    f.text(108, 184, "clock", "end")
    for x, y, s in ((150, 104, "0.70 V"), (490, 54, "0.80 V"), (180, 196, "1.0 GHz"), (490, 146, "1.6 GHz")):
        f.text(x, y, s, cls="num")


@figure
def hysteresis(f):
    for y, s in ((60, "520 mV"), (90, "500 mV"), (120, "480 mV")):
        f.line((130, y), (690, y), cls="guide")
        f.text(118, y + 5, s, "end", "num")
    f.line((130, 165), (180, 140), (210, 148), (260, 105), (290, 80), (320, 100), (350, 76), (380, 98), (420, 50), (450, 62), (500, 35), (560, 42), (620, 25), (690, 28))
    f.text(118, 160, "input", "end")
    f.steps(130, 220, [(278, 196), (305, 220), (332.5, 196), (369, 220), (386.7, 196)], 690)
    f.text(118, 213, "one level", "end")
    f.steps(130, 274, [(411.7, 250)], 690)
    f.text(118, 267, "hysteresis", "end")


@figure
def isi_bits(f):
    f.steps(110, 70, [(260, 40), (335, 70), (410, 40), (635, 70)], 710)
    for i, s in enumerate("00101110"):
        f.text(147 + 75 * i, 28, s, cls="num")
    f.line((110, 250), (710, 250), cls="axis")
    f.line((110, 175), (710, 175), cls="guide")
    f.line((110, 100), (710, 100), cls="guide")
    f.path("M 110 250 L 260 250 C 280 205 310 172 335 160 C 352 188 380 208 410 214 C 428 176 460 154 485 145.6 C 505 132 535 122 560 118.2 C 585 111 610 108.5 635 107.3 C 652 152 680 181 710 192.9")
    for x, y in ((185, 250), (260, 250), (335, 160), (410, 214), (485, 145.6), (560, 118.2), (635, 107.3), (710, 192.9)):
        f.dot(x, y, 4)
    f.text(98, 60, "sent", "end")
    f.text(98, 217, "received", "end")
    for y, s in ((100, "1.0"), (175, "0.5"), (250, "0")):
        f.text(98, y + 5, s, "end", "num")
    for x, y, s in ((335, 147, "0.60"), (410, 234, "0.24"), (485, 132, "0.70"), (560, 140, "0.88"), (622, 130, "0.95"), (690, 213, "0.38")):
        f.lab(x, y, s)
    f.text(410, 280, "dots: sampling at the end of each bit")


@figure
def jitter_edges(f):
    for i in range(5):
        f.line((130 + 140 * i, 40), (130 + 140 * i, 182), cls="guide")
    f.steps(110, 70, [(130 + 70 * i, 70 if i % 2 else 46) for i in range(9)], 740)
    f.steps(110, 140, [(130, 116), (204, 140), (278.4, 116), (346, 140), (414.2, 116), (478, 140), (541.6, 116), (616, 140), (690, 116)], 740)
    f.text(98, 64, "ideal", "end")
    f.text(98, 134, "real", "end")
    f.text(98, 164, "period", "end")
    f.text(98, 200, "error (ps)", "end")
    for x, s in ((204, "510 ps"), (346, "495 ps"), (478, "485 ps"), (616, "510 ps")):
        f.text(x, 164, s, cls="num")
    for x, s in ((130, "0"), (270, "+10"), (410, "+5"), (550, "-10"), (690, "0")):
        f.text(x, 200, s, cls="num")
    f.text(410, 226, "edge errors are drawn three times too large")


@figure
def power_sequence(f):
    X = lambda ms: 150 + 58 * ms
    f.time_axis(150, 740, 31, [(X(t), str(t)) for t in (0, 1, 3, 5, 6, 8, 10)], "time (ms)")
    for t in (1, 3, 5, 6, 8):
        f.line((X(t), 38), (X(t), 278), cls="guide")
    f.line((150, 74), (208, 74), (266, 50), (740, 50))
    f.line((150, 124), (324, 124), (382, 100), (740, 100))
    f.steps(150, 174, [(440, 150)], 740)
    f.line((150, 224), (382, 224))
    f.rect(382, 200, 116, 24, "changing")
    p, x, up = [(498, 224)], 498, True
    while x + 10 <= 740:                          # 0 to 1 in 2.5 px, 5 px flat, and back
        p += [(x + 2.5, 200), (x + 7.5, 200)] if up else [(x + 2.5, 224), (x + 7.5, 224)]
        x, up = x + 10, not up
    f.line(*p)
    f.steps(150, 274, [(614, 250)], 740)
    for i, s in enumerate(("core supply", "I/O supply", "power good", "ref. clock", "reset (0 = active)")):
        f.text(138, 67 + 50 * i, s, "end")


# ---------- circuits and structures ----------

@figure
def divider(f):
    f.line((150, 34), (150, 56))
    f.resistor(150, 80, True)
    f.line((150, 104), (150, 156))
    f.resistor(150, 180, True)
    f.line((150, 204), (150, 228))
    f.ground(150, 228)
    f.dot(150, 130)
    f.line((150, 130), (236, 130))
    f.circle(240, 130, 4)
    f.text(150, 24, "{V_in}")
    f.text(252, 135, "{V_out}", "start")
    f.text(130, 85, "{R_1}", "end")
    f.text(130, 185, "{R_2}", "end")
    f.text(174, 240, "ground", "start")


@figure
def terminations(f):
    for y in (70, 200):
        f.buffer(110, y)
        f.buffer(560, y)
        f.rect(270, y - 10, 200, 20, rx=10)
        f.text(370, y - 20, "line, 50 Ω")
        f.line((470, y), (560, y))
    f.line((144, 70), (181, 70))
    f.resistor(205, 70)
    f.line((229, 70), (270, 70))
    f.line((144, 200), (270, 200))
    f.dot(515, 200)
    f.line((515, 200), (515, 216))
    f.resistor(515, 240, True)
    f.line((515, 264), (515, 280))
    f.line((503, 280), (527, 280))
    f.text(98, 75, "series", "end")
    f.text(98, 205, "parallel", "end")
    f.text(205, 50, "about 40 Ω")
    f.text(128, 110, "driver 10 Ω")
    f.text(578, 110, "receiver")
    f.text(128, 240, "driver")
    f.text(578, 240, "receiver")
    f.text(496, 245, "50 Ω", "end")
    f.text(538, 285, "termination voltage", "start")


@figure
def esd_diodes(f):
    f.line((130, 30), (330, 30))
    f.line((130, 240), (330, 240))
    f.line((64, 135), (370, 135))
    f.circle(60, 135, 4)
    for top, bar, end in ((30, 70, 135), (135, 172, 240)):
        f.line((230, top), (230, bar))
        f.line((214, bar), (246, bar))
        f.path(f"M 230 {bar} L 214 {bar + 28} L 246 {bar + 28} Z")
        f.line((230, bar + 28), (230, end))
        f.dot(230, end)
    f.dot(230, 30)
    f.buffer(370, 135, invert=True)
    f.text(60, 121, "pin")
    f.text(340, 35, "supply", "start")
    f.text(340, 245, "ground", "start")
    f.text(256, 90, "upper diode", "start")
    f.text(256, 192, "lower diode", "start")
    f.text(388, 178, "input gate")


@figure
def ring_monitor(f):
    f.path("M 90 48 L 112 48 A 22 22 0 0 1 112 92 L 90 92 Z")
    f._see((134, 70))
    f.circle(138.5, 70, 4.5)
    f.line((143, 70), (170, 70))
    for x in (170, 240, 310, 380):
        f.buffer(x, 70, invert=True)
        f.line((x + 43, 70), (x + 70 if x < 380 else 490, 70))
    f.dot(455, 70)
    f.line((455, 70), (455, 130), (65, 130), (65, 80), (90, 80))
    f.line((30, 60), (90, 60))
    f.box(490, 46, 80, 48, "÷ 16")
    f.line((570, 70), (610, 70), arrow="end")
    f.box(610, 46, 90, 48, "counter")
    f.line((655, 150), (655, 94), arrow="end")
    f.text(30, 48, "enable", "start")
    f.text(655, 168, "time window")
    f.text(260, 154, "the edge runs around the loop")


@figure
def delay_line(f):
    for i in range(8):
        x = 110 + 70 * i
        f.box(x, 50, 50, 40, str(i + 1))
        f.line((x + 25, 112), (x + 25, 90), cls="guide")
        if i:
            f.line((x - 20, 70), (x, 70))
    f.line((135, 112), (625, 112), cls="guide")
    f.line((415, 160), (415, 112), cls="guide")
    f.line((30, 70), (110, 70))
    f.line((650, 70), (700, 70), (700, 180), (500, 180), arrow="end")
    f.line((80, 70), (80, 180), (330, 180), arrow="end")
    f.line((240, 70), (240, 24), arrow="end")
    f.dot(80, 70)
    f.dot(240, 70)
    f.box(330, 160, 170, 40, "phase detector")
    f.text(30, 58, "clock", "start")
    f.text(250, 30, "tap: T / 4", "start")
    f.text(426, 140, "control of all elements", "start")


@figure
def doping_lattice(f):
    for x0, atom, title in ((60, "P", "N-type: one free electron"), (380, "B", "P-type: one hole")):
        for i in range(3):
            f.line((x0, 70 + 70 * i), (x0 + 200, 70 + 70 * i), cls="axis")
            f.line((x0 + 30 + 70 * i, 40), (x0 + 30 + 70 * i, 240), cls="axis")
        for i in range(9):
            x, y = x0 + 30 + 70 * (i % 3), 70 + 70 * (i // 3)
            f.circle(x, y, 17, "blank")
            f.circle(x, y, 17)
            f.text(x, y + 5, atom if i == 4 else "Si", cls="name" if i == 4 else "")
        f.text(x0 + 100, 266, title)
    f.dot(195, 105, 8)
    f.o.append('<path d="M 191 105 L 199 105" style="stroke:var(--bg);stroke-width:1.6"/>')
    f.circle(515, 140, 8, "blank")
    f.circle(515, 140, 8)


@figure
def mosfet_section(f):
    f.rect(70, 130, 460, 130)
    f.rect(90, 130, 140, 50, "changing")
    f.rect(370, 130, 140, 50, "changing")
    f.rect(230, 131, 140, 9, "unknown")
    f.rect(225, 118, 150, 10)
    f.rect(225, 78, 150, 38, "changing")
    for x, a, b in ((110, 130, 60), (300, 78, 40), (490, 130, 60), (300, 260, 280)):
        f.line((x, a), (x, b))
    for x, y, s in ((110, 50, "source (S)"), (300, 30, "gate (G)"), (490, 50, "drain (D)"), (300, 298, "body (B)"), (160, 160, "N+"), (440, 160, "N+"), (300, 225, "P-type silicon"), (300, 160, "channel")):
        f.text(x, y, s)
    f.text(385, 122, "thin insulator", "start")


@figure
def probe_ground(f):
    f.line((30, 110), (170, 110))
    f.line((390, 110), (530, 110))
    f.rect(50, 20, 24, 60)
    f.line((62, 80), (62, 110))
    f.path("M 74 40 C 150 30 165 70 150 110")
    f.rect(410, 20, 24, 60)
    f.line((422, 80), (422, 110))
    f.line((434, 72), (456, 82), (456, 110))
    for x in (62, 150, 422, 456):
        f.dot(x, 110)
    for x, y, s in ((62, 10, "probe"), (422, 10, "probe"), (62, 130, "signal"), (150, 130, "ground"), (408, 130, "signal"), (470, 130, "ground"), (106, 156, "large loop"), (439, 156, "small loop"),
                    (270, 156, "screen: ringing"), (626, 156, "screen: nearly clean"), (370, 192, "Both probes look at the same signal.")):
        f.text(x, y, s)
    f.path("M 190 110 L 215 110 L 222 30 C 228 0 234 90 242 84 C 250 40 256 38 262 62 C 268 78 274 74 280 60 C 286 50 292 56 300 60 L 350 60")
    f.path("M 550 110 L 575 110 L 584 60 C 590 48 596 64 606 60 L 700 60")


@figure
def ht_stack(f):
    for x, name, s in ((80, "Junction", "75 °C"), (330, "Heat sink", "65 °C"), (620, "Air", "25 °C")):
        f.dot(x, 80, 4)
        f.text(x, 42, name, cls="name")
        f.text(x, 61, s)
    for a, b, s in ((80, 330, "0.5 K/W"), (330, 620, "2.0 K/W")):
        m = (a + b) / 2
        f.line((a, 80), (m - 24, 80))
        f.resistor(m, 80)
        f.line((m + 24, 80), (b, 80))
        f.text(m, 110, s)
    f.text(350, 138, "heat flow 20 W, from left to right")
    f.rect(80, 160, 108, 34, "changing")
    f.rect(188, 160, 432, 34)
    f.text(134, 182, "10 K")
    f.text(404, 182, "40 K")
    f.text(350, 216, "share of the total difference of 50 K")


@figure
def tt_pkg(f):
    f.rect(60, 220, 580, 22, "changing")
    f.rect(230, 130, 240, 74)
    f.rect(300, 164, 100, 18, "changing")
    for i in range(6):
        f.line((250 + 40 * i, 204), (250 + 40 * i, 220))
    for x, y, s, tx, ty in ((350, 164, "{T_J}", 360, 152), (350, 130, "{T_C}", 360, 120), (500, 220, "{T_B}", 510, 206), (600, 60, "{T_A}", 612, 65)):
        f.dot(x, y, 4)
        f.text(tx, ty, s, "start")
    f.text(80, 236, "board", "start")
    f.text(240, 150, "package", "start")
    f.line((320, 164), (320, 70), arrow="end")
    f.line((350, 182), (350, 231), arrow="end")
    f.text(310, 80, "20 % of the heat", "end")
    f.text(350, 262, "80 % of the heat, into the board")


# ---------- block diagrams ----------

@figure
def bin_flow(f):
    for x, w, s in ((20, 110, "1,000 parts"), (190, 120, "basic test"), (370, 120, "2.0 GHz test"), (550, 120, "1.8 GHz test")):
        f.box(x, 40, w, 50, s)
    for a, b in ((130, 190), (310, 370), (490, 550)):
        f.line((a, 65), (b, 65), arrow="end")
    for x in (250, 430, 610):
        f.line((x, 90), (x, 160), arrow="end")
    f.line((670, 65), (720, 65), (720, 160), arrow="end")
    for x, a, b in ((338, "940", "pass"), (518, "520", "fail"), (697, "80", "fail")):
        f.text(x, 56, a)
        f.text(x, 83, b)
    for x, a, b in ((258, "fail", "60"), (438, "pass", "420"), (618, "pass", "440")):
        f.text(x, 117, a, "start")
        f.text(x, 135, b, "start")
    for x, a, b in ((250, "reject", "broken"), (430, "bin 1", "fast"), (610, "bin 2", "standard"), (712, "reject", "too slow")):
        f.text(x, 180, a, cls="name")
        f.text(x, 199, b)


@figure
def bringup_ladder(f):
    for i, (a, b) in enumerate((("board without the chip", "right voltages, no short circuit"), ("supplies and current", "current is near the expected value"), ("clock and reset", "frequency is measured, not assumed"),
                                ("debug access, ID", "a known number is read 1,000 times"), ("internal memory", "patterns written and read back"), ("processor runs code", "a counter grows, a pin toggles"),
                                ("interfaces, full speed", "errors counted, margins measured"))):
        x, y = 20 + 20 * i, 300 - 46 * i
        f.rect(x, y, 230, 34)
        f.text(x + 12, y + 22, f"{i + 1}", "start", "name")
        f.text(x + 34, y + 22, a, "start")
        f.text(x + 246, y + 22, b, "start")
        if i:
            f.line((x + 110, y + 46), (x + 110, y + 34), arrow="end")


@figure
def diagnosis_loop(f):
    for i, s in enumerate((("describe", "the failure"), ("list", "explanations"), ("find a test that", "separates them"), ("predict,", "then measure"), ("prove cause", "and repair"))):
        f.box(10 + 155 * i, 50, 120, 60, *s)
        if i:
            f.line((155 * i - 25, 80), (155 * i + 10, 80), arrow="end")
    f.line((535, 110), (535, 150), (225, 150), (225, 110), arrow="end")
    f.text(380, 171, "cross out what does not fit, add new ideas")


@figure
def pll_loop(f):
    for x, y, w, s in ((90, 50, 70, ("÷ M",)), (210, 50, 110, ("phase", "detector")), (370, 50, 100, ("loop", "filter")), (520, 50, 110, ("controlled", "oscillator")), (370, 150, 100, ("÷ N",))):
        f.box(x, y, w, 50, *s)
    for a, b in ((10, 90), (160, 210), (320, 370), (470, 520), (630, 730)):
        f.line((a, 75), (b, 75), arrow="end")
    f.dot(670, 75)
    f.line((670, 75), (670, 175), (470, 175), arrow="end")
    f.line((370, 175), (265, 175), (265, 100), arrow="end")
    f.text(10, 63, "reference", "start")
    f.text(682, 63, "output", "start")
    f.text(276, 145, "feedback", "start")


@figure
def wafer_to_part(f):
    for i, s in enumerate((("transistors", "FEOL"), ("metal wires", "BEOL"), ("wafer test",), ("cutting",), ("packaging",), ("final test",))):
        f.box(10 + 128 * i, 60, 100, 56, *s)
        if i:
            f.line((128 * i - 18, 88), (128 * i + 10, 88), arrow="end")
    for x, y, s in ((188, 44, "whole wafer, all dies together"), (636, 44, "single parts"), (316, 138, "bad dies are marked"), (700, 138, "hot and cold")):
        f.text(x, y, s)


@figure
def pd_tree(f):
    rows = (("1. Steady state and the same workload?", "no: repeat the test"), ("2. Is the air hotter than usual?", "yes: room, box, neighbours"),
            ("3. Are both resistances wrong by one factor?", "yes: suspect the power reading"), ("4. Is one resistance too high?", "inner: contact, paste|outer: fan, dust, air path"),
            ("5. Is P above the expected power for this {T_J}?", "yes: leakage or activity"))
    for i, (q, a) in enumerate(rows):
        y = 16 + 62 * i
        f.rect(20, y, 400, 40)
        f.text(34, y + 25, q, "start")
        f.line((420, y + 20), (470, y + 20), arrow="end")
        a = a.split("|")
        for j, s in enumerate(a):
            f.text(478, y + 34 - 9 * len(a) + 18 * j, s, "start")
        if i:
            f.line((220, y - 22), (220, y), arrow="end")


@figure
def rr_path(f):
    for x, w, s in ((20, 110, ("Input", "12 V, 1.85 A")), (210, 130, ("Regulator", "90 % efficient")), (430, 130, ("Board, package", "0.6 mΩ")), (640, 100, ("Die", "0.785 V"))):
        f.box(x, 60, w, 60, *s, name=True)
    for a, b in ((130, 210), (340, 430), (560, 640)):
        f.line((a, 90), (b, 90), arrow="end")
    f.line((560, 108), (600, 108), (600, 160), (275, 160), (275, 120), cls="wave second", arrow="end")
    f.line((275, 60), (275, 38), arrow="end")
    for x, y, s in ((170, 80, "22.2 W"), (385, 80, "20 W"), (385, 138, "0.800 V, 25 A"), (275, 30, "2.2 W of heat"), (440, 181, "optional sense line: the regulator measures here instead of at B")):
        f.text(x, y, s)
    for x, y, s in ((170, 48, "A"), (385, 48, "B"), (690, 48, "C")):
        f.text(x, y, s, cls="name")


@figure
def tl_loop(f):
    for x, s in ((50, "Power"), (290, "Thermal RC"), (530, "Junction")):
        f.box(x, 80, 150, 50, s)
    f.line((200, 105), (290, 105), arrow="end")
    f.line((440, 105), (530, 105), arrow="end")
    f.line((125, 44), (125, 80), arrow="end")
    f.line((365, 44), (365, 80), arrow="end")
    f.line((605, 130), (605, 172), (125, 172), (125, 130), cls="wave second", arrow="end")
    f.text(125, 34, "workload, voltage, clock")
    f.text(365, 34, "air, cooling")
    f.text(365, 193, "leakage grows with temperature")


def main():
    files = {p: p.read_text() for d in ("figures", "power-thermal") for p in sorted((SRC / d).iterdir()) if p.suffix in (".html", ".md")}
    for draw in FIGURES:
        ident = draw.__name__.replace("_", "-")
        home = [p for p, s in files.items() if f'aria-labelledby="{ident}-t ' in s]
        assert len(home) == 1, (ident, home)
        fig = Fig()
        draw(fig)
        files[home[0]] = replace_drawing(files[home[0]], ident, fig)
    for p, s in files.items():
        for m in re.findall(r"<figure.*?</figure>", s, re.S):
            assert "\n\n" not in m, p
        if p.read_text() != s:
            p.write_text(s)
    return len(FIGURES)


if __name__ == "__main__":
    print(main(), "figures drawn.")
