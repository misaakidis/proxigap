#!/usr/bin/env python3
r"""THE delta* SANDWICH IN AFFINE COORDINATES, and the diagram.

The delta-neighbourhood of C is the arrangement of C(n,t) affine flats
V_T = C + Coord_T, each of codimension s = n - k - t (the SURPLUS).  So the
natural coordinate is not delta but the surplus rate sigma = s/n = 1-rho-delta:
"how much redundancy is left after the erasure budget is spent".

In that coordinate every bound in the sandwich is a statement about how thin
an arrangement of q-ary affine flats can be:

  total measure of the arrangement  =  #flats x q^{-s}  =  2^{n H2(delta) - s b}
                                                                  (b = log2 q)

so the arrangement fills the ambient space exactly when s*b = n*H2(delta),
i.e. when the CODIMENSION equals the ENTROPY OF THE INDEX SET.  Solving

    (1 - rho - delta) * b  =  H2(delta) + 128/n

is the prize's threshold -- and it is exactly the q-ary Gilbert-Varshamov
relative distance at rate rho (up to the 128-bit security shift and a
log_q(q-1) correction of order 1/(q ln q)).  This script checks that
identification numerically and emits the diagram.

Sandwich at the prize instance (n = 2^20, b = log2 q = 255, eps* = 2^-128):
  proved UNSAFE   for delta >= delta*  (Cho26 instantiation, notes/PRIZE_*)
  OPEN            for delta_Johnson < delta < delta*      <-- the prize
  proved SAFE     for delta <= delta_Johnson = 1 - sqrt(rho)   (literature)
  proved SAFE     for delta <= min(1-rho^(1/3), (1-rho)/2)     (this program,
                  elementary; notes/AFFINE_COLLAPSE_20260814.md)
"""
import math

N = 1 << 20          # n = 2^20
B = 255              # log2 |F|, |F| < 2^256
SEC = 128            # eps* = 2^-128
RATES = [0.5, 0.25, 0.125, 0.0625]


def H2(x):
    if x <= 0.0 or x >= 1.0:
        return 0.0
    return -x * math.log2(x) - (1 - x) * math.log2(1 - x)


def delta_star(rho, n=N, b=B, sec=SEC):
    # smallest integer surplus s with s*b >= n*H2(1-rho-s/n) + sec
    s = 1
    while s < n:
        d = 1 - rho - s / n
        if d <= 0:
            break
        if s * b >= n * H2(d) + sec:
            return s, 1 - rho - s / n
        s += 1
    return None, None


def delta_gv_continuous(rho, b=B):
    # solve delta = 1 - rho - H2(delta)/b  by iteration (no security shift)
    d = 1 - rho
    for _ in range(200):
        d = 1 - rho - H2(d) / b
    return d


def hq(x, b):
    # q-ary entropy in units where log_q q = 1; log_q(q-1) = 1 - log_q(q/(q-1))
    q_ratio = math.log2(1 / (1 - 2.0 ** (-b))) / b if b < 60 else 0.0
    return x * (1 - q_ratio) + H2(x) / b


def gv_from_qary_entropy(rho, b=B):
    # classical q-ary Gilbert-Varshamov: rate = 1 - H_q(delta)
    lo, hi = 0.0, 1.0 - 1e-15
    for _ in range(200):
        mid = (lo + hi) / 2
        if 1 - hq(mid, b) > rho:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def johnson(rho):
    return 1 - math.sqrt(rho)


def elementary(rho):
    return min(1 - rho ** (1 / 3), (1 - rho) / 2)


