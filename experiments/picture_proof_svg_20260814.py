#!/usr/bin/env python3
r"""THE PICTURE PROOF: the prize drawn as eight scenes, no formulas.

Emits figures/picture_proof.svg -- a 2x4 storyboard in pure shapes:
circle/harmonics/residues, blades, transversal ray, angle cone, ray pencil,
inflated spans, foam/tiling, and the flat sea with one resonant spike.
Every panel encodes a proved statement of the program except the last,
which IS the open question.  Companion note: notes/PICTURE_PROOF_20260814.md
"""
import math

W, H = 1160, 1430
PW, PH = 540, 300          # panel size
MX, MY = 30, 84            # margins
GX, GY = 20, 34            # gutters

OUT = []


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def txt(x, y, s, size=13, fill="#333", anchor="start", weight="normal",
        style="normal", spacing=None):
    sp = f' letter-spacing="{spacing}"' if spacing else ""
    OUT.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}"'
               f' fill="{fill}" text-anchor="{anchor}"'
               f' font-weight="{weight}" font-style="{style}"{sp}>'
               f'{esc(s)}</text>')


def panel(col, row, title):
    x = MX + col * (PW + GX)
    y = MY + row * (PH + GY)
    OUT.append(f'<rect x="{x}" y="{y}" width="{PW}" height="{PH}"'
               f' rx="10" fill="#fcfcfa" stroke="#ddd"/>')
    txt(x + 14, y + 24, title, 15, "#222", weight="bold")
    return x, y


def line(x1, y1, x2, y2, stroke="#333", w=2, dash=None, cap="round", op=1.0):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    OUT.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}"'
               f' y2="{y2:.1f}" stroke="{stroke}" stroke-width="{w}"'
               f' stroke-linecap="{cap}" opacity="{op}"{d}/>')


def circ(x, y, r, fill="none", stroke="#333", w=2, op=1.0):
    OUT.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}"'
               f' stroke="{stroke}" stroke-width="{w}" opacity="{op}"/>')


def poly(pts, fill="none", stroke="#333", w=2, op=1.0, close=False):
    d = "M " + " L ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in pts)
    if close:
        d += " Z"
    OUT.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}"'
               f' stroke-width="{w}" opacity="{op}"'
               f' stroke-linejoin="round"/>')


def blade(cx, cy, ang, L, wdt, fill, op):
    ca, sa = math.cos(ang), math.sin(ang)
    nx, ny = -sa, ca
    p = [(cx - ca * L - nx * wdt, cy - sa * L - ny * wdt),
         (cx + ca * L - nx * wdt, cy + sa * L - ny * wdt),
         (cx + ca * L + nx * wdt, cy + sa * L + ny * wdt),
         (cx - ca * L + nx * wdt, cy - sa * L + ny * wdt)]
    poly(p, fill=fill, stroke="none", op=op, close=True)


def urchin(x, y, r, spikes, stroke, w=1.6, op=0.9):
    for i in range(spikes):
        a = 2 * math.pi * i / spikes
        line(x, y, x + r * math.cos(a), y + r * math.sin(a), stroke, w,
             op=op)
    circ(x, y, 2.6, fill=stroke, stroke="none", op=op)


# ------------------------------------------------------------------ header
OUT.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}"'
           f' height="{H}" viewBox="0 0 {W} {H}"'
           ' font-family="Helvetica, Arial, sans-serif">')
