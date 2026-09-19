"""Three plain panels for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 57: the tiling at the root of the tower.
(A) the tree of the folds, drawn planar (leaf order = bit-reversed exponent), root 1 at the centre, mu_16 on the outer circle;
(B) the lattice at level 2, Z[i], tiled by the powers of pi = 1 + i: each step turns the square grid by 45 degrees and doubles the tile (the 2-adic balls around 0);
(C) a split prime at level 2: 5 = (2+i)(2-i), the two ideal lattices (the two sheets, mirror images), meeting in 5 Z[i].
Writes notes/fig_root_tiling.svg.  Circles and lines only."""
import math
W, H = 1500, 560; o = []
def line(x1, y1, x2, y2, c="#000", w=1.0, d=""): o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{d}"' if d else "") + '/>')
def circ(x, y, r, f="none", c="#000", w=1.0): o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{f}" stroke="{c}" stroke-width="{w}"/>')
def text(x, y, s, size=12, c="#000", a="start"): o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-family="sans-serif" fill="{c}" text-anchor="{a}">{s}</text>')
RED, BLUE, GREY, GREEN = "#c0392b", "#1f5fa8", "#999", "#2e7d32"
# ---- A: the planar tree of square roots ----
cx, cy = 220, 270; text(30, 28, "A. the folds as a tree: root 1 (the singularity) at the centre, mu_16 outside", 14)
m = 4
def rev(a, k): return int(format(a, f"0{k}b")[::-1], 2) if k else 0
def pos(a, k):                                                # exponent a of a primitive-or-not 2^k-th root, drawn at level k
    if k == 0: return cx, cy
    ang = 2 * math.pi * (rev(a, k) + 0.5) / 2 ** k; r = 48 * k
    return cx + r * math.cos(ang), cy - r * math.sin(ang)
for k in range(1, m + 1): circ(cx, cy, 48 * k, c=GREY, w=0.6)
for k in range(1, m + 1):
    for a in range(2 ** k):
        x, y = pos(a, k); px, py = pos((2 * a) % 2 ** k // 2, k - 1) if k > 1 else (cx, cy)      # parent: the square, an exponent mod 2^(k-1)
        line(x, y, px, py, BLUE if a < 2 ** (k - 1) else RED, 0.9)
for k in range(0, m + 1):
    for a in range(2 ** k):
        x, y = pos(a, k); circ(x, y, 3.2 if k < m else 2.6, "#000")
        if k <= 3: text(x + 5, y - 5, str(a * 2 ** (m - k)), 10, GREY)
text(30, 490, "node = a point zeta^e (label e, n = 16); edge = z -> z^2", 11)
text(30, 506, "blue / red = the two square roots: the sign chosen by the inverse fold", 11)
text(30, 522, "leaf order is bit-reversed: tree neighbours are antipodal on the circle;", 11, GREY)
text(30, 538, "tree distance = 2-adic distance", 11, GREY)
# ---- B: Z[i] tiled by powers of 1+i ----
bx, by, s = 740, 270, 24; text(530, 28, "B. level 2, Z[i]: the balls around 0 are the lattices (1+i)^k", 14)
R = 7
for i in range(-R, R + 1):
    line(bx + i * s, by - R * s, bx + i * s, by + R * s, GREY, 0.3); line(bx - R * s, by + i * s, bx + R * s, by + i * s, GREY, 0.3)
def clipdiag(c, sign, col, w):                                # line x + sign*y = c inside the box
    pts = []
    for x in (-R, R):
        y = (c - x) * sign
        if -R <= y <= R: pts.append((x, y))
    for y in (-R, R):
        x = c - sign * y
        if -R <= x <= R: pts.append((x, y))
    pts = sorted(set(pts))
    if len(pts) >= 2: line(bx + pts[0][0] * s, by - pts[0][1] * s, bx + pts[-1][0] * s, by - pts[-1][1] * s, col, w)
for c in range(-2 * R, 2 * R + 1, 2): clipdiag(c + 1, 1, BLUE, 0.8); clipdiag(c + 1, -1, BLUE, 0.8)          # tiles of (1+i): diamonds centred on even points
for i in range(-R + 1, R, 2): line(bx + i * s, by - R * s, bx + i * s, by + R * s, GREEN, 1.1); line(bx - R * s, by + i * s, bx + R * s, by + i * s, GREEN, 1.1)   # tiles of 2
for c in range(-2 * R + 2, 2 * R, 4): clipdiag(c, 1, RED, 1.5); clipdiag(c, -1, RED, 1.5)                        # tiles of 2(1+i)
for a in range(-R, R + 1):
    for b in range(-R, R + 1):
        v = 0; x, y = a, b
        if (a, b) == (0, 0): v = 9
        else:
            while (x + y) % 2 == 0: x, y = (x + y) // 2, (y - x) // 2; v += 1          # divide by 1+i
        circ(bx + a * s, by - b * s, [1.6, 2.6, 3.6, 4.6, 5.6, 6.6, 7, 7, 7, 7][v], "#fff" if v == 0 else "#000")
for (a, b) in ((1, 0), (0, 1), (-1, 0), (0, -1)): circ(bx + a * s, by - b * s, 5, "none", RED, 1.6)
text(530, 490, "dot size = valuation at 1+i; white = unit = odd colour (a+b odd)", 11)
text(530, 506, "blue, green, red tiles = (1+i), (2), (2+2i): each step turns 45 degrees and doubles the area", 11)
text(530, 522, "red rings: mu_4, the polygon of this level: one colour class,", 11, GREY)
text(530, 538, "mutual distances (1+i) or 2", 11, GREY)
# ---- C: a split prime ----
ox, oy, s2 = 1270, 270, 24; text(1080, 28, "C. a split prime: 5 = (2+i)(2-i)", 14)
R2 = 7
for i in range(-R2, R2 + 1):
    line(ox + i * s2, oy - R2 * s2, ox + i * s2, oy + R2 * s2, GREY, 0.3); line(ox - R2 * s2, oy + i * s2, ox + R2 * s2, oy + i * s2, GREY, 0.3)
for a in range(-R2, R2 + 1):
    for b in range(-R2, R2 + 1):
        s1 = (a + 2 * b) % 5 == 0; s2_ = (a - 2 * b) % 5 == 0         # a + b i = 0 at i = 2, resp. i = -2 (= 3) mod 5
        x, y = ox + a * s2, oy - b * s2
        if s1 and s2_: circ(x, y, 6, "#000")
        elif s1: circ(x, y, 4.5, BLUE, BLUE)
        elif s2_: circ(x, y, 4.5, RED, RED)
        else: circ(x, y, 1.3, GREY, GREY)
text(1080, 490, "blue: multiples of 2+i (sheet i = 3 mod 5); red: multiples of 2-i (sheet i = 2)", 11)
text(1080, 506, "the two sheets are mirror images", 11)
text(1080, 522, "black: both sheets = 5 Z[i] (a free spin, costs p^2)", 11, GREY)
text(1080, 538, "accident = a record landing on a coloured point", 11, GREY)
open("notes/fig_root_tiling.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#fff"/>' + "".join(o) + "</svg>")
print("wrote notes/fig_root_tiling.svg")
