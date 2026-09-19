"""Four plain panels for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 53: (A) the staircase in bits against the rung a, (B) bits x window,
(C) a set and its fold on the circle one dimension below, (D) sets as lattice points (balanced ternary) and a line through classes.
Numbers in (A), (B) are those of sections 11 and 25 (n = 2^20, budget 2^126.857); the curves between the labelled points are schematic.
Writes notes/fig_rung_curves.svg.  Circles and lines only."""
import math
W, H = 1240, 1000; o = []
def line(x1, y1, x2, y2, c="#000", w=1.2, d=""): o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{d}"' if d else "") + '/>')
def circ(x, y, r, f="none", c="#000", w=1.2): o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{f}" stroke="{c}" stroke-width="{w}"/>')
def text(x, y, s, size=13, c="#000", a="start"): o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-family="sans-serif" fill="{c}" text-anchor="{a}">{s}</text>')
def path(pts, c="#000", w=1.6, d=""): o.append('<polyline fill="none" stroke="%s" stroke-width="%s"%s points="%s"/>' % (c, w, f' stroke-dasharray="{d}"' if d else "", " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)))
RED, BLUE, GREY, GREEN = "#c0392b", "#1f5fa8", "#888", "#2e7d32"
# ---------- A: the staircase ----------
ax, ay, aw, ah = 70, 60, 500, 360
text(ax, ay - 25, "A. bits against the rung a  (n = 2^20, rate 1/2)", 15)
X = lambda a: ax + aw * (math.log2(a) - 11) / 4.0                    # a from 2^11 to 2^15, one octave = aw/4
Y = lambda b: ay + ah - ah * (b + 60) / 320.0                         # bits from -60 to 260
line(ax, Y(0), ax + aw, Y(0), GREY); line(ax, ay, ax, ay + ah)
for k in range(11, 16): line(X(2**k), Y(0) - 4, X(2**k), Y(0) + 4); text(X(2**k), ay + ah + 18, f"2^{k}", 12, a="middle")
text(ax + aw, ay + ah + 36, "rung a = window = N - |T|   (one octave per tick; larger a = smaller |T| = smaller delta)", 12, a="end")
for b in (0, 64, 128, 256): text(ax - 8, Y(b) + 4, str(b), 12, a="end"); line(ax - 3, Y(b), ax, Y(b))
line(ax, Y(126.857), ax + aw, Y(126.857), RED, 1.4, "6,4"); text(ax + aw - 4, Y(126.857) - 6, "budget 126.857", 12, RED, "end")
path([(X(2**11), Y(256)), (X(4096), Y(256)), (X(4096), Y(129.97)), (X(8192), Y(129.97)), (X(8192), Y(124.5)), (X(2**14), Y(124.5)), (X(2**14), Y(64)), (X(2**15), Y(64))], BLUE)
text(X(4096) + 8, Y(129.97) - 22, "exact census 129.97: unsafe band", 12, BLUE); text(X(8192) + 6, Y(124.5) + 16, "124.5 at a* = 8193", 12, BLUE); text(X(2**14) + 6, Y(64) - 6, "64", 12, BLUE)
path([(X(2**11), Y(260)), (X(4096), Y(199.5)), (X(4096) + 2, Y(-56.5)), (X(4096) + 4, Y(-60))], GREEN); text(X(4096) + 8, Y(-45), "aliases: +199.5 at 4096, -56.5 at 4097, then -256 per rung", 12, GREEN)
circ(X(8192), Y(126.857), 5, "none", RED, 2); text(X(8192) + 8, Y(126.857) + 34, "delta*: margin 2.3 bits", 12, RED)
# ---------- B: bits x window ----------
bx, by, bw, bh = 700, 60, 480, 360
text(bx, by - 25, "B. bits x window: one hyperbola, read on a staircase", 15)
line(bx, by + bh, bx + bw, by + bh); line(bx, by, bx, by + bh); text(bx + bw, by + bh + 18, "window M (period that must exceed the window)", 12, a="end"); text(bx + 6, by + 12, "bits = n / M", 12)
XB = lambda M: bx + bw * (math.log2(M) - 11) / 4.0; YB = lambda b: by + bh - bh * min(b, 520) / 540.0
path([(XB(2 ** (11 + i / 20)), YB(2 ** 20 / 2 ** (11 + i / 20))) for i in range(81)], GREY, 1.2, "3,3")
st = []
for k in range(11, 15): st += [(XB(2 ** k), YB(2 ** 20 / 2 ** k)), (XB(2 ** (k + 1)), YB(2 ** 20 / 2 ** k))]
path(st + [(XB(2 ** 15), YB(32))], BLUE)
for k in range(11, 16): line(XB(2**k), by + bh - 4, XB(2**k), by + bh + 4); text(XB(2**k), by + bh + 34, f"2^{k}", 12, a="middle"); circ(XB(2**k), YB(2**20 / 2**k), 3, "#000")
line(bx, YB(126.857), bx + bw, YB(126.857), RED, 1.4, "6,4"); text(bx + bw - 4, YB(126.857) - 6, "budget", 12, RED, "end")
text(XB(2**11) + 8, YB(512) + 14, "512", 12); text(XB(2**12) + 8, YB(256) - 4, "256", 12); text(XB(2**13) + 8, YB(128) - 6, "128: just above the budget", 12); text(XB(2**14) + 8, YB(64) - 6, "64", 12)
text(bx + 6, by + bh + 56, "each fold halves the circle and doubles the window: constant area n", 12)
# ---------- C: a set and its fold, one dimension below ----------
cx, cy, R = 230, 720, 150
text(70, 520, "C. the fold: pair-free T on the n-gon, T^2 on the n/2-gon below", 15)
circ(cx, cy, R); n = 16
P = lambda e, r=R, x0=cx: (x0 + r * math.cos(2 * math.pi * e / n), cy - r * math.sin(2 * math.pi * e / n))
for e in range(n): x, y = P(e); circ(x, y, 2.2, "#000")
T = [0, 1, 3, 6, 12]
for e in T: x, y = P(e); circ(x, y, 6, BLUE if e % 2 == 0 else RED, "#000", 1)
for e in T: x, y = P(e + 8); circ(x, y, 6, "none", GREY, 1)
for i, e in enumerate(T):
    for f in T[i + 1:]: line(*P(e), *P(f), BLUE if (e + f) % 2 == 0 else RED, 0.8)
text(70, cy + R + 24, "blue: even vertices, even directions; red: odd vertices, cross chords", 12)
text(70, cy + R + 42, "open circles: the antipodes, excluded (pair-free)", 12, GREY)
c2 = 545; r2 = 90; circ(c2, cy, r2)
for e in range(8): x = c2 + r2 * math.cos(2 * math.pi * e / 8); y = cy - r2 * math.sin(2 * math.pi * e / 8); circ(x, y, 2.2, "#000")
for e in T: f = (2 * e) % 16 // 2; x = c2 + r2 * math.cos(2 * math.pi * f / 8); y = cy - r2 * math.sin(2 * math.pi * f / 8); circ(x, y, 6, "#000")
line(cx + R + 12, cy, c2 - r2 - 12, cy); line(c2 - r2 - 12, cy, c2 - r2 - 22, cy - 6); line(c2 - r2 - 12, cy, c2 - r2 - 22, cy + 6); text((cx + R + c2 - r2) / 2, cy - 10, "z -> z^2", 13, a="middle")
text(c2, cy + r2 + 24, "signs erased, next digit becomes the sign", 12, a="middle")
# ---------- D: the lattice ----------
dx, dy, s = 760, 600, 70
text(700, 520, "D. sets as lattice points {-1,0,1}^h, and a line through classes", 15)
for i in range(-2, 3):
    for j in range(-2, 3):
        x, y = dx + 140 + i * s, dy + 140 - j * s; inside = abs(i) <= 1 and abs(j) <= 1
        circ(x, y, 5 if inside else 2.5, (BLUE if (i, j) != (0, 0) else "#fff") if inside else GREY, "#000" if inside else GREY, 1)
line(dx + 140 - 1.5 * s, dy + 140 - 1.5 * s, dx + 140 + 1.5 * s, dy + 140 - 1.5 * s, GREY); line(dx + 140 - 1.5 * s, dy + 140 + 1.5 * s, dx + 140 + 1.5 * s, dy + 140 + 1.5 * s, GREY)
line(dx + 140 - 1.5 * s, dy + 140 - 1.5 * s, dx + 140 - 1.5 * s, dy + 140 + 1.5 * s, GREY); line(dx + 140 + 1.5 * s, dy + 140 - 1.5 * s, dx + 140 + 1.5 * s, dy + 140 + 1.5 * s, GREY)
text(dx + 140, dy + 140 + 2.5 * s + 22, "the cube = pair-free sets; centre = empty set; letter 0 / +1 / -1 = absent / x / -x", 12, a="middle")
text(dx + 140, dy + 140 + 2.5 * s + 40, "mod 2 the cube becomes the binary word of the support: |T| = number of non-zero letters", 12, GREY, "middle")
line(dx + 140 - 2.4 * s, dy + 140 + 1.3 * s, dx + 140 + 2.4 * s, dy + 140 - 1.1 * s, RED, 1.6); text(dx + 140 + 2.4 * s + 4, dy + 140 - 1.1 * s, "a line u + gamma w:", 12, RED); text(dx + 140 + 2.4 * s + 4, dy + 140 - 1.1 * s + 16, "how many classes", 12, RED); text(dx + 140 + 2.4 * s + 4, dy + 140 - 1.1 * s + 32, "can it meet?  (&lt; 6.84)", 12, RED)
open("notes/fig_rung_curves.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#fff"/>' + "".join(o) + "</svg>")
print("wrote notes/fig_rung_curves.svg")