OUT.append(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
txt(MX, 34, "The Proximity Prize, drawn", 22, "#111", weight="bold")
txt(MX, 58, "eight scenes; scenes 1–7 are proved ground, scene 8 is the"
    " prize", 13, "#666")

# ---------------------------------------------------------------- panel 1
x, y = panel(0, 0, "1 · A circle that sings low notes")
cx, cy, R = x + 130, y + 150, 78
circ(cx, cy, R, stroke="#888", w=2)
for i in range(16):
    a = 2 * math.pi * i / 16
    circ(cx + R * math.cos(a), cy + R * math.sin(a), 3.4, fill="#1e5fa8",
         stroke="none")
# a smooth low-harmonic wave inside the circle
pts = []
for i in range(97):
    a = 2 * math.pi * i / 96
    rr = R * (0.62 + 0.16 * math.sin(2 * a) + 0.08 * math.cos(3 * a))
    pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
poly(pts, stroke="#1e8e3e", w=2.4, close=True)
# spectrum strip: allowed low bars, forbidden top slots = the silence
sx, sy = x + 268, y + 96
txt(sx, sy - 12, "its spectrum", 12, "#666")
for i in range(16):
    bx = sx + i * 15
    if i < 8:
        OUT.append(f'<rect x="{bx}" y="{sy + 30}" width="9" height="52"'
                   f' fill="#1e8e3e" opacity="0.85"/>')
    elif i < 12:
        OUT.append(f'<rect x="{bx}" y="{sy + 62}" width="9" height="20"'
                   f' fill="#c9c9c9"/>')
    else:
        OUT.append(f'<rect x="{bx}" y="{sy + 30}" width="9" height="52"'
                   f' fill="none" stroke="#d93025" stroke-width="1.6"'
                   f' stroke-dasharray="3,2"/>')
txt(sx + 12 * 15, sy + 100, "the silence", 12, "#d93025")
OUT.append(f'<path d="M {sx + 12 * 15} {sy + 88} h {4 * 15 - 6}"'
           ' stroke="#d93025" stroke-width="1.4"/>')
# residue loop
circ(cx, cy, R + 14, stroke="#b8860b", w=1.4, op=0.9)
OUT.append(f'<path d="M {cx + R + 14} {cy} l -5 -7 M {cx + R + 14} {cy}'
           f' l 5 -7" stroke="#b8860b" stroke-width="1.4" fill="none"/>')
txt(cx + R - 62, cy + R + 32, "one walk around = one note read (a residue)",
    11.5, "#b8860b")
txt(x + 14, y + PH - 12, "domain = circle of n roots; codewords = tunes"
    " using only the low notes; belonging = the last notes are silent",
    12, "#444")

# ---------------------------------------------------------------- panel 2
x, y = panel(1, 0, "2 · Forgiveness fans out flat blades")
cyc = y + 158
OUT.append(f'<rect x="{x + 40}" y="{cyc - 7}" width="{PW - 80}" height="14"'
           f' rx="7" fill="#1e8e3e" opacity="0.85"/>')
for i, ang in enumerate((-0.42, -0.24, -0.10, 0.10, 0.26, 0.44)):
    blade(x + PW / 2, cyc, ang, PW / 2 - 60, 13, "#1e5fa8", 0.16)
txt(x + 46, cyc - 16, "the code (its share of the room)", 12, "#116329")
txt(x + PW - 240, cyc + 62, "each blade = one pattern of forgiven spots",
    12, "#1e5fa8")
txt(x + PW - 240, cyc + 79, "blade thickness = code share + forgiven share",
    12, "#1e5fa8")
txt(x + 14, y + PH - 12, "rate and distance spend the same room from two"
    " ends — that is why they are inverse", 12, "#444")

# ---------------------------------------------------------------- panel 3
x, y = panel(0, 1, "3 · A straying ray punctures each blade once")
cyc = y + 150
for ang in (-0.38, -0.18, 0.02, 0.22, 0.42):
    blade(x + 200, cyc, ang, 150, 11, "#1e5fa8", 0.16)
line(x + 40, cyc + 78, x + 360, cyc - 84, "#d93025", 2.6)
for tpar, ang in ((0.24, -0.38), (0.40, -0.18), (0.55, 0.02),
                  (0.70, 0.22), (0.86, 0.42)):
    px = x + 40 + tpar * 320
    py = cyc + 78 - tpar * 162
    circ(px, py, 3.6, fill="#d93025", stroke="#fff", w=1.2)
# inset: two touches => inside
ix, iy = x + 386, y + 52
OUT.append(f'<rect x="{ix}" y="{iy}" width="138" height="170" rx="8"'
           f' fill="#fff" stroke="#ccc"/>')
blade(ix + 69, iy + 85, 0.32, 58, 16, "#1e5fa8", 0.25)
a = 0.32
line(ix + 69 - 54 * math.cos(a), iy + 85 - 54 * math.sin(a),
     ix + 69 + 54 * math.cos(a), iy + 85 + 54 * math.sin(a), "#d93025", 2.2)
circ(ix + 69 - 30 * math.cos(a), iy + 85 - 30 * math.sin(a), 3.2,
     fill="#d93025", stroke="none")
circ(ix + 69 + 26 * math.cos(a), iy + 85 + 26 * math.sin(a), 3.2,
     fill="#d93025", stroke="none")
txt(ix + 12, iy + 158, "touch twice = lie inside", 11, "#444")
txt(x + 14, y + PH - 12, "a bad slope is a clean puncture; a ray that meets"
    " a blade twice falls in — and falling in is innocence", 12, "#444")

# ---------------------------------------------------------------- panel 4
x, y = panel(1, 1, "4 · Angles keep the suspects apart (Johnson)")
ox, oy = x + 90, y + 232
for i, a in enumerate((-1.32, -1.12, -0.92, -0.72, -0.52)):
    ex, ey = ox + 190 * math.cos(a), oy + 190 * math.sin(a)
    line(ox, oy, ex, ey, "#1e5fa8", 2.2, op=0.85)
    circ(ex, ey, 3.2, fill="#1e5fa8", stroke="none")
# the Johnson angle arc
OUT.append(f'<path d="M {ox + 60 * math.cos(-1.32):.1f}'
           f' {oy + 60 * math.sin(-1.32):.1f}'
           f' A 60 60 0 0 1 {ox + 60 * math.cos(-0.52):.1f}'
           f' {oy + 60 * math.sin(-0.52):.1f}"'
           ' fill="none" stroke="#b8860b" stroke-width="2"/>')
txt(ox + 88, oy - 34, "the Johnson angle", 12, "#b8860b")
# crowded arrows refused
for a in (-0.40, -0.30):
    ex, ey = ox + 168 * math.cos(a), oy + 168 * math.sin(a)
    line(ox, oy, ex, ey, "#bbb", 1.6, dash="4,3")
    line(ex - 7, ey - 7, ex + 7, ey + 7, "#d93025", 2)
    line(ex - 7, ey + 7, ex + 7, ey - 7, "#d93025", 2)
txt(x + 14, y + PH - 12, "closeness = small angle; too many suspects cannot"
    " all hug the same ray — safe until the angle closes", 12, "#444")

# ---------------------------------------------------------------- panel 5
x, y = panel(0, 2, "5 · The worst ray is a pencil of rays")
ox, oy = x + 264, y + 168
line(x + 50, oy, x + PW - 40, oy, "#ccc", 1.4)
line(ox, y + 46, ox, y + 262, "#ccc", 1.4)
pts5 = [(58, -70), (108, -34), (150, -86), (-84, 52), (-136, 84),
        (-46, 96)]
for dx, dy in pts5:
    ux, uy = ox + dx, oy + dy
    s = 200 / max(abs(dx), abs(dy))
    line(ox - dx * s * 0.0, oy - dy * s * 0.0, ox + dx * s, oy + dy * s,
         "#d93025", 1.6, op=0.75)
    circ(ux, uy, 4.2, fill="#1e5fa8", stroke="#fff", w=1.2)
circ(ox, oy, 3.0, fill="#333", stroke="none")
txt(x + 14, y + PH - 30, "one dot per forgiven spot; one ray per dot;"
    " the bad slopes ARE the ray slopes", 12, "#444")
txt(x + 14, y + PH - 12, "count the dots: the worst ray is exactly"
    " forgiveness + 1 — the exact answer below one third", 12, "#444")

# ---------------------------------------------------------------- panel 6
x, y = panel(1, 2, "6 · Blades inflate; pairs go blind at half-way")
# left: two blades, modest span
lx = x + 128
blade(lx, y + 150, -0.30, 92, 10, "#1e5fa8", 0.22)
blade(lx, y + 150, 0.34, 92, 10, "#1e5fa8", 0.22)
blade(lx, y + 150, 0.02, 96, 34, "#b8860b", 0.14)
txt(lx - 74, y + 258, "two blades: span still thin", 11.5, "#555")
# right: inflated, span everything
rx = x + 396
OUT.append(f'<rect x="{rx - 116}" y="{y + 44}" width="232" height="212"'
           f' rx="8" fill="#b8860b" opacity="0.18"/>')
blade(rx, y + 150, -0.30, 104, 26, "#1e5fa8", 0.22)
blade(rx, y + 150, 0.34, 104, 26, "#1e5fa8", 0.22)
txt(rx - 96, y + 258, "past half-way: their span is the whole room",
    11.5, "#a5670a")
txt(x + 14, y + PH - 12, "any argument holding two blades at once sees the"
    " whole room — and learns nothing (the half-way wall)", 12, "#444")

# ---------------------------------------------------------------- panel 7
x, y = panel(0, 3, "7 · Foam: the true edge is where urchins tile")
rng = [(70, 70), (176, 56), (128, 148), (60, 196), (206, 178)]
for ux, uy in rng:
    urchin(x + 26 + ux, y + 34 + uy, 24, 10, "#1e8e3e")
txt(x + 46, y + 272, "sparse: room to stray (safe)", 11.5, "#116329")
line(x + 292, y + 40, x + 292, y + 258, "#999", 1.2, dash="2,3")
txt(x + 286, y + 270, "the choice-toll: a hair of width 1/255", 10.5,
    "#777")
rng2 = [(52, 60), (118, 52), (184, 66), (66, 128), (140, 120),
        (204, 130), (52, 196), (118, 188), (188, 196)]
for ux, uy in rng2:
    urchin(x + 300 + ux, y + 34 + uy, 34, 10, "#d93025", w=1.3, op=0.8)
txt(x + 344, y + 272, "tiled: every ray is trapped (unsafe)", 11.5,
    "#a01b12")
txt(x + 14, y + PH - 12, "the threshold is where the spiky balls first fill"
    " the room — a step off a cliff, not a slope", 12, "#444")

# ---------------------------------------------------------------- panel 8
x, y = panel(1, 3, "8 · THE PRIZE: the flat sea and the resonant spike")
sea = y + 232
p8 = []
for i in range(90):
    xx = x + 30 + i * (PW - 60) / 89
    p8.append((xx, sea + 3.5 * math.sin(i * 0.5)))
poly(p8, stroke="#1e5fa8", w=2)
# the spike
sx8 = x + 330
poly([(sx8 - 9, sea), (sx8, y + 118), (sx8 + 9, sea)], fill="#d93025",
     stroke="none", op=0.85)
circ(sx8, y + 104, 13, stroke="#d93025", w=1.6)
for i in range(8):
    a = 2 * math.pi * i / 8
    circ(sx8 + 13 * math.cos(a), y + 104 + 13 * math.sin(a), 1.8,
         fill="#d93025", stroke="none")
txt(sx8 - 108, y + 96, "a spike, resonant with the circle", 11.5,
    "#a01b12")
# the waterline far above
line(x + 30, y + 56, x + PW - 30, y + 56, "#b8860b", 2, dash="7,5")
txt(x + 34, y + 48, "the allowance (the prize's waterline)", 12, "#b8860b")
OUT.append(f'<path d="M {sx8 + 40} {y + 60} V {y + 112}" stroke="#666"'
           ' stroke-width="1.3" fill="none"/>')
txt(sx8 + 47, y + 92, "measured spikes sit far below;", 11, "#555")
txt(sx8 + 47, y + 106, "can ANY spike reach the line?", 11, "#555")
txt(x + 14, y + PH - 12, "average height is zero — the sea is flat; the"
    " prize is a promise about the tallest resonant spike", 12, "#444")

# ------------------------------------------------------------------ footer
fy = MY + 4 * (PH + GY) + 6
txt(MX, fy, "scenes 1–3: the stage and the mechanism (proved) · scene 4:"
    " the known safe shore · scene 5: our exact shape (proved) ·"
    " scene 6–7: the walls and the true edge (proved)", 12, "#555")
txt(MX, fy + 18, "scene 8: everything between the shore and the edge —"
    " open. The whole prize is one question: how tall can a resonant"
    " spike grow?", 12.5, "#333", weight="bold")
OUT.append("</svg>")

with open("/home/user/proxigap/figures/picture_proof.svg", "w") as fh:
    fh.write("\n".join(OUT))
print("figures/picture_proof.svg written,", len(OUT), "elements")
