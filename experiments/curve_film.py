#!/usr/bin/env python3
"""THE CURVE FILM -- the 2-isogeny graph as fold-time, on the ELLIPTIC LIFT.

Instrument for notes/curve_snapshots.md section 2.  Everything here is measured on the
ELLIPTIC LIFT -- j-invariants over F_p and the 2-isogeny graph on them.  Nothing in this
file is a statement about the crystal.  The volcano / rim / floor vocabulary is used
descriptively and is own-knowledge (no scan round has run on it).

WHAT IT DOES
  1. builds the full 2-isogeny graph on j in F_p from the classical modular polynomial
     Phi_2, for a prime sweep chosen to vary v_2(p-1);
  2. classifies components: supersingular cluster (detected by a_p = 0 from an exact point
     count on one model per j) against ordinary components;
  3. measures each ordinary component's rim (its 2-core cycle), depth (rim to floor) and
     size;
  4. films descending walks -- one frame per step, frame = the current j -- and renders the
     trajectories waterfall-style;
  5. answers the pre-registered question: how do max depth and rim statistics vary with
     v_2(p-1)?  The prediction is printed BEFORE the table.

  python3 curve_film.py > curve_film_out.txt
"""

import math
import os
import random
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from stark_crystallography_heatmap import (  # noqa: E402
    Raster,
    colour,
    embed,
    svg_document,
    svg_text,
)
from stark_cmb_sky import line  # noqa: E402

# The classical modular polynomial of level 2, as an explicit integer polynomial:
#   Phi_2(X,Y) = X^3 + Y^3 - X^2 Y^2 + 1488(X^2 Y + X Y^2) - 162000(X^2 + Y^2)
#                + 40773375 XY + 8748000000(X + Y) - 157464000000000
# Stored as the coefficients of Y^3, Y^2, Y^1, Y^0, each a polynomial in X.
PHI2_Y = (
    (1,),                                              # Y^3
    (-162000, 1488, -1),                               # Y^2: -X^2 + 1488X - 162000
    (8748000000, 40773375, 1488),                      # Y^1
    (-157464000000000, 8748000000, -162000, 1),        # Y^0
)

PRIMES = [
    # the commissioned sweep
    (97, "admissible-type"),
    (103, "low-2-adicity control"),
    (193, "admissible-type"),
    (199, "low-2-adicity control"),
    (257, "admissible-type"),
    (263, "low-2-adicity control"),
    (577, "admissible-type"),
    (769, "admissible-type"),
    # added by the instrument: the commissioned sweep confounds v_2(p-1) with p mod 4
    # (every control has v_2 = 1, i.e. p = 3 mod 4), so these break the confound by
    # filling in the intermediate valuations, all with p = 1 mod 4.
    (101, "intermediate v2"),
    (233, "intermediate v2"),
    (241, "intermediate v2"),
    (281, "intermediate v2"),
    (337, "intermediate v2"),
]


def v2(m):
    k = 0
    while m % 2 == 0:
        m //= 2
        k += 1
    return k


def polyval(coeffs, x, p=None):
    """Horner on a low-degree-first coefficient tuple."""
    acc = 0
    for c in reversed(coeffs):
        acc = acc * x + c
        if p:
            acc %= p
    return acc


def phi2(x, y, p):
    """Phi_2(x, y) mod p."""
    cy = [polyval(c, x, p) for c in PHI2_Y]      # Y^3, Y^2, Y, 1
    return (((cy[0] * y + cy[1]) * y + cy[2]) * y + cy[3]) % p


def phi2_in_Y(x, p):
    """Coefficients of Phi_2(x, Y) as a cubic in Y, high degree first."""
    return [polyval(c, x, p) for c in PHI2_Y]


# ------------------------------------------------------------------ sanity on Phi_2


def polymul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            out[i + j] += u * v
    return out


