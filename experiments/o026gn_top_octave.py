"""o026gn -- the top-octave table: exterior jets of rung-scale clusters (discussion note, section 47).

A rung-scale cluster is a set P of points of one 16-gon x*mu_16 with no antipodal pair (at most one point from each of the 8 antipodal pairs).
In Hasse rows at x its exterior jet is wedge_{e in P} (1 + sum_m w_e^m f_m), w_e = zeta_16^e - 1; the coefficient of f_{m_1} ^ ... ^ f_{m_j} is
x^(sum m) * sum_{S subset P, |S| = j} det[w_s^{m_i}], an element of Z[zeta_16].  So its valuation at level n is (n/8) v16(.), independent of x and n.

Claims.
  (1) [P] Level-free: the cost of a rung-scale cluster in degree j is (n/8) times the least v16 over its Lambda^j coefficients.
  (3) [P] Finiteness: for |P| <= 9 the vectors (w_s^m)_{m <= 8} are independent (Vandermonde in distinct w_s), so the wedges over different
      j-subsets are independent and their sum is nonzero: every cost is finite.
  (2) [T] The table: 69 classes up to rotation (mu_16) and Galois ((Z/16)^*), Hasse orders m <= 8, degrees j <= 5; the least v16 per degree is the profile
      asserted below (grouped by |P|).  It contains the earlier laws: a point costs 0, pairs at e = 1, 2, 4 cost 1, 2, 4 (n/8, n/4, n/2: the swap law,
      ending in the couple's half-carry), odd crowds cost 0 in Lambda^1 (the parity law).
Runtime: about 5 seconds.
"""
import itertools
from math import comb

M = 8                                   # Hasse orders 0..M
def zmul(a, b):
    r = [0] * 16
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y: r[i + j] += x * y
    return tuple(r[i] - r[i + 8] for i in range(8))
def zadd(a, b): return tuple(x + y for x, y in zip(a, b))
def zpow_e(e):
    e %= 16; v = [0] * 8
    if e < 8: v[e] = 1
    else: v[e - 8] = -1
    return tuple(v)
ONE = zpow_e(0); ZERO = (0,) * 8
def v2(x): return 10**9 if x == 0 else (x & -x).bit_length() - 1
def v16(vec):
    wc = [sum(vec[r] * comb(r, k) for r in range(k, 8)) for k in range(8)]
    vals = [8 * v2(c) + k for k, c in enumerate(wc) if c != 0]
    return min(vals) if vals else None
def jet(P):
    E = {(): ONE}
    for e in P:
        w = zadd(zpow_e(e), tuple(-x for x in ONE))
        powers = [ONE]
        for _ in range(M): powers.append(zmul(powers[-1], w))
        newE = dict(E)
        for basis, cf in E.items():
            if len(basis) >= 5: continue
            for m in range(M + 1):
                if m in basis: continue
                pos = sum(1 for b in basis if b > m)      # sign of moving f_m to its sorted place (appended on the right)
                key = tuple(sorted(basis + (m,)))
                val = zmul(cf, powers[m])
                if pos % 2: val = tuple(-x for x in val)
                newE[key] = zadd(newE.get(key, ZERO), val)
        E = newE
    return E


PROFILES = {
    1: {(0,)},
    2: {(1, 1), (2, 2), (4, 4)},
    3: {(0, 4, 4), (0, 6, 6), (0, 8, 8)},
    4: {(1, 1, 11, 11), (2, 2, 10, 10), (3, 3, 8, 8), (5, 5, 12, 12), (6, 6, 16, 16)},
    5: {(0, 4, 4, 16, 16), (0, 6, 6, 18, 18), (0, 9, 10, 19, 20), (0, 10, 10, 20, 20)},
    6: {(1, 1, 12, 12, 25), (2, 2, 12, 12, 24), (4, 4, 14, 14, 26), (4, 4, 14, 14, 28)},
    7: {(0, 8, 8, 20, 20)},
    8: {(7, 7, 16, 16, 29), (7, 7, 16, 16, 31)},
}

if __name__ == "__main__":
    seen, classes = set(), []
    for choice in itertools.product((None, 0, 8), repeat=8):
        P = tuple(sorted(p + c for p, c in zip(range(8), choice) if c is not None))
        if not P:
            continue
        canon = min(tuple(sorted(((c * e + s) % 16) for e in P)) for c in (1, 3, 5, 7, 9, 11, 13, 15) for s in range(16))
        if canon not in seen:
            seen.add(canon)
            classes.append(canon)
    assert len(classes) == 69
    found = {k: set() for k in PROFILES}
    rows = []
    for P in classes:
        E = jet(P)
        prof, att = [], []
        for j in range(1, min(5, len(P)) + 1):
            vals = [(v16(cf), b) for b, cf in E.items() if len(b) == j and v16(cf) is not None]
            vmin = min(v for v, b in vals)
            prof.append(vmin)
            att.append(sorted(b for v, b in vals if v == vmin))
        found[len(P)].add(tuple(prof))
        rows.append((P, prof, att))
    assert found == PROFILES, found
    for k in sorted(PROFILES):
        print("|P| = %d: cost profiles (v16 per degree j = 1..) %s" % (k, sorted(PROFILES[k])))
    print("attaining Hasse orders J per class and degree (input to the sum rule):")
    for P, prof, att in sorted(rows, key=lambda r: (len(r[0]), r[0])):
        print("  P = %s: %s" % (P, "; ".join("j=%d v16=%d J=%s" % (j + 1, prof[j], att[j]) for j in range(len(prof)))))
    print("all claims pass (69 classes)")