def table():
    print(f"n = 2^20 = {N}, b = log2|F| = {B}, security = 2^-{SEC}\n")
    hdr = ("  rho    capacity   delta*(s*)      s*     GV(q-ary)  "
           "|GV-delta*|   Johnson    elementary")
    print(hdr)
    print("  " + "-" * (len(hdr) - 2))
    for rho in RATES:
        s, ds = delta_star(rho)
        gv = gv_from_qary_entropy(rho)
        print(f"  {rho:6.4f}  {1 - rho:8.6f}  {ds:.6f}  {s:6d}  "
              f"{gv:9.6f}   {abs(gv - ds):.2e}   {johnson(rho):8.6f}  "
              f"{elementary(rho):8.6f}")

    print("\n  SURPLUS RATES  sigma = s/n = 1 - rho - delta"
          "   (the codimension per coordinate)")
    hdr2 = ("  rho     sigma at delta*   sigma at Johnson   sigma at elem"
            "    Johnson/delta*  elem/delta*")
    print(hdr2)
    print("  " + "-" * (len(hdr2) - 2))
    for rho in RATES:
        s, ds = delta_star(rho)
        sig = s / N
        sj = 1 - rho - johnson(rho)
        se = 1 - rho - elementary(rho)
        print(f"  {rho:6.4f}   {sig:.7f}        {sj:.7f}        {se:.7f}"
              f"     {sj / sig:8.1f}x    {se / sig:7.1f}x")

    print("\n  THE OPEN BAND (the prize):  Johnson < delta < delta*")
    for rho in RATES:
        s, ds = delta_star(rho)
        print(f"    rho={rho:6.4f}:  ({johnson(rho):.6f}, {ds:.6f})"
              f"   width {ds - johnson(rho):.6f}"
              f"   = {100 * (ds - johnson(rho)) / (1 - rho):5.2f}% of capacity")

    print("\n  QUANTIZATION: surplus is an integer, so eps jumps by"
          f" b = {B} bits per unit of s;")
    print(f"  one unit of s is a delta-step of 1/n = {1 / N:.3e}.")
    for rho in RATES:
        s, ds = delta_star(rho)
        d_below = 1 - rho - (s - 1) / N
        eps_at = (s * B - N * H2(ds))
        eps_below = ((s - 1) * B - N * H2(d_below))
        print(f"    rho={rho:6.4f}: s*={s:5d} -> log2(1/eps) = {eps_at:9.1f};"
              f"  s*-1 -> {eps_below:9.1f}   (jump {eps_at - eps_below:.1f})")


# ----------------------------------------------------------------- diagram
W, HH = 1040, 1180
PAD_L, PAD_R = 92, 26


def svg_open():
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}"'
            f' height="{HH}" viewBox="0 0 {W} {HH}" font-family="Helvetica,'
            ' Arial, sans-serif">',
            f'<rect width="{W}" height="{HH}" fill="#ffffff"/>']


def txt(x, y, s, size=13, fill="#222", anchor="start", weight="normal",
        style="normal"):
    s = (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}"'
            f' text-anchor="{anchor}" font-weight="{weight}"'
            f' font-style="{style}">{s}</text>')


def poly(pts, stroke, width=2.4, dash=None, fill="none"):
    d = " ".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<polyline points="{d}" fill="{fill}" stroke="{stroke}"'
            f' stroke-width="{width}"{da} stroke-linejoin="round"/>')


def band(top, bot, colour, opacity):
    pts = top + list(reversed(bot))
    d = " ".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    return (f'<polygon points="{d}" fill="{colour}" opacity="{opacity}"'
            f' stroke="none"/>')


