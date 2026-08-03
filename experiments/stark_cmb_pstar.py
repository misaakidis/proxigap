#!/usr/bin/env python3
"""The films on the universe prime: p* = 3 * 2^408 + 1.

The BabyBear/Goldilocks instruments (stark_cmb_sky.py, stark_cmb_fall.py) run on 31- and
64-bit fields. This one runs the same measurements on the banked universe prime F(408) —
the least prime with v_2(p-1) = 408 — which is far beyond machine words, so the arithmetic
is Python bigints (pure standard library, as always).

What it does:

    1. proves p* prime (Proth's theorem gives a deterministic certificate; Miller-Rabin is
       run as an independent cross-check) and finds a generator of F_p*^x;
    2. builds an honest rate-1/8 codeword and a melt (uniform random vector) on mu_n;
    3. folds them down the tower with the plain corpus fold c(y) + c(y + m/2), along which
       the Haar ladder shifts by exactly one scale per step;
    4. writes per-frame metrics and per-scale power, and renders three figures: THE FALL
       (frames toward the singularity), THE ASCENT (the same frames read upward from it),
       and the waterfall of angular power against depth.

    python3 stark_cmb_pstar.py [log_n]      # default 16

Outputs are named stark_cmb_pstar_*.
"""

import math
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from stark_crystallography_heatmap import (  # noqa: E402
    Raster,
    colour,
    embed,
    svg_document,
    svg_text,
)
from stark_cmb_sky import draw_disk  # noqa: E402
from stark_cmb_fall import DARK_MULTIPOLE, MISSING, grid_paste  # noqa: E402

# --------------------------------------------------------------------------- the field

TWO_ADICITY = 408
MULTIPLIER = 3
P_STAR = MULTIPLIER * (1 << TWO_ADICITY) + 1

LOG_BLOWUP = 3          # rate 1/8
CELLS = 256             # angular cells per shell in the rendering
FRAME_R = 74
FRAME_PAD = 5
ROWS = ("crystal", "melt")
ROW_TITLE = {"crystal": "CRYSTAL (honest, rate 1/8)", "melt": "MELT (uniform random)"}


