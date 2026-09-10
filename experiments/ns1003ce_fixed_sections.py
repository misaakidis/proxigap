"""NS1003 §117 — TRANSVERSALITY, AND WHAT SYMMETRY DOES AND DOES NOT GIVE.
(a) At the antipodal wall the Galois-fixed sections (flip patterns constant on the 2-adic levels of positions, 2^{k−1} of them) all have a record
    of exactly the ground's valuation (5h/2 − 6 for h ≥ 64; 2h at h = 32), though not the ground itself up to a root of unity (h = 32, 64, 128).
(b) Consequently no Galois-fixed section survives the rung at which the ground's digit is nonzero, and by orbit counting for the 2-group G the
    number of sections surviving that rung and every deeper one is EVEN.  Checked by full enumeration at h = 16 (2^14 sections): the numbers of
    sections with v ≥ 2h, ≥ 5h/2, ≥ 3h are all even.
Runs in ≈ 30 s."""
import sys, os, time, itertools
from math import comb
t0 = time.time(); fails = []
def check(c, m):
    if not c: fails.append(m); print("  FAIL:", m, flush=True)
def layers_packed_all(T, h, jmax):
    FB = h + 8; n = 2 * h; mask = (1 << (FB * n)) - 1; N = [0] * (jmax + 1); N[0] = 1
    for s in T:
        sh = FB * s; sh2 = FB * (n - s)
        for jj in range(min(jmax, len(T)), 0, -1): x = N[jj - 1]; N[jj] += ((x << sh) | (x >> sh2)) & mask
    f = (1 << FB) - 1; return [[((N[t] >> (FB * c)) & f) - ((N[t] >> (FB * (c + h))) & f) for c in range(h)] for t in range(jmax + 1)]
def cshift(A, s, h):
    out = [0] * h
    for c, x in enumerate(A):
        cc = c + s; sg = 1
        while cc >= h: cc -= h; sg = -sg
        while cc < 0: cc += h; sg = -sg
        out[cc] += sg * x
    return out
def val(D, h):
    best = None
    for i in range(h):
        s = sum(D[c] * comb(c, i) for c in range(h))
        if s:
            v = i + h * ((s & -s).bit_length() - 1); best = v if best is None else min(best, v)
    return best if best is not None else float('inf')
def v2(x): return (x & -x).bit_length() - 1
for h in (32, 64, 128):
    k = h.bit_length() - 1; j = h // 2 - 1; d = h // 2; V = [v for v in range(h) if v not in (0, d)]
    G0 = layers_packed_all(V, h, j)[j]; vg = val(G0, h)
    shifts = [cshift(G0, c, h) for c in range(2 * h)]
    vals = set(); same = True
    for flip_set in itertools.product([0, 1], repeat=k - 1):
        T = [s + (h if flip_set[v2(s)] else 0) for s in V]
        R = layers_packed_all(T, h, j)[j]; vals.add(val(R, h))
        if flip_set != (0,) * (k - 1): same = same and (R in shifts or [-x for x in R] in shifts)
    oka = vals == {vg} and (vg == 5 * h // 2 - 6 or h == 32)
    print(f"(a) h={h}: all {2**(k-1)} Galois-fixed sections have valuation {sorted(vals)} = ground {vg}: {oka}; equal to ±ζ^c·ground: {same}  [{time.time()-t0:.0f}s]", flush=True)
    check(oka, f"fixed sections h={h}")
# (b) full enumeration at h = 16: survivor counts at every depth threshold are even
h = 16; j = 7; d = 8; V = [v for v in range(h) if v not in (0, d)]; n = len(V)
counts = {2 * h: 0, 5 * h // 2: 0, 3 * h: 0}; vmax = 0
for mask in range(1 << n):
    T = [V[i] + (h if mask >> i & 1 else 0) for i in range(n)]
    v = val(layers_packed_all(T, h, j)[j], h); vmax = max(vmax, v)
    for thr in counts:
        if v >= thr: counts[thr] += 1
okb = all(c % 2 == 0 for c in counts.values())
print(f"(b) h=16: all 2^14 sections enumerated; survivors with v ≥ 2h, 5h/2, 3h: {counts} — all even: {okb}; deepest section v = {vmax} ({vmax/h:.2f} h)  [{time.time()-t0:.0f}s]", flush=True)
check(okb, "parity h=16")
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