def check_phi2():
    """Two independent checks before any measurement."""
    # (a) the diagonal: Phi_2(X, X) should be -(X-1728)(X-8000)(X+3375)^2 over Z.
    diag = [0] * 5
    for k, c in enumerate(PHI2_Y):            # c multiplies Y^(3-k); on the diagonal Y = X
        shift = 3 - k
        for i, u in enumerate(c):
            diag[i + shift] += u
    target = polymul(polymul([-1728, 1], [-8000, 1]), polymul([3375, 1], [3375, 1]))
    target = [-t for t in target]
    ok_diag = diag == target
    return ok_diag, diag, target


def check_models(p):
    """(c) every j must be recovered from its own model."""
    bad = [j for j in range(p) if j_of(*curve_of_j(j, p), p) != j]
    return bad


def legendre_table(p):
    sq = set((x * x) % p for x in range(p))
    return sq


def j_of(a, b, p):
    d = (4 * pow(a, 3, p) + 27 * pow(b, 2, p)) % p
    if d == 0:
        return None
    return 1728 * 4 * pow(a, 3, p) * pow(d, p - 2, p) % p


def curve_of_j(j, p):
    """A model with the given j-invariant."""
    if j % p == 0:
        return (0, 1)
    if j % p == 1728 % p:
        return (1, 0)
    w = (1728 - j) % p
    return (3 * j * w % p, 2 * j * w * w % p)


def check_velu(p, sq, trials=200):
    """(b) Phi_2 against real 2-isogenies: Velu from a rational 2-torsion point."""
    rng = random.Random(7)
    good = bad = 0
    for _ in range(trials):
        a, b = rng.randrange(p), rng.randrange(p)
        if (4 * pow(a, 3, p) + 27 * b * b) % p == 0:
            continue
        roots = [x for x in range(p) if (pow(x, 3, p) + a * x + b) % p == 0]
        if not roots:
            continue
        x0 = roots[0]
        t = (3 * x0 * x0 + a) % p
        w = x0 * t % p
        a2, b2 = (a - 5 * t) % p, (b - 7 * w) % p
        j1, j2 = j_of(a, b, p), j_of(a2, b2, p)
        if j1 is None or j2 is None:
            continue
        if phi2(j1, j2, p) == 0:
            good += 1
        else:
            bad += 1
    return good, bad


# --------------------------------------------------------------------- the graph


def build_graph(p):
    """Adjacency with multiplicities: adj[j] = {j': multiplicity of the root j'}."""
    adj = {}
    for x in range(p):
        c3, c2, c1, c0 = phi2_in_Y(x, p)
        coeffs = [c0, c1, c2, c3]            # low degree first
        roots = {}
        for y in range(p):
            if polyval(coeffs, y, p) == 0:
                # multiplicity by synthetic division
                cur, m = coeffs[:], 0
                while len(cur) > 1 and polyval(cur, y, p) == 0:
                    new = [0] * (len(cur) - 1)
                    carry = 0
                    for i in range(len(cur) - 1, 0, -1):
                        new[i - 1] = (cur[i] + carry) % p
                        carry = new[i - 1] * y % p
                    cur = new
                    m += 1
                roots[y] = m
        adj[x] = roots
    return adj


def supersingular_set(p, sq):
    """a_p = 0 by exact point count on one model per j (p > 3, so a_p = 0 iff supersingular;
    the twist only flips the sign of a_p, so the model choice is immaterial)."""
    ss = set()
    for j in range(p):
        a, b = curve_of_j(j, p)
        s = 0
        for x in range(p):
            u = (pow(x, 3, p) + a * x + b) % p
            s += 0 if u == 0 else (1 if u in sq else -1)
        if -s % p == 0:          # a_p = -s
            ss.add(j)
    return ss