def miller_rabin(n, bases):
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in bases:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def proth_witness(p, k, m):
    """Proth's theorem: for p = k*2^m + 1 with k odd and k < 2^m, p is PRIME iff some `a`
    has a^((p-1)/2) = -1 mod p. Such an `a` is a deterministic primality certificate."""
    assert k % 2 == 1 and k < (1 << m)
    for a in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        if pow(a, (p - 1) // 2, p) == p - 1:
            return a
    return None


def generator(p):
    """A generator of F_p^x. With p - 1 = 3 * 2^408 it suffices that g^((p-1)/2) != 1 and
    g^((p-1)/3) != 1."""
    for g in range(2, 100):
        if pow(g, (p - 1) // 2, p) != 1 and pow(g, (p - 1) // 3, p) != 1:
            return g
    raise RuntimeError("no generator found")


# ----------------------------------------------------------------------------- the NTT


def ntt(a, root, p):
    """In-place iterative radix-2 NTT; `root` is a primitive len(a)-th root of unity."""
    n = len(a)
    j = 0
    for i in range(1, n):
        bit = n >> 1
        while j & bit:
            j ^= bit
            bit >>= 1
        j ^= bit
        if i < j:
            a[i], a[j] = a[j], a[i]
    length = 2
    while length <= n:
        wlen = pow(root, n // length, p)
        half = length >> 1
        ws = [1] * half
        w = 1
        for k in range(1, half):
            w = w * wlen % p
            ws[k] = w
        for i in range(0, n, length):
            for k in range(half):
                u = a[i + k]
                v = a[i + k + half] * ws[k] % p
                a[i + k] = (u + v) % p
                a[i + k + half] = (u - v) % p
        length <<= 1
    return a


def intt(a, root, p):
    """Inverse of `ntt` with the same `root` (a primitive len(a)-th root of unity)."""
    n = len(a)
    out = ntt(a, pow(root, p - 2, p), p)
    n_inv = pow(n, p - 2, p)
    return [x * n_inv % p for x in out]


def root_of_unity(n, g, p):
    return pow(g, (p - 1) // n, p)


# ------------------------------------------------------------- the tree basis, mod p*


def haar_transform(v, p):
    """Details by scale (finest first) and the surviving monopole, using the corpus fold
    scaling[y] = v[y] + v[y+m/2] and detail[y] = v[y] - v[y+m/2]."""
    details = []
    cur = list(v)
    while len(cur) > 1:
        half = len(cur) // 2
        details.append([(cur[y] - cur[y + half]) % p for y in range(half)])
        cur = [(cur[y] + cur[y + half]) % p for y in range(half)]
    return details, cur[0]


def plain_fold(v, p):
    half = len(v) // 2
    return [(v[y] + v[y + half]) % p for y in range(half)]


def tree_arc(i, m):
    bits = m.bit_length() - 1
    out = 0
    for b in range(bits):
        if i & (1 << b):
            out |= 1 << (bits - 1 - b)
    return out


def centered(x, p):
    return x - p if x > p // 2 else x


def intensity(x, p):
    u = centered(x, p) / p
    return u * u


def band_edge(coeffs):
    for r in range(len(coeffs) - 1, -1, -1):
        if coeffs[r]:
            return r + 1
    return 0


def sky_statistics(v, p):
    n = len(v)
    ints = [intensity(x, p) for x in v]
    mean = sum(ints) / n
    if mean == 0.0:
        return 0.0, 0.0
    var = sum((x - mean) ** 2 for x in ints) / n
    return mean, math.sqrt(var) / mean


def wrap_on_boundary(v, p):
    """Sample the layer onto the boundary circle by tree arc: (cells, [value/p per cell])."""
    m = len(v)
    cells = min(CELLS, m)
    out = [None] * cells
    for i, value in enumerate(v):
        cell = tree_arc(i, m) * cells // m
        if out[cell] is None:
            out[cell] = value / p
    return cells, [0.0 if x is None else x for x in out]


# ------------------------------------------------------------------------- the figures


def film_figure(name, frames_order, disks, metrics, log_n, subtitle, arrow):
    """One filmstrip. `frames_order` lists frame indices left to right."""
    cell = 2 * (FRAME_R + FRAME_PAD)
    gap = 8
    left, top = 132, 150
    row_h = cell + 64
    width = left + len(frames_order) * (cell + gap) - gap + 40
    height = top + 2 * row_h + 48

    body = [
        svg_text(left - 72, 42, name, size=20, weight="bold"),
        svg_text(left - 72, 66, subtitle, size=12, fill="#b9b9c6"),
        svg_text(left - 72, 84, arrow, size=12, fill="#66e0ff"),
        svg_text(
            left - 72,
            104,
            f"field p* = 3*2^408 + 1 (the universe prime, 410 bits, two-adicity 408); "
            f"n = 2^{log_n}; rate 1/8; plain corpus fold.",
            size=12,
            fill="#b9b9c6",
        ),
    ]
    for ri, variant in enumerate(ROWS):
        y0 = top + ri * row_h
        body.append(
            svg_text(left - 12, y0 + cell / 2, ROW_TITLE[variant], size=13, weight="bold", anchor="end")
        )
        for col, k in enumerate(frames_order):
            x0 = left + col * (cell + gap)
            body.append(embed(disks[variant][k], x0, y0, cell, cell))
            met = metrics[variant][k]
            body.append(
                svg_text(x0 + cell / 2, y0 + cell + 15, f"k = {k}", size=11, anchor="middle")
            )
            body.append(
                svg_text(
                    x0 + cell / 2,
                    y0 + cell + 29,
                    f"m = {met['m']}",
                    size=10,
                    anchor="middle",
                    fill="#9a9aa8",
                )
            )
            body.append(
                svg_text(
                    x0 + cell / 2,
                    y0 + cell + 43,
                    f"dT/T {met['contrast']:.2f}",
                    size=10,
                    anchor="middle",
                    fill="#9a9aa8",
                )
            )
            if met["m"] == 1:
                body.append(
                    svg_text(
                        x0 + cell / 2,
                        y0 + cell + 57,
                        "singularity" if variant == "crystal" else "one number",
                        size=10,
                        anchor="middle",
                        fill="#66e0ff",
                    )
                )
    path = os.path.join(HERE, f"stark_cmb_pstar_{'fall' if 'FALL' in name else 'ascent'}_film")
    ordered = [disks[v][k] for v in ROWS for k in frames_order]
    with open(path + ".png", "wb") as fh:
        fh.write(grid_paste(ordered, len(frames_order)).png())
    with open(path + ".svg", "w") as fh:
        fh.write(svg_document(width, height, "".join(body)))
    return path


def waterfall_figure(power, metrics, log_n):
    frames = sorted(power["crystal"])
    max_scale = max(s for f in power["crystal"].values() for s in f) if frames else 1
    cw, ch = 30, 24
    pw, ph = max_scale * cw, len(frames) * ch
    left, top, gap = 130, 156, 110
    width = left + 2 * pw + gap + 210
    height = top + ph + 150

    vals = [v for var in power.values() for f in var.values() for v in f.values() if v > 0]
    hi = math.log10(max(vals))
    lo = hi - 3.0

    body = [
        svg_text(
            left - 70,
            42,
            "THE WATERFALL ON THE UNIVERSE PRIME — angular power at every depth",
            size=20,
            weight="bold",
        ),
        svg_text(
            left - 70,
            66,
            f"p* = 3*2^408 + 1, n = 2^{log_n}, rate 1/8. x = Haar scale of the current sky "
            "(finest left, redshift 2^s); y = frame; colour = log10 power per cell.",
            size=12,
            fill="#b9b9c6",
        ),
        svg_text(
            left - 70,
            84,
            "Blue = power exactly zero (an extinct multipole); grey = the scale does not exist "
            "at that depth. Falling reads downward, the ascent reads upward.",
            size=12,
            fill="#b9b9c6",
        ),
    ]
    rasters = []
    for pi, variant in enumerate(ROWS):
        ras = Raster(pw, ph, bg=MISSING)
        for row, k in enumerate(frames):
            scales = power[variant][k]
            for s in range(1, max_scale + 1):
                if s not in scales:
                    continue
                v = scales[s]
                c = DARK_MULTIPOLE if v <= 0.0 else colour((math.log10(v) - lo) / (hi - lo))
                ras.fill((s - 1) * cw, row * ch, s * cw - 1, (row + 1) * ch - 1, c)
        rasters.append(ras)
        x0 = left + pi * (pw + gap)
        body.append(embed(ras, x0, top, pw, ph))
        body.append(
            svg_text(x0 + pw / 2, top - 22, ROW_TITLE[variant], size=14, weight="bold", anchor="middle")
        )
        for s in range(1, max_scale + 1):
            body.append(
                svg_text(x0 + (s - 0.5) * cw, top + ph + 16, str(s), size=9, fill="#b9b9c6", anchor="middle")
            )
        body.append(
            svg_text(x0 + pw / 2, top + ph + 36, "Haar scale s", size=12, fill="#b9b9c6", anchor="middle")
        )
    for row, k in enumerate(frames):
        met = metrics["crystal"][k]
        body.append(
            svg_text(left - 10, top + row * ch + ch / 2 + 4, f"k = {k}   m = {met['m']}", size=10, fill="#b9b9c6", anchor="end")
        )
    body.append(svg_text(left + 2 * pw + gap + 16, top - 22, "erased behind (bits)", size=11, fill="#9a9aa8"))
    for row, k in enumerate(frames):
        met = metrics["crystal"][k]
        body.append(
            svg_text(
                left + 2 * pw + gap + 16,
                top + row * ch + ch / 2 + 4,
                f"{met['erased_bits']:.3e}",
                size=10,
                fill="#b9b9c6",
            )
        )
    body.append(
        f'<rect x="{left - 70}" y="{top + ph + 60}" width="16" height="12" fill="rgb(34,74,138)" stroke="#555"/>'
    )
    body.append(svg_text(left - 46, top + ph + 70, "extinct multipole (power exactly 0)", size=11, fill="#b9b9c6"))
    body.append(
        svg_text(
            left - 70,
            top + ph + 96,
            "The crystal keeps exactly three extinct multipoles at every depth while the lit region "
            "loses one scale per step; the melt has none at any depth.",
            size=12,
            fill="#b9b9c6",
        )
    )
    path = os.path.join(HERE, "stark_cmb_pstar_waterfall")
    with open(path + ".png", "wb") as fh:
        fh.write(grid_paste(rasters, 2, gap=10).png())
    with open(path + ".svg", "w") as fh:
        fh.write(svg_document(width, height, "".join(body)))
    return path


# ------------------------------------------------------------------------------- main


def main():
    log_n = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    n = 1 << log_n
    p = P_STAR
    bits_per_cell = math.log2(p)
    t_all = time.time()

    print(f"universe prime p* = 3*2^{TWO_ADICITY} + 1  ({p.bit_length()} bits)")
    t = time.time()
    witness = proth_witness(p, MULTIPLIER, TWO_ADICITY)
    mr_bases = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71]
    mr_ok = miller_rabin(p, mr_bases)
    g = generator(p)
    print(
        f"  Proth certificate a = {witness} (deterministic: p* IS prime)   "
        f"Miller-Rabin over the first {len(mr_bases)} primes: {mr_ok}   generator g = {g}   "
        f"[{time.time() - t:.2f}s]"
    )
    assert witness is not None and mr_ok
    assert n <= 1 << TWO_ADICITY
    omega = root_of_unity(n, g, p)
    assert pow(omega, n, p) == 1 and pow(omega, n // 2, p) != 1

    # ---- the two codewords
    t = time.time()
    rng = random.Random(0xC0FFEE ^ log_n)
    coeffs = [rng.randrange(1, p) for _ in range(n >> LOG_BLOWUP)] + [0] * (n - (n >> LOG_BLOWUP))
    crystal = ntt(list(coeffs), omega, p)
    melt = [rng.randrange(0, p) for _ in range(n)]
    print(f"  codewords built (n = 2^{log_n} = {n})   [{time.time() - t:.2f}s]")

    # ---- the towers, and the measurements at every depth
    metrics = {v: {} for v in ROWS}
    power = {v: {} for v in ROWS}
    disks = {v: {} for v in ROWS}
    three_probe = {}
    for variant, leaf in (("crystal", crystal), ("melt", melt)):
        t = time.time()
        layers = [leaf]
        while len(layers[-1]) > 1:
            layers.append(plain_fold(layers[-1], p))
        rings = [wrap_on_boundary(layer, p) for layer in layers]

        for k, layer in enumerate(layers):
            m = len(layer)
            details, _ = haar_transform(layer, p)
            scales = {}
            dark = 0
            for k1, d in enumerate(details):
                pw_ = sum(intensity(x, p) for x in d)
                scales[k1 + 1] = pw_ / len(d)
                if all(x == 0 for x in d):
                    dark += 1
            power[variant][k] = scales
            mean, contrast = sky_statistics(layer, p)
            if m > 1:
                w_m = root_of_unity(m, g, p)
                spec = intt(list(layer), w_m, p)
                edge = band_edge(spec)
                lit = sum(1 for c in spec if c) / m
            else:
                spec, edge, lit = layer, 1 if layer[0] else 0, 1.0 if layer[0] else 0.0
            metrics[variant][k] = {
                "m": m,
                "scales": len(details),
                "lit_scales": len(details) - dark,
                "dark_scales": dark,
                "band_edge": edge,
                "spectral_lit": lit,
                "mean": mean,
                "contrast": contrast,
                "erased_cells": n - m,
                "erased_bits": (n - m) * bits_per_cell,
                "created_cells": m // 2,
                "created_bits": (m // 2) * bits_per_cell,
            }
            if k == 0:
                # the multiplier-3 look: do frequencies divisible by 3 behave specially?
                a = [intensity(c, p) for r, c in enumerate(spec) if r % 3 == 0]
                b = [intensity(c, p) for r, c in enumerate(spec) if r % 3]
                za = sum(1 for r, c in enumerate(spec) if r % 3 == 0 and c == 0)
                zb = sum(1 for r, c in enumerate(spec) if r % 3 and c == 0)
                three_probe[variant] = (
                    sum(a) / len(a),
                    sum(b) / len(b),
                    za / len(a),
                    zb / len(b),
                )
            disks[variant][k] = draw_disk(
                rings[k:], 0.0, 1.0, "linear", radius=FRAME_R, pad=FRAME_PAD
            )
        print(f"  {variant}: {len(layers)} frames measured and drawn   [{time.time() - t:.2f}s]")

    # ---- CSVs
    with open(os.path.join(HERE, "stark_cmb_pstar_metrics.csv"), "w") as fh:
        fh.write(
            "# p* = 3*2^408+1, Proth certificate a=%d, generator g=%d, n=2^%d, rate=1/8, plain corpus fold\n"
            % (witness, g, log_n)
        )
        fh.write(
            "variant,frame,m,scales,lit_scales,dark_scales,band_edge,spectral_lit_fraction,"
            "sky_mean_intensity,sky_contrast,erased_cells,erased_bits,created_cells,created_bits\n"
        )
        for variant in ROWS:
            for k in sorted(metrics[variant]):
                r = metrics[variant][k]
                fh.write(
                    f"{variant},{k},{r['m']},{r['scales']},{r['lit_scales']},{r['dark_scales']},"
                    f"{r['band_edge']},{r['spectral_lit']:.6f},{r['mean']:.6f},{r['contrast']:.6f},"
                    f"{r['erased_cells']},{r['erased_bits']:.1f},{r['created_cells']},{r['created_bits']:.1f}\n"
                )
    with open(os.path.join(HERE, "stark_cmb_pstar_haar.csv"), "w") as fh:
        fh.write("# per-frame angular power spectrum on p* = 3*2^408+1\n")
        fh.write("variant,frame,m,scale,cells,redshift,power_per_cell\n")
        for variant in ROWS:
            for k in sorted(power[variant]):
                m = metrics[variant][k]["m"]
                for s, v in sorted(power[variant][k].items()):
                    fh.write(f"{variant},{k},{m},{s},{m >> s},{1 << s},{v:.6e}\n")

    # ---- the figures
    frames = sorted(metrics["crystal"])
    t = time.time()
    fall = film_figure(
        "THE FALL ON THE UNIVERSE PRIME — the sky at each depth, boundary to singularity",
        frames,
        disks,
        metrics,
        log_n,
        "frame k is built from the remaining tower (layers k and below); the disk loses one "
        "annulus per step and the last frame is one cell.",
        "ARROW: fold / thermodynamic — time runs left to right, each step erases the peeled layer.",
    )
    ascent = film_figure(
        "THE ASCENT ON THE UNIVERSE PRIME — the same tower read upward from the singularity",
        list(reversed(frames)),
        disks,
        metrics,
        log_n,
        "the same frames, opposite reading: the sky refines by one scale per step and dT/T rises "
        "from exactly 0; each step needs the peeled layer back.",
        "ARROW: unfold / genesis-retrodiction — reading right to left in the fall's order, "
        "information is CREATED, not erased.",
    )
    water = waterfall_figure(power, metrics, log_n)
    print(f"  figures rendered   [{time.time() - t:.2f}s]")

    # ---- the verdict, printed
    print("\nPERSISTENCE at p*:")
    for variant in ROWS:
        dark = [metrics[variant][k]["dark_scales"] for k in frames]
        lit = [metrics[variant][k]["lit_scales"] for k in frames]
        edges = [metrics[variant][k]["band_edge"] for k in frames]
        print(f"  {variant:8s} dark per frame: {dark}")
        print(f"  {variant:8s} lit  per frame: {lit}")
        print(f"  {variant:8s} band edge:      {edges}")
        print(
            f"  {variant:8s} dT/T first/last: {metrics[variant][0]['contrast']:.4f} -> "
            f"{metrics[variant][frames[-1]]['contrast']:.4f}"
        )
    print(
        f"  horizon ledger at the bottom: {metrics['crystal'][frames[-1]]['erased_cells']} cells = "
        f"{metrics['crystal'][frames[-1]]['erased_bits']:.4e} bits "
        f"({bits_per_cell:.3f} bits per cell)"
    )
    print("\nmultiplier-3 probe (leaf spectrum: mean intensity and zero fraction):")
    for variant in ROWS:
        ma, mb, za, zb = three_probe[variant]
        print(
            f"  {variant:8s} 3|r: mean {ma:.6f}, zeros {za:.6f}   "
            f"3!|r: mean {mb:.6f}, zeros {zb:.6f}"
        )
    for pth in (fall, ascent, water):
        print(os.path.basename(pth) + ".png/.svg")
    print(f"total {time.time() - t_all:.1f}s")


if __name__ == "__main__":
    main()