def panel_delta(y0, h):
    """delta vs rho, linear."""
    out = []
    x0, x1 = PAD_L, W - PAD_R
    ytop, ybot = y0, y0 + h

    def X(rho):
        return x0 + rho * (x1 - x0)

    def Y(d):
        return ybot - d * (ybot - ytop)

    out.append(f'<rect x="{x0}" y="{ytop}" width="{x1 - x0}"'
               f' height="{h}" fill="#fcfcfc" stroke="#d8d8d8"/>')
    rr = [i / 400 for i in range(2, 399)]
    cap = [(X(r), Y(1 - r)) for r in rr]
    ds = [(X(r), Y(delta_gv_continuous(r))) for r in rr]
    jo = [(X(r), Y(johnson(r))) for r in rr]
    el = [(X(r), Y(elementary(r))) for r in rr]
    base = [(X(r), Y(0.0)) for r in rr]
    top = [(X(r), Y(1.0)) for r in rr]

    out.append(band(top, ds, "#d93025", 0.13))       # unsafe
    out.append(band(ds, jo, "#f2a51a", 0.20))        # OPEN -- the prize
    out.append(band(jo, base, "#1e8e3e", 0.13))      # safe (literature)

    for f, lab in ((0.25, ""), (0.5, ""), (0.75, "")):
        out.append(f'<line x1="{x0}" y1="{Y(f):.1f}" x2="{x1}"'
                   f' y2="{Y(f):.1f}" stroke="#e6e6e6"/>')
    out.append(poly(cap, "#111", 1.6, dash="5,4"))
    out.append(poly(ds, "#d93025", 2.8))
    out.append(poly(jo, "#1e8e3e", 2.6))
    out.append(poly(el, "#0b62c4", 2.2, dash="7,4"))

    for r in RATES:
        _, d = delta_star(r)
        out.append(f'<circle cx="{X(r):.1f}" cy="{Y(d):.1f}" r="4.2"'
                   f' fill="#d93025" stroke="#fff" stroke-width="1.4"/>')
        out.append(f'<circle cx="{X(r):.1f}" cy="{Y(johnson(r)):.1f}" r="4.2"'
                   f' fill="#1e8e3e" stroke="#fff" stroke-width="1.4"/>')

    # axes
    for i in range(6):
        d = i / 5
        out.append(txt(x0 - 10, Y(d) + 4, f"{d:.1f}", 12, "#555", "end"))
        out.append(f'<line x1="{x0 - 5}" y1="{Y(d):.1f}" x2="{x0}"'
                   f' y2="{Y(d):.1f}" stroke="#999"/>')
    for i in range(6):
        r = i / 5
        out.append(txt(X(r), ybot + 18, f"{r:.1f}", 12, "#555", "middle"))
    out.append(txt((x0 + x1) / 2, ybot + 40, "rate  ρ = k/n", 14,
                   "#333", "middle"))
    out.append(txt(x0 - 62, (ytop + ybot) / 2,
                   "δ", 16, "#333", "middle"))
    out.append(txt(x0, ytop - 12,
                   "A.  the sandwich in δ", 15, "#111", weight="bold"))

    lx, ly = x0 + 16, ytop + 22
    for i, (c, s) in enumerate((
            ("#111", "capacity  1−ρ   (Singleton, Sudan L4)"),
            ("#d93025",
             "δ*  =  q-ary Gilbert–Varshamov  — proved UNSAFE above"),
            ("#1e8e3e",
             "Johnson  1−√ρ  (Elias–Bassalygo–Johnson, L9)"
             " — proved SAFE below"),
            ("#0b62c4",
             "elementary safe bound proved here  min(1−ρ^⅓,"
             " (1−ρ)/2)"))):
        out.append(f'<line x1="{lx}" y1="{ly + i * 19 - 4}" x2="{lx + 26}"'
                   f' y2="{ly + i * 19 - 4}" stroke="{c}" stroke-width="3"/>')
        out.append(txt(lx + 33, ly + i * 19, s, 12, "#333"))
    out.append(txt(X(0.62), Y(0.62), "OPEN — the prize", 15, "#a5670a",
                   "middle", weight="bold"))
    return out


def panel_surplus(y0, h):
    """surplus rate sigma = 1-rho-delta, log scale -- the affine coordinate."""
    out = []
    x0, x1 = PAD_L, W - PAD_R
    ytop, ybot = y0, y0 + h
    lo, hi = -4.0, 0.0            # log10 sigma

    def X(rho):
        return x0 + rho * (x1 - x0)

    def Y(sig):
        v = max(math.log10(max(sig, 1e-12)), lo)
        return ybot - (v - lo) / (hi - lo) * (ybot - ytop)

    out.append(f'<rect x="{x0}" y="{ytop}" width="{x1 - x0}"'
               f' height="{h}" fill="#fcfcfc" stroke="#d8d8d8"/>')
    rr = [i / 400 for i in range(2, 399)]
    sig_star = [(X(r), Y(1 - r - delta_gv_continuous(r))) for r in rr]
    sig_john = [(X(r), Y(1 - r - johnson(r))) for r in rr]
    sig_elem = [(X(r), Y(1 - r - elementary(r))) for r in rr]
    floor_ = [(X(r), Y(10 ** lo)) for r in rr]
    ceil_ = [(X(r), Y(1.0)) for r in rr]

    out.append(band(sig_star, floor_, "#d93025", 0.13))
    out.append(band(sig_john, sig_star, "#f2a51a", 0.20))
    out.append(band(ceil_, sig_john, "#1e8e3e", 0.13))

    for e in range(-4, 1):
        out.append(f'<line x1="{x0}" y1="{Y(10.0 ** e):.1f}" x2="{x1}"'
                   f' y2="{Y(10.0 ** e):.1f}" stroke="#ececec"/>')
        out.append(txt(x0 - 10, Y(10.0 ** e) + 4, f"10^{e}", 12, "#555",
                       "end"))
    out.append(poly(sig_star, "#d93025", 2.8))
    out.append(poly(sig_john, "#1e8e3e", 2.6))
    out.append(poly(sig_elem, "#0b62c4", 2.2, dash="7,4"))

    for r in RATES:
        s, _ = delta_star(r)
        out.append(f'<circle cx="{X(r):.1f}" cy="{Y(s / N):.1f}" r="4.2"'
                   f' fill="#d93025" stroke="#fff" stroke-width="1.4"/>')
        out.append(txt(X(r), Y(s / N) - 11, f"s*={s}", 11, "#a01b12",
                       "middle"))
    for i in range(6):
        r = i / 5
        out.append(txt(X(r), ybot + 18, f"{r:.1f}", 12, "#555", "middle"))
    out.append(txt((x0 + x1) / 2, ybot + 40, "rate  ρ = k/n", 14,
                   "#333", "middle"))
    out.append(txt(x0 - 66, (ytop + ybot) / 2,
                   "σ = s/n", 14, "#333", "middle"))
    out.append(txt(x0, ytop - 12,
                   "B.  the same sandwich in the affine coordinate:"
                   " surplus rate σ = s/n = 1−ρ−δ"
                   "  (log scale)", 15, "#111", weight="bold"))
    out.append(txt(X(0.30), Y(0.5),
                   "SAFE (proved) — flats are thin", 13, "#12652c"))
    out.append(txt(X(0.30), Y(0.028),
                   "OPEN — the prize band", 14, "#a5670a", weight="bold"))
    out.append(txt(X(0.30), Y(0.0004),
                   "UNSAFE (proved) — the flats cover", 13, "#a01b12"))
    out.append(txt(X(0.02), Y(0.0016),
                   "σ* = H₂(ρ)/log₂q  ≈ 1/255",
                   12, "#a01b12"))
    return out