def components(adj, nodes):
    seen, comps = set(), []
    for start in nodes:
        if start in seen:
            continue
        stack, comp = [start], []
        seen.add(start)
        while stack:
            u = stack.pop()
            comp.append(u)
            for v in adj[u]:
                if v in nodes and v not in seen:
                    seen.add(v)
                    stack.append(v)
        comps.append(comp)
    return comps


def core_and_depth(adj, comp):
    """Volcano structure of one component.

    The rim/crater is found by HEIGHT FROM THE FLOOR, not by a 2-core: a volcano whose
    crater is a single vertex carrying no self-loop is a TREE, and 2-core pruning would
    report no rim at all for it (the most common case in this sweep).  So: floor = vertices
    of rational degree <= 1; height = distance to the nearest floor vertex; crater =
    the vertices of maximal height; depth = that maximum.  The 2-core is still reported, as
    the genuine rim CYCLE length when one exists (0 when the component is a tree)."""
    inside = set(comp)
    deg = {}
    for u in comp:
        d = 0
        for v, m in adj[u].items():
            if v in inside:
                d += 2 * m if v == u else m
        deg[u] = d

    # the 2-core, i.e. the rim cycle when there is one
    alive, live_deg = set(comp), dict(deg)
    changed = True
    while changed:
        changed = False
        for u in list(alive):
            if live_deg[u] <= 1:
                alive.discard(u)
                for v, m in adj[u].items():
                    if v in alive:
                        live_deg[v] -= m
                changed = True
    cycle_len = len(alive)

    floor = [u for u in comp if deg[u] <= 1]
    if not floor:                       # a pure cycle: crater is everything, no descent
        return set(comp), 0, {u: 0 for u in comp}, cycle_len
    height, frontier, h = {u: 0 for u in floor}, list(floor), 0
    while frontier:
        nxt = []
        h += 1
        for u in frontier:
            for v in adj[u]:
                if v in inside and v not in height:
                    height[v] = h
                    nxt.append(v)
        frontier = nxt
    depth = max(height.values())
    crater = {u for u, hh in height.items() if hh == depth}
    level = {u: depth - hh for u, hh in height.items()}
    return crater, depth, level, cycle_len


# ----------------------------------------------------------------------- the film


def descending_walks(adj, comp, rim, level, rng, nwalks=40):
    """One frame per step: start at the rim, step to a strictly deeper neighbour until the
    floor.  Returns the list of j-trajectories."""
    if not rim:
        return []
    walks = []
    starts = sorted(rim)
    for i in range(nwalks):
        j = starts[i % len(starts)]
        traj = [j]
        while True:
            down = [v for v in adj[j] if v in level and level[v] == level[j] + 1]
            if not down:
                break
            j = rng.choice(sorted(down))
            traj.append(j)
        walks.append(traj)
    return walks


def descent_profile(adj, comp, level, depth):
    """Elliptic shell occupancy: how many j admit a descending chain of length >= k."""
    if depth is None:
        return {}
    prof = Counter()
    for u in comp:
        prof[depth - level[u]] += 1
    return {k: sum(c for kk, c in prof.items() if kk >= k) for k in range(0, depth + 1)}


# -------------------------------------------------------------------------- render


