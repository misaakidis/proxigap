# Exact census of the dihedral stratum of the rung-3 structured line by a transfer matrix over the Klein-four orbits.
# S subset mu_n, |S| = n/2 - 2 (rung 3, one hole at 0), 0 in S, S = A u R canonical, R = odd number of mirror pairs about c = e' + n/2,
# horizon sum(S) = m' + n/2 mod n  (m' = n/4 - 1, e' = 1).  Orbits {s, s+h, c-s, c-s+h}; per orbit: empty, A1, A2, M1, M2, Full.
import sys, math
from collections import defaultdict
def dihedral_census(n, ep=1):
    h = n // 2; c = (ep + h) % n; mp = n // 4 - 1; pin = (mp + h) % n; size = h - 2
    seen = set(); orbits = []
    for s in range(n):
        if s in seen: continue
        O = [s, (s + h) % n, (c - s) % n, (c - s + h) % n]
        assert len(set(O)) == 4
        seen.update(O); orbits.append(O)
    # state: (points, parity of #mirror pairs, horizon) -> count; the orbit of 0 must contain 0
    st = defaultdict(int); st[(0, 0, 0)] = 1
    for O in orbits:
        s, sh, cs, csh = O
        opts = [((), 0), ((s, sh), 0), ((cs, csh), 0), ((s, cs), 1), ((sh, csh), 1), ((s, sh, cs, csh), 0)]
        if 0 in O: opts = [o for o in opts if 0 in o[0]]
        new = defaultdict(int)
        for (pts, par, hor), v in st.items():
            for piece, m in opts:
                if pts + len(piece) > size: continue
                new[(pts + len(piece), (par + m) % 2, (hor + sum(piece)) % n)] += v
        st = new
    return st[(size, 1, pin)]
def periodic_pinned_census(n, ep=1):
    """(h/2 - 1 pairs) + 2 loose points, 0 in S, pin G_0 = zeta^{m'-e'}: prod of pair squares... G_0 = prod_{pairs}(-s^2)... use direct: E_0 = zeta^{2 sum s_i} (even #pairs) times sign; pin: G_0 = zeta^{m'-e'}"""
    h = n // 2; mp = n // 4 - 1; npairs = h // 2 - 2   # 6 at n=32
    # G(y) = prod (y - s^2) over pair representatives s in Z/h (y = z^2): G_0 = prod(-zeta^{2s}) = (-1)^npairs zeta^{2 sum s}; pin G_0 = zeta^{mp - ep}
    target = (mp - ep - (h if npairs % 2 else 0)) % n   # 2*sum s = target mod n  -> sum s = target/2 mod h
    assert target % 2 == 0; tsum = (target // 2) % h
    # count: choose npairs pair-reps from Z/h with sum = tsum mod h; then 2 loose points from the remaining 2(h - npairs) points, not an antipodal pair, and 0 in S
    st = defaultdict(int); st[(0, 0, 0, False)] = 1     # (pairs chosen, sum mod h, loose chosen, has0)
    for b in range(h):
        new = defaultdict(int)
        for (k, sm, lo, z), v in st.items():
            new[(k, sm, lo, z)] += v                                   # pair {b, b+h} absent, no loose here
            if k < npairs: new[(k + 1, (sm + b) % h, lo, z or b == 0)] += v   # pair present
            for pt in (b, b + h):                                       # one loose point from this pair (not both: would be antipodal)
                if lo < 2: new[(k, sm, lo + 1, z or pt == 0)] += v
        st = new
    return sum(v for (k, sm, lo, z), v in st.items() if k == npairs and sm == tsum and lo == 2 and z)
def periodic_free_census(n):
    h = n // 2; return math.comb(h - 1, h // 2 - 1)   # (h/2) pairs containing the hole's pair
for n in (16, 32, 64, 128, 256, 512):
    d = dihedral_census(n); pp = periodic_pinned_census(n); pf = periodic_free_census(n)
    C1 = math.comb(n // 2 - 1, n // 4 - 2)
    print(f"n={n:4d}: dihedral certs {d:>14d} (log2 {math.log2(d) if d else 0:6.2f}) | pinned periodic {pp:>16d} (log2 {math.log2(pp):6.2f}) | free periodic {pf:>14d} (log2 {math.log2(pf):6.2f}) | C_1 = {C1} (log2 {math.log2(C1):6.2f}) | dihedral/C_1 {d/C1:.3f}")