def panel_cartoon(y0, h):
    """the affine mechanism: transversal vs contained."""
    out = []
    x0, x1 = PAD_L, W - PAD_R
    out.append(txt(x0, y0 - 12,
                   "C.  why the boundary is a covering threshold:"
                   " the δ-neighbourhood IS an arrangement of C(n,t)"
                   " flats of codimension s", 15, "#111", weight="bold"))
    out.append(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{h}"'
               f' fill="#fcfcfc" stroke="#d8d8d8"/>')
    cx = x0 + 150
    cy = y0 + h / 2
    for i, (dx, col) in enumerate(((-70, "#8ab4f8"), (0, "#8ab4f8"),
                                   (70, "#8ab4f8"))):
        out.append(f'<line x1="{cx + dx - 40}" y1="{y0 + 26}"'
                   f' x2="{cx + dx + 40}" y2="{y0 + h - 26}"'
                   f' stroke="{col}" stroke-width="9" opacity="0.55"/>')
    out.append(f'<line x1="{cx - 130}" y1="{cy + 46}" x2="{cx + 150}"'
               f' y2="{cy - 46}" stroke="#d93025" stroke-width="2.6"/>')
    out.append(txt(cx - 130, y0 + h - 6,
                   "s LARGE: thin flats, the line crosses few",
                   12, "#333"))
    out.append(txt(cx + 8, cy - 54, "line", 11, "#a01b12"))

    cx2 = x0 + 560
    for dx in range(-150, 160, 26):
        out.append(f'<line x1="{cx2 + dx - 40}" y1="{y0 + 26}"'
                   f' x2="{cx2 + dx + 40}" y2="{y0 + h - 26}"'
                   f' stroke="#8ab4f8" stroke-width="9" opacity="0.55"/>')
    out.append(f'<line x1="{cx2 - 180}" y1="{cy + 46}" x2="{cx2 + 180}"'
               f' y2="{cy - 46}" stroke="#d93025" stroke-width="2.6"/>')
    out.append(txt(cx2 - 180, y0 + h - 6,
                   "s SMALL: 2^{nH₂(δ)} flats × q^{−s}"
                   " ≥ 1  — they cover, every line is caught",
                   12, "#333"))
    return out


def diagram(path):
    out = svg_open()
    out.append(txt(PAD_L, 34,
                   "The δ* sandwich for mutual correlated agreement",
                   21, "#111", weight="bold"))
    out.append(txt(PAD_L, 56,
                   "prize instance:  n = 2²⁰,  |F| < 2²⁵⁶"
                   " (b = log₂q = 255),  ε* = 2⁻¹²⁸."
                   "   Dots mark the four prize rates ½, ¼, ⅛,"
                   " 1/16.", 13, "#555"))
    out.extend(panel_delta(104, 330))
    out.extend(panel_surplus(556, 300))
    out.extend(panel_cartoon(960, 150))
    out.append(txt(PAD_L, HH - 22,
                   "δ* solves  (1−ρ−δ)·log₂q"
                   " = H₂(δ) + 128/n :  codimension = entropy of the"
                   " index set.  That is the q-ary Gilbert–Varshamov"
                   " radius.", 12.5, "#444"))
    out.append("</svg>")
    with open(path, "w") as fh:
        fh.write("\n".join(out))
    print(f"\n  diagram written to {path}")


if __name__ == "__main__":
    table()
    diagram("/home/user/proxigap/figures/delta_star_sandwich.svg")