def render_waterfall(results, path):
    cw, ch, gap = 16, 10, 26
    cols = 4
    panels = []
    for p, r in results:
        walks = r["walks"]
        if not walks:
            panels.append((p, Raster(cw, ch, bg=(30, 30, 38))))
            continue
        w = max(len(t) for t in walks)
        ras = Raster(w * cw, len(walks) * ch, bg=(24, 24, 30))
        for i, traj in enumerate(walks):
            for s, j in enumerate(traj):
                ras.fill(s * cw, i * ch, (s + 1) * cw - 1, (i + 1) * ch - 1,
                         colour(j / p))
        panels.append((p, ras))
    pw = max(r.w for _, r in panels)
    ph = max(r.h for _, r in panels)
    left, top = 96, 120
    width = left + cols * (pw + 60) + 40
    rows = (len(panels) + cols - 1) // cols
    height = top + rows * (ph + 78) + 40
    body = [
        svg_text(left - 40, 42, "THE CURVE FILM (ELLIPTIC LIFT) — descending 2-isogeny walks",
                 size=20, weight="bold"),
        svg_text(left - 40, 66,
                 "one frame per step, frame = the current j-invariant; each row is a walk "
                 "from the rim to the floor of its volcano; colour = j / p.",
                 size=12, fill="#b9b9c6"),
        svg_text(left - 40, 84,
                 "Panels are primes; the walk stops when no deeper neighbour exists. "
                 "ELLIPTIC LIFT ONLY — no statement about the crystal.",
                 size=12, fill="#b9b9c6"),
    ]
    for i, (p, ras) in enumerate(panels):
        x0 = left + (i % cols) * (pw + 60)
        y0 = top + (i // cols) * (ph + 78)
        body.append(embed(ras, x0, y0, ras.w, ras.h))
        r = dict(results)[p]
        body.append(svg_text(x0, y0 - 22, f"p = {p}   v2(p-1) = {v2(p - 1)}", size=13,
                             weight="bold"))
        body.append(svg_text(x0, y0 - 7,
                             f"max depth {r['max_depth']}, rims {sorted(set(r['rims']))[:6]}",
                             size=10, fill="#9a9aa8"))
        body.append(svg_text(x0, y0 + ras.h + 16, "step (fold-time) ->", size=10,
                             fill="#b9b9c6"))
    with open(path + ".png", "wb") as fh:
        big = Raster(width, height, bg=(11, 11, 16))
        for i, (p, ras) in enumerate(panels):
            ox = left + (i % cols) * (pw + 60)
            oy = top + (i // cols) * (ph + 78)
            for y in range(ras.h):
                src = ras.buf[y * ras.w * 3:(y + 1) * ras.w * 3]
                off = ((oy + y) * big.w + ox) * 3
                big.buf[off:off + len(src)] = src
        fh.write(big.png())
    with open(path + ".svg", "w") as fh:
        fh.write(svg_document(width, height, "".join(body)))


def render_volcano(p, adj, comp, rim, level, depth, path, title):
    """A volcano map: rim on the inner circle, each level one ring further out."""
    R, PAD = 250, 40
    size = 2 * (R + PAD)
    ras = Raster(size, size, bg=(11, 11, 16))
    cx = cy = R + PAD
    # radial tree layout: the crater shares out the circle, and every node hands its own
    # angular interval to its children, so descending edges never cross.
    depth = max(depth, 0)
    order = sorted(rim)
    span = {}
    for i, u in enumerate(order):
        span[u] = (2 * math.pi * i / len(order), 2 * math.pi * (i + 1) / len(order))
    seen, frontier = set(order), list(order)
    while frontier:
        nxt = []
        for u in frontier:
            kids = [v for v in adj[u]
                    if v in level and level[v] == level[u] + 1 and v not in seen]
            if not kids:
                continue
            lo, hi = span[u]
            for k, v in enumerate(sorted(kids)):
                span[v] = (lo + (hi - lo) * k / len(kids), lo + (hi - lo) * (k + 1) / len(kids))
                seen.add(v)
                nxt.append(v)
        frontier = nxt
    pos = {}
    for u in comp:
        lv = level.get(u, 0)
        rad = 34 + (R - 34) * (lv / max(1, depth))
        lo, hi = span.get(u, (0.0, 2 * math.pi))
        ang = 0.5 * (lo + hi)
        pos[u] = (cx + rad * math.cos(ang), cy + rad * math.sin(ang))
    for u in comp:
        for v in adj[u]:
            if v in pos and u < v:
                line(ras, pos[u][0], pos[u][1], pos[v][0], pos[v][1], (70, 70, 88), 1)
    for u in comp:
        x, y = pos[u]
        c = (255, 209, 102) if u in rim else colour(0.35 + 0.5 * level[u] / max(1, depth))
        ras.fill(int(x) - 3, int(y) - 3, int(x) + 4, int(y) + 4, c)
    body = [
        svg_text(30, 40, title, size=18, weight="bold"),
        svg_text(30, 62,
                 f"rim (yellow, inner circle) length {len(rim)}, depth {depth}, "
                 f"component size {len(comp)}; each ring is one descending step. "
                 "ELLIPTIC LIFT.", size=12, fill="#b9b9c6"),
    ]
    body.append(embed(ras, 30, 80, size, size))
    with open(path + ".png", "wb") as fh:
        fh.write(ras.png())
    with open(path + ".svg", "w") as fh:
        fh.write(svg_document(size + 60, size + 120, "".join(body)))


# ---------------------------------------------------------------------------- run

print("=" * 78)
print("THE CURVE FILM -- 2-isogeny graphs on the ELLIPTIC LIFT")
print("=" * 78)
print("  Every number below is measured on j-invariants over F_p and the 2-isogeny graph")
print("  on them.  Nothing here is a statement about the crystal.  Volcano / rim / floor")
print("  are descriptive own-knowledge names (no scan round has run).")
print()

ok_diag, diag, target = check_phi2()
print("0. SANITY ON Phi_2 (before any measurement)")
print(f"   diagonal identity Phi_2(X,X) = -(X-1728)(X-8000)(X+3375)^2 : "
      f"{'HOLDS' if ok_diag else 'FAILS'}")
if not ok_diag:
    print(f"     computed {diag}")
    print(f"     target   {target}")
for p in (97, 193):
    sq = legendre_table(p)
    g, b = check_velu(p, sq)
    print(f"   Velu cross-check at p={p}: {g} isogenous pairs satisfy Phi_2 = 0, {b} fail")
for p in (97, 193, 769):
    bad = check_models(p)
    print(f"   model round-trip j(E_j) = j at p={p}: {p - len(bad)}/{p} "
          f"{'(all)' if not bad else 'FAILURES ' + str(bad[:5])}")
print()

print("PRE-REGISTERED PREDICTION (written before the sweep was run):")
print("   Volcano depth is governed by the 2-adic valuation of the conductor f in")
print("   t^2 - 4p = f^2 d_K, and |t| <= 2 sqrt(p) bounds f, so I expect MAX DEPTH to track")
print("   log2(p)/2 and NOT v_2(p-1); rim lengths are class-group data and I expect them")
print("   not to track v_2(p-1) either.  So my prediction is NO correlation with v_2(p-1)")
print("   once the size of p is accounted for.  The table below is the test.")
print()

results = []
rows = []
for p, kind in PRIMES:
    sq = legendre_table(p)
    adj = build_graph(p)
    sym = all(adj[b].get(a, 0) or a not in adj[b] for a in adj for b in adj[a])
    asym = sum(1 for a in adj for b in adj[a] if a not in adj[b])
    edges = sum(len(v) for v in adj.values())
    ss = supersingular_set(p, sq)
    ss_expect = p // 12 + {1: 0, 5: 1, 7: 1, 11: 2}[p % 12]
    ordinary = [j for j in range(p) if j not in ss]
    comps = components(adj, set(ordinary))
    ss_comps = components(adj, ss)

    rims, depths, sizes = [], [], []
    per_comp = []
    cycles = []
    for comp in comps:
        rim, depth, level, cyc = core_and_depth(adj, comp)
        rims.append(len(rim))
        cycles.append(cyc)
        depths.append(depth)
        sizes.append(len(comp))
        per_comp.append((comp, rim, depth, level))
    max_depth = max(depths) if depths else 0
    biggest = max(per_comp, key=lambda c: len(c[0])) if per_comp else None

    rng = random.Random(1234 + p)
    walks = []
    for comp, rim, depth, level in sorted(per_comp, key=lambda c: -len(c[0]))[:6]:
        walks += descending_walks(adj, comp, rim, level, rng, nwalks=7)
    walks = walks[:40]

    prof = Counter()
    for comp, rim, depth, level in per_comp:
        for k, c in descent_profile(adj, comp, level, depth).items():
            prof[k] += c

    print("=" * 78)
    print(f"p = {p}  ({kind})   v_2(p-1) = {v2(p - 1)}   p mod 12 = {p % 12}")
    print("=" * 78)
    print(f"  graph: {edges} directed edges (with multiplicity), asymmetric pairs {asym} "
          f"(must be 0)")
    print(f"  j = 0 has {sum(adj[0].values())} roots, j = 1728 has "
          f"{sum(adj[1728 % p].values())} roots (multiplicity quirks flagged)")
    print(f"  supersingular j in F_p: {len(ss)} measured (a_p = 0 by exact point count); "
          f"the total over the closure is {ss_expect} = floor(p/12) + [p mod 12], so the "
          f"F_p-rational count must not exceed it: "
          f"{'ok' if len(ss) <= ss_expect else 'VIOLATED'}; in {len(ss_comps)} component(s)")
    print(f"  ordinary components: {len(comps)}; sizes "
          f"{dict(sorted(Counter(sizes).items()))}")
    print(f"  crater sizes (vertices at maximal height): "
          f"{dict(sorted(Counter(rims).items()))}")
    print(f"  rim CYCLE lengths (2-core; 0 = the component is a tree): "
          f"{dict(sorted(Counter(cycles).items()))}")
    print(f"  depths:      {dict(sorted(Counter(depths).items()))}   MAX DEPTH {max_depth}")
    print(f"  elliptic shell occupancy (j admitting a descending chain of length >= k): "
          f"{dict(sorted(prof.items()))}")
    print(f"  film: {len(walks)} descending walks, termination depths "
          f"{dict(sorted(Counter(len(w) - 1 for w in walks).items()))}")

    results.append((p, {"walks": walks, "max_depth": max_depth, "rims": rims}))
    rows.append({
        "p": p, "kind": kind, "v2": v2(p - 1), "ss": len(ss), "comps": len(comps),
        "max_depth": max_depth, "mean_depth": sum(depths) / len(depths) if depths else 0,
        "max_rim": max(rims) if rims else 0,
        "mean_rim": sum(rims) / len(rims) if rims else 0,
        "max_cycle": max(cycles) if cycles else 0,
        "cyclic_comps": sum(1 for c in cycles if c),
        "rim_hist": dict(sorted(Counter(rims).items())),
        "cycle_hist": dict(sorted(Counter(cycles).items())),
        "biggest": len(biggest[0]) if biggest else 0,
    })
    if biggest and p in (257, 263):
        comp, rim, depth, level = biggest
        render_volcano(p, adj, comp, rim, level, depth,
                       os.path.join(HERE, f"curve_film_volcano_{p}"),
                       f"2-ISOGENY VOLCANO (ELLIPTIC LIFT) — p = {p}, v2(p-1) = {v2(p - 1)}")
    print()

render_waterfall(results, os.path.join(HERE, "curve_film_waterfall"))

with open(os.path.join(HERE, "curve_film_metrics.csv"), "w") as fh:
    fh.write("# elliptic lift: 2-isogeny graph statistics per prime\n")
    fh.write("p,kind,v2_p_minus_1,log2p,supersingular,ordinary_components,max_depth,"
             "mean_depth,max_crater,mean_crater,max_rim_cycle,cyclic_components,"
             "largest_component\n")
    for r in rows:
        fh.write(f"{r['p']},{r['kind'].replace(',', ' ')},{r['v2']},"
                 f"{math.log2(r['p']):.3f},{r['ss']},{r['comps']},{r['max_depth']},"
                 f"{r['mean_depth']:.3f},{r['max_rim']},{r['mean_rim']:.3f},"
                 f"{r['max_cycle']},{r['cyclic_comps']},{r['biggest']}\n")

print("=" * 78)
print("THE PRE-REGISTERED TABLE: depth and rim statistics against v_2(p-1)")
print("=" * 78)
print(f"  {'p':>5} {'type':>22} {'v2(p-1)':>8} {'log2 p':>7} {'maxdep':>7} {'meandep':>8} "
      f"{'maxrim':>7} {'meanrim':>8} {'#comp':>6} {'#ss':>5}")
for r in rows:
    print(f"  {r['p']:>5} {r['kind']:>22} {r['v2']:>8} {math.log2(r['p']):>7.2f} "
          f"{r['max_depth']:>7} {r['mean_depth']:>8.2f} {r['max_rim']:>7} "
          f"{r['mean_rim']:>8.2f} {r['comps']:>6} {r['ss']:>5}")
print()


def pearson(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    num = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
    den = math.sqrt(sum((a - mx) ** 2 for a in xs) * sum((b - my) ** 2 for b in ys))
    return num / den if den else float("nan")


v2s = [r["v2"] for r in rows]
l2p = [math.log2(r["p"]) for r in rows]
for name in ("max_depth", "mean_depth", "max_rim", "mean_rim", "max_cycle"):
    ys = [r[name] for r in rows]
    print(f"  corr({name:>10}, v2(p-1)) = {pearson(v2s, ys):+.3f}      "
          f"corr({name:>10}, log2 p) = {pearson(l2p, ys):+.3f}")
print()
print("  THE CONFOUND, AND THE STRATIFIED TEST.  In the commissioned sweep every control")
print("  has v_2(p-1) = 1, i.e. p = 3 mod 4, so v_2 and p mod 4 move together and the")
print("  correlations above cannot separate them.  Restricting to p = 1 mod 4 (where")
print("  v_2 >= 2 varies on its own) is the test that can:")
sub = [r for r in rows if r["p"] % 4 == 1]
sv2 = [r["v2"] for r in sub]
sl2 = [math.log2(r["p"]) for r in sub]
print(f"    {len(sub)} primes with p = 1 mod 4, v_2 in "
      f"{sorted(set(sv2))}")
for name in ("max_depth", "mean_depth", "max_rim", "max_cycle"):
    ys = [r[name] for r in sub]
    print(f"    corr({name:>10}, v2(p-1) | p=1 mod 4) = {pearson(sv2, ys):+.3f}"
          f"      corr(., log2 p | p=1 mod 4) = {pearson(sl2, ys):+.3f}")
print()
print("  BY VALUATION (max depth / max rim cycle per prime):")
for r in sorted(rows, key=lambda r: (r["v2"], r["p"])):
    print(f"    v2 = {r['v2']}  p = {r['p']:>4} (p mod 4 = {r['p'] % 4})   "
          f"max depth {r['max_depth']}   max rim cycle {r['max_cycle']}   "
          f"max crater {r['max_rim']}")
print()
print("  MATCHED PAIRS (near-equal p, opposite 2-adicity):")
for a, b in ((97, 103), (193, 199), (257, 263)):
    ra = next(r for r in rows if r["p"] == a)
    rb = next(r for r in rows if r["p"] == b)
    print(f"    p={a} (v2={ra['v2']}): max depth {ra['max_depth']}, max rim {ra['max_rim']}, "
          f"craters {ra['rim_hist']}, cycles {ra['cycle_hist']}")
    print(f"    p={b} (v2={rb['v2']}): max depth {rb['max_depth']}, max rim {rb['max_rim']}, "
          f"craters {rb['rim_hist']}, cycles {rb['cycle_hist']}")
print()
print("  No interpretation beyond the table; R178 prices it.")
print("  ELLIPTIC LIFT throughout.")
