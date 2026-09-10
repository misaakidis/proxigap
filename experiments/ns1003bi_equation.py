"""NS1003 §94 — THE ONE EQUATION:  ∏_s (A_s + c B_s) = Σ_S c^{|S|} ∏_{s∈S} B_s ∏_{s∉S} A_s, with a cost c, read three ways —
  c = 2 on the signs (a section flip, one octave: §93's Theorem 1 is the truncation at |S| ≤ 2),
  c = 1+i on the antipodal pairs (a radix-2 tower step, half an octave), and division by the wall factors (the bounces, §91).
Checked exactly for the tower reading, V = [0,h)∖{0,16}, j = h/2−1, ι = ζ^{h/2} = i:
  (a) E_V(X) = (1+iX)(1+iζ^dX) ∏_{s∈[0,h/2)∖{0,d}} [(1 + iζ^{2s}X²) + (1+i)ζ^sX]   (product form, h = 64, 128);
  (b) truncation: e_j(V) − Σ_{|S|≤K} term_S has valuation ≥ (K+1)h/2 (K = 0, 1 at h = 64; K = 0 at 128), far exceeded;
  (c) the k = 0 term is i^{(j+1)/2}(1+ζ^d) e_{j'}(V'), j' = h/4−1, V' the lower fold at conductor h — the lower middle record times 1+ζ^{16};
  (d) the band: v_8 of the band of term_0 is 9 and the band of the tower remainder has v_8 ≥ 10 (13 at h = 64, 11 at 128), so the
      ground's third bits γ(2h) come from (1+ζ^{16})·(lower record) alone — the (rotation 0, rotation 8) slices of the lower record;
  (e) the naive finite state fails: at h = 128 the singles' (r_0, r_1) mod 8 take several values inside classes v mod 16.
Runs in ≈ 1.5 minutes (plus the import of ns1003ba_decimation)."""
import sys, os, time, itertools
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003az_component import delta_exact, val
from ns1003ba_decimation import val8
t0 = time.time(); fails = []
def check(c, m):
    if not c: fails.append(m); print("  FAIL:", m, flush=True)
def unit(h): return [1] + [0] * (h - 1)
def cmul(A, B, h):
    C = [0] * h
    for i, a in enumerate(A):
        if a == 0: continue
        for k, b in enumerate(B):
            if b == 0: continue
            s = i + k
            if s >= h: C[s - h] -= a * b
            else: C[s] += a * b
    return C
def cshift(A, s, h):
    out = [0] * h
    for c, x in enumerate(A):
        cc = c + s; sg = 1
        while cc >= h: cc -= h; sg = -sg
        out[cc] += sg * x
    return out
def poly_mul(P, Q, h):
    R = [[0] * h for _ in range(len(P) + len(Q) - 1)]
    for a, pa in enumerate(P):
        if not any(pa): continue
        for b, qb in enumerate(Q):
            if not any(qb): continue
            R[a + b] = [x + y for x, y in zip(R[a + b], cmul(pa, qb, h))]
    return R
def layers_all(T, h):
    E = [unit(h)]
    for s in T:
        z = cshift(unit(h), s % (2 * h), h); newE = [[0] * h for _ in range(len(E) + 1)]
        for m, c in enumerate(E):
            newE[m] = [x + y for x, y in zip(newE[m], c)]; newE[m + 1] = [x + y for x, y in zip(newE[m + 1], cmul(c, z, h))]
        E = newE
    return E
def band(A, h): return [A[c * h // 4] for c in range(4)]
for h in (64, 128):
    j = h // 2 - 1; d = 16; V = [v for v in range(h) if v not in (0, d)]; G = delta_exact(V, [0] * len(V), h, j)
    I = cshift(unit(h), h // 2, h); opi = [x + y for x, y in zip(unit(h), I)]
    P = poly_mul([unit(h), I], [unit(h), cshift(I, d, h)], h)
    for s in range(h // 2):
        if s in (0, d): continue
        P = poly_mul(P, [unit(h), cmul(opi, cshift(unit(h), s, h), h), cshift(I, 2 * s, h)], h)
    check(P[j] == G, f"product form h={h}"); print(f"(a) h={h}: product form of the tower reading reproduces e_j(V): {P[j] == G}  [{time.time()-t0:.0f}s]", flush=True)
    lower = [s for s in range(h // 2) if s not in (0, d)]; pref = poly_mul([unit(h), I], [unit(h), cshift(I, d, h)], h)
    def term(Sset):
        k = len(Sset); E = layers_all([2 * s for s in lower if s not in Sset], h); Q = [[0] * h for _ in range(2 * len(E) - 1)]
        for m, c in enumerate(E): Q[2 * m] = cmul(c, cshift(unit(h), (h // 2) * m % (2 * h), h), h)
        R = poly_mul(pref, Q, h); coef = R[j - k] if j - k < len(R) else [0] * h
        for _ in range(k): coef = cmul(coef, opi, h)
        return cmul(coef, cshift(unit(h), sum(Sset) % (2 * h), h), h)
    T0 = term(()); jp = h // 4 - 1; El = layers_all([2 * s for s in lower], h)[jp]
    pred = cmul(cmul(cshift(unit(h), (h // 2) * ((j + 1) // 2) % (2 * h), h), [x + y for x, y in zip(unit(h), cshift(unit(h), d, h))], h), El, h)
    check(T0 == pred, f"k=0 term h={h}")
    rem0 = [a - b for a, b in zip(G, T0)]; v0 = val(rem0, h); b0 = val8(band(rem0, h))
    check(v0 >= h // 2 and val8(band(T0, h)) == 9 and b0 >= 10, f"truncation K=0 h={h}")
    print(f"(b,c,d) h={h}: term_0 = i^((j+1)/2)(1+ζ^16) e_j'(V'): True; v(e_j − term_0) = {v0} ≥ h/2 = {h//2}; band: v_8(term_0) = {val8(band(T0, h))}, v_8(remainder) = {b0}  [{time.time()-t0:.0f}s]", flush=True)
    if h == 64:
        acc = list(T0)
        for s in lower: acc = [x + y for x, y in zip(acc, term((s,)))]
        rem1 = [a - b for a, b in zip(G, acc)]; check(val(rem1, h) >= h, "truncation K=1 h=64")
        print(f"   h=64: v(e_j − Σ_(|S|≤1)) = {val(rem1, h)} ≥ h = {h}; band v_8 of that remainder = {val8(band(rem1, h))}  [{time.time()-t0:.0f}s]", flush=True)
h = 128; j = 63; V = [v for v in range(h) if v not in (0, 16)]; m = len(V)
def rs(f): return [sum(f[k] * comb(k, i) for k in range(4)) for i in range(4)]
g = band(delta_exact(V, [0] * m, h, j), h); by = {}
for idx, v in enumerate(V):
    e = [0] * m; e[idx] = 1; c = [(a - b) // 2 for a, b in zip(g, band(delta_exact(V, e, h, j), h))]; r = rs(c); by.setdefault(v % 16, set()).add((r[0] % 8, r[1] % 8))
nonconst = sum(1 for s in by.values() if len(s) > 1); check(nonconst > 0, "mod-16 state")
print(f"(e) h=128: classes v mod 16 on which the singles' (r_0,r_1) mod 8 is NOT constant: {nonconst}/16 — no finite state on residues of the deleted point  [{time.time()-t0:.0f}s]", flush=True)
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
