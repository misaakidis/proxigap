"""An endless zoom into panel B of fig_root_tiling: Z[i] and its lattices (1+i)^k, falling toward 0 (the singularity).
One fold = multiplication by pi = 1+i = a turn of 45 degrees and a scaling by sqrt 2.  The picture (all levels k, dot size and line width proportional to sqrt2^k,
colour by the parity of k) is invariant under z -> pi^2 z = 2i z, so an animation that turns 90 degrees and zooms by 2 loops seamlessly: two folds per loop.
Levels finer than the screen can show fade in with opacity f(k + 2t).   Writes notes/fig_fold_zoom.svg (animated, SMIL);  with an argument t in [0,1] writes a static frame
to the path given as second argument (used to check that the frames t = 0 and t = 1 coincide).   Dots, lines and circles only."""
import math, sys
S = 56.0                    # screen spacing of level 0 at t = 0
RAD = 580.0                 # content is generated inside this radius (the 800 x 800 window has half-diagonal 566)
KMIN, KMAX, E0 = -5, 8, -4  # levels drawn; opacity f(e) = clamp((e - E0)/2, 0, 1), e = k + 2t
GREEN, BLUE, RED = "#2e7d32", "#1f5fa8", "#c0392b"
def f(e): return max(0.0, min(1.0, (e - E0) / 2.0))
def level(k):
    """dots of exact valuation k, and the tile boundaries of the lattice pi^k Z[i] (the lines at half-integers in the frame of level k)"""
    sp = S * math.sqrt(2) ** k; ang = math.pi / 4 * k; c, s = math.cos(ang), math.sin(ang)
    def scr(a, b): return (sp * (a * c - b * s), -sp * (a * s + b * c))                     # frame coordinates -> screen (y down)
    m = int(RAD / sp) + 2; dots = []; segs = []
    for a in range(-m, m + 1):
        for b in range(-m, m + 1):
            if (a + b) % 2 and (a * a + b * b) * sp * sp <= RAD * RAD: dots.append(scr(a, b))   # a + b odd: not divisible by pi once more
    for j in range(-m, m):
        d = (j + 0.5) * sp
        if abs(d) >= RAD: continue
        L = math.sqrt(RAD * RAD - d * d) / sp
        segs.append((scr(j + 0.5, -L), scr(j + 0.5, L))); segs.append((scr(-L, j + 0.5), scr(L, j + 0.5)))
    return sp, dots, segs
def content(t=None):
    """three passes (tiles, dots, polygon) so that coarse tiles never cover fine dots; every width is proportional to the level's spacing (self-similarity)"""
    out = []
    for layer in ("tiles", "dots", "polygon"):
        for k in range(KMIN, KMAX + 1):
            sp, dots, segs = level(k); col = GREEN if k % 2 == 0 else BLUE
            if t is None:
                e0, e1, e2 = f(k), f(k + 1), f(k + 2)
                anim = "" if e0 == 1 else f'<animate attributeName="opacity" values="{e0:.3f};{e1:.3f};{e2:.3f}" keyTimes="0;0.5;1" dur="{DUR}s" repeatCount="indefinite"/>'
                op = e0
            else: anim = ""; op = f(k + 2 * t)
            if op == 0 and not anim: continue
            out.append(f'<g opacity="{op:.3f}">{anim}')
            if layer == "tiles" and segs:
                out.append(f'<path fill="none" stroke="{col}" stroke-opacity="0.55" stroke-width="{0.012 * sp:.3f}" d="' + "".join(f"M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" for (x1, y1), (x2, y2) in segs) + '"/>')
            if layer == "dots" and dots:
                out.append(f'<path fill="none" stroke="#000" stroke-linecap="round" stroke-width="{0.2 * sp:.3f}" d="' + "".join(f"M{x:.1f} {y:.1f}h0.01" for x, y in dots) + '"/>')
            if layer == "polygon":                                            # mu_4 carried by k folds: pi^k * {1, i, -1, -i} on the circle of radius sqrt2^k
                out.append(f'<circle r="{sp:.2f}" fill="none" stroke="{RED}" stroke-opacity="0.6" stroke-width="{0.012 * sp:.3f}"/>')
                for q in range(4):
                    a = math.pi / 4 * k + math.pi / 2 * q
                    out.append(f'<circle cx="{sp * math.cos(a):.2f}" cy="{-sp * math.sin(a):.2f}" r="{0.15 * sp:.3f}" fill="none" stroke="{RED}" stroke-width="{0.022 * sp:.3f}"/>')
            out.append('</g>')
    return "".join(out)
DUR = 10
def caption():
    return ('<rect x="0" y="0" width="800" height="34" fill="#fff" opacity="0.88"/><rect x="0" y="752" width="800" height="48" fill="#fff" opacity="0.88"/>'
            '<text x="12" y="22" font-size="15" font-family="sans-serif">Falling into 0 in Z[i]: each fold = multiplication by 1+i (turn 45 degrees, scale sqrt 2)</text>'
            '<text x="12" y="771" font-size="12" font-family="sans-serif">dot size = valuation at 1+i;  green / blue tiles = even / odd powers of 1+i (2-adic balls);  red = mu_4 carried by each fold</text>'
            '<text x="12" y="789" font-size="12" font-family="sans-serif" fill="#777">exactly self-similar: one loop = two folds = multiplication by 2i.  The centre is the only point in every lattice.</text>')
if __name__ == "__main__":
    head = '<svg xmlns="http://www.w3.org/2000/svg" width="800" height="800" viewBox="0 0 800 800"><rect width="800" height="800" fill="#fff"/>'
    if len(sys.argv) > 2:
        t = float(sys.argv[1])
        body = f'<g transform="translate(400,400) rotate({-90 * t:.4f}) scale({2 ** t:.6f})">{content(t)}</g>'
        open(sys.argv[2], "w").write(head + body + caption() + "</svg>"); print("wrote", sys.argv[2])
    else:
        K = 32; ts = [i / K for i in range(K + 1)]
        scale = ";".join(f"{2 ** x:.5f}" for x in ts); kt = ";".join(f"{x:.5f}" for x in ts)
        body = (f'<g transform="translate(400,400)"><g><animateTransform attributeName="transform" type="rotate" from="0" to="-90" dur="{DUR}s" repeatCount="indefinite"/>'
                f'<g><animateTransform attributeName="transform" type="scale" values="{scale}" keyTimes="{kt}" dur="{DUR}s" repeatCount="indefinite"/>{content()}</g></g></g>')
        open("notes/fig_fold_zoom.svg", "w").write(head + body + caption() + "</svg>"); print("wrote notes/fig_fold_zoom.svg")
