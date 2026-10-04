# Exhaustive census at the horizon n = 32: for every admissible configuration (n1 = 5: 1792, n1 = 7: 1024), the exact orders e_m of G'' at the
# primitive 2m-th roots of unity, the Newton polygon of G''(1+x) (zeros per rung circle Z_m, near height = segment height - e_m), w0, the near count
# b = w0 - sum phi(2m) e_m, and the reduced folded multiset at every rung (68.4).  Tests: n1 = 5 law w0 = sum_{i<l} 2^{v2(k_i-k_l)} + 20 and
# Z_4 = 4 #(pairs at rung 4) + 8; n1 = 7: the collision law (near roots only at exact-zero rungs) and the dependence of e_m on the reduced multiset.
import sys, os, json, itertools, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from resid import integer_G, x_coeffs, v2, lower_hull
from fractions import Fraction
from collections import defaultdict, Counter
n = 32
def klein(k): return min(k % n, (-k) % n)
def exact_orders(f):          # f: {exp: int}; divide by t^m + 1 for m = n, n/2, ..., 1 and by t - 1; return dict 2m -> e, and e at t = 1
    lo = min(f); P = [0]*(max(f) - lo + 1)
    for e, g in f.items(): P[e - lo] = g
    def divexact(P, D):
        P = list(P); dD = len(D) - 1
        if len(P) <= dD: return None
        q = [0]*(len(P) - dD)
        for e in range(len(P) - dD - 1, -1, -1):
            c = P[e + dD]
            if c % D[-1]: return None
            c //= D[-1]; q[e] = c
            for j, d in enumerate(D): P[e + j] -= c*d
        return q if not any(P) else None
    out = {}; m = n
    while m >= 1:
        D = [1] + [0]*(m - 1) + [1]; e = 0
        while True:
            q = divexact(P, D)
            if q is None: break
            P = q; e += 1
        out[m] = e; m //= 2
    e = 0
    while True:
        q = divexact(P, [-1, 1])
        if q is None: break
        P = q; e += 1
    out['t=1'] = e
    return out
def reduced_multiset(ks, m):   # rung m: fold to the 2m-gon, Klein orbits {+-x, +-x+m}, reduced multiplicity |a - b| per orbit
    cnt = Counter(k % (2*m) for k in ks); seen = set(); out = []
    for x in list(cnt):
        if x in seen: continue
        orb = {x % (2*m), (-x) % (2*m), (x + m) % (2*m), (-x - m) % (2*m)}; seen |= orb
        a = cnt.get(x % (2*m), 0) + (cnt.get((-x) % (2*m), 0) if (-x) % (2*m) != x % (2*m) else 0)
        b = cnt.get((x + m) % (2*m), 0) + (cnt.get((-x - m) % (2*m), 0) if (-x - m) % (2*m) != (x + m) % (2*m) else 0)
        if abs(a - b): out.append(abs(a - b))
    return tuple(sorted(out, reverse=True))
def analyse(ks):
    f = integer_G(ks); c = x_coeffs(f)
    w0 = next(j for j in range(len(c)) if c[j] % 2)
    pts = [(j, v2(c[j])) for j in range(w0 + 1) if c[j] != 0]
    hull = lower_hull(pts)
    segs = {}
    for (j1, v1), (j2, vv) in zip(hull, hull[1:]):
        if v1 > vv:
            segs[str(Fraction(v1 - vv, j2 - j1))] = (j2 - j1, v1 - vv)      # nu(rho) -> (length Z, height)
    ex = exact_orders(f)
    return w0, segs, ex, pts[0]
if __name__ == "__main__":
    n1 = int(sys.argv[1]); out_path = sys.argv[2]
    ks_all = [k for k in range(1, 2*n, 4)]
    confs = [c for c in itertools.combinations(ks_all, n1) if len({klein(k) for k in c}) == n1]
    print(f"n = {n}, n1 = {n1}: {len(confs)} configurations"); sys.stdout.flush()
    rows = []; t0 = time.time()
    for idx, ks in enumerate(confs):
        w0, segs, ex, first = analyse(ks)
        red = {m: reduced_multiset(ks, m) for m in (1, 2, 4, 8, 16, 32)}
        rows.append({'ks': ks, 'w0': w0, 'segs': segs, 'ex': {str(k): v for k, v in ex.items()}, 'red': {str(m): v for m, v in red.items()}, 'first': first})
        if idx % 200 == 0: print(f"  {idx} done, {time.time()-t0:.0f}s"); sys.stdout.flush()
    json.dump(rows, open(out_path, 'w'))
    # ---- summaries
    sum_phi = lambda ex: sum(m*ex[str(m)] for m in (1, 2, 4, 8, 16, 32)) + ex['t=1']
    b_hist = Counter(r['w0'] - sum_phi(r['ex']) for r in rows)
    print("w0 - sum phi(2m) e_m (near count b) histogram:", dict(sorted(b_hist.items())))
    print("w0 histogram:", dict(sorted(Counter(r['w0'] for r in rows).items())))
    if n1 == 5:
        ok = sum(1 for r in rows if r['w0'] == sum(2**v2(abs(a - b)) for a, b in itertools.combinations(r['ks'], 2)) + 20)
        print(f"n1=5 law w0 = sum 2^v2(k_i - k_l) + 20 holds on {ok}/{len(rows)}")
        ok4 = 0
        for r in rows:
            p4 = sum(1 for a, b in itertools.combinations(r['ks'], 2) if v2(abs(a-b)) == 2)
            Z4 = r['segs'].get('1/4', (0, 0))[0]
            ok4 += (Z4 == 4*p4 + 8)
        print(f"n1=5: Z_4 = 4 #(pairs antipodal at rung 4) + 8 holds on {ok4}/{len(rows)}")
    # collision law: near height > 0 only where e_m > 0; table reduced multiset -> (e_m, near height) per rung
    viol = 0; table = defaultdict(Counter)
    for r in rows:
        for m in (2, 4, 8, 16, 32):
            Z, h = r['segs'].get(str(Fraction(1, m)), (0, 0)); e = r['ex'][str(m)]
            near = h - e
            if near > 0 and e == 0: viol += 1
            table[(m, r['red'][str(m)])][(e, near)] += 1
    print(f"collision-law violations (near roots at a rung with e_m = 0): {viol}")
    for (m, red), cnt in sorted(table.items()):
        print(f"  rung {m:2d} reduced multiset {str(red):18s}: (e_m, near height) -> count  {dict(cnt)}")
    # non-dyadic slopes
    nd = Counter(s for r in rows for s in r['segs'] if Fraction(s).numerator != 1)
    print("non-dyadic (sunk) slopes seen:", dict(nd))
