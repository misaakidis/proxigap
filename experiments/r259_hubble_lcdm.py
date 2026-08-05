#!/usr/bin/env python3
"""R259 verification: horizon-as-curvature / Hubble / LCDM-table round.

Three blocks, each with a consistency column against a banked figure:

A. THE delta = 0 LEG (section 1).  (i) R139's banked boundary/volume ratios
   on the 3-regular tree -- |sphere_r| = 3*2^(r-1), |ball_r| = 3*2^r - 2,
   ratios 0.750, 0.600, 0.545, 0.522, ... -> 1/2 -- reproduced exactly.
   (ii) delta = 0 verified directly on the crystal's OWN fold-tower graph at
   v = 4, 5: every geodesic triangle is 0-thin (the tripod property),
   checked exhaustively over all vertex triples.

B. THE 142x ARITHMETIC (sections 2-3), REDISPLAYED AT R240's EXACT FIGURES
   AND UNDER R240's FENCE (the arithmetic shows the naive mapping's death
   and may not be quoted as a model output): tau_step = ln2/H0 = 9.6824 Gyr
   at H0 = 70 km/s/Mpc; 202 x 9.6824 = 1955.8 Gyr vs 13.8 Gyr -- ratio
   141.7; the same quantity "doublings" reads 13.8/9.6824 = 1.425 from H0
   against 202 from the history.

C. THE H-OBJECT (section 2): a(k) = 2^k gives Delta ln a = ln 2 per tick,
   exact and constant -- the banked rate, dimensionless-per-tick, with no
   step duration anywhere in the model.
"""

import math
from itertools import combinations

print("=" * 72)
print("A. THE delta = 0 LEG")
print("=" * 72)
BANKED_RATIOS = [0.750, 0.600, 0.545, 0.522]
ratios = []
for r in range(1, 5):
    sphere = 3 * 2 ** (r - 1)
    ball = 3 * 2 ** r - 2
    ratios.append(sphere / ball)
match = all(abs(a - b) < 5e-4 for a, b in zip(ratios, BANKED_RATIOS))
print(f"3-regular tree boundary/volume: {[f'{x:.3f}' for x in ratios]} "
      f"banked {BANKED_RATIOS}  -> 1/2  MATCH={match}")

def tower_graph(v):
    """fold tower as a graph: vertices (k, x) for level k, x in Z/2^(v-k);
    edge (k, x) -- (k+1, x mod 2^(v-k-1))."""
    verts = [(k, x) for k in range(v + 1) for x in range(2 ** (v - k))]
    idx = {u: i for i, u in enumerate(verts)}
    adj = {i: set() for i in range(len(verts))}
    for (k, x) in verts:
        if k < v:
            a, b = idx[(k, x)], idx[(k + 1, x % (2 ** (v - k - 1)))]
            adj[a].add(b)
            adj[b].add(a)
    return verts, adj

def bfs_dist(adj, src, nv):
    dist = [None] * nv
    dist[src] = 0
    q = [src]
    while q:
        nq = []
        for u in q:
            for w in adj[u]:
                if dist[w] is None:
                    dist[w] = dist[u] + 1
                    nq.append(w)
        q = nq
    return dist

delta_ok = True
for v in (4, 5):
    verts, adj = tower_graph(v)
    nv = len(verts)
    D = [bfs_dist(adj, s, nv) for s in range(nv)]
    # Gromov 4-point condition delta via (x|y)_w products: for a tree delta = 0
    # equivalent check: for all triples, the three geodesics meet at one median
    # (0-thin). Use the Gromov product test on all triples with basepoint 0.
    worst = 0.0
    for (x, y, z) in combinations(range(nv), 3):
        # delta(x,y,z) with basepoint w=0:
        # (x|y) >= min((x|z),(y|z)) - delta
        gp = lambda a, b: 0.5 * (D[0][a] + D[0][b] - D[a][b])
        trip = sorted([gp(x, y), gp(x, z), gp(y, z)])
        worst = max(worst, trip[1] - trip[0])  # hyperbolicity defect
    delta_ok &= (worst == 0.0)
    print(f"fold tower v={v} ({nv} vertices): max 4-point hyperbolicity defect "
          f"= {worst} (delta = 0: {worst == 0.0})")
print(f"A verdict (banked ratios reproduced; delta = 0 on OUR tower, exhaustive): "
      f"{match and delta_ok}")

print()
print("=" * 72)
print("B. THE 142x, AT R240's FIGURES (displayed as the mapping's death only)")
print("=" * 72)
H0 = 70.0  # km/s/Mpc [OK]
Mpc_km = 3.0857e19
Gyr_s = 3.1557e16
invH0_Gyr = (Mpc_km / H0) / Gyr_s
tau = math.log(2) * invH0_Gyr
pred = 202 * tau
ratio = pred / 13.8
doublings = 13.8 / tau
print(f"1/H0 = {invH0_Gyr:.3f} Gyr (banked 13.969); tau = ln2/H0 = {tau:.4f} Gyr "
      f"(banked 9.6824)")
print(f"202 doublings x tau = {pred:.1f} Gyr (banked 1955.8) vs 13.8 -> ratio "
      f"{ratio:.1f} (banked 141.7)")
print(f"doublings from H0 over measured age = {doublings:.3f} (banked 1.425) "
      f"vs 202 from the history")
b_ok = (abs(tau - 9.6824) < 2e-3 and abs(pred - 1955.8) < 0.5
        and abs(ratio - 141.7) < 0.2 and abs(doublings - 1.425) < 1e-3)
print(f"B verdict (R240's four figures reproduced; NOT a model output): {b_ok}")

print()
print("=" * 72)
print("C. THE H-OBJECT")
print("=" * 72)
incs = {math.log(2 ** (k + 1)) - math.log(2 ** k) for k in range(30)}
c_ok = all(abs(x - math.log(2)) < 1e-12 for x in incs)
print(f"a(k) = 2^k: Delta ln a per tick = ln 2 = {math.log(2):.6f}, constant over "
      f"30 ticks: {c_ok} (dimensionless-per-tick; no step duration exists in-model)")

print()
print(f"ALL SECTIONS PASS: {match and delta_ok and b_ok and c_ok}")
