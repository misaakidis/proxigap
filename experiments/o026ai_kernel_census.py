"""O026ai -- THE KERNEL CENSUS: every pure-fibre member at conductor h = 2n is an element of K_n = ker(sigma3 - 3) on the
units of R_n (o026ah), and K_n can be enumerated by digit-lifting (c(f + w^k g) = c(f) mod w^k), so the whole pure-fibre
branch -- where every deep member lives -- is enumerable far beyond the census.  For each pbar in K_n with |Pbar| >= 3:
   d*(S) = max_eps v'(gamma(pbar) + F(pbar) eps^ + sigma3(eps^)),   gamma = the W-component of c(base lift of pbar) in R_2n.
Reports |K_n|, the split into subgroup-xor elements x^t (1 + sum_i e1(2^i Z/n)) and cancellation elements, the d* spectrum,
and the born bound (d* <= 5 on every MIXED pure-fibre member; the all-even supports are lifts with doubled depth).
Run: python3 experiments/o026ai_kernel_census.py [n ...]      (n = 16, 32 in ~1 min; n = 64 is h = 128 and takes long)"""
import sys, os, itertools, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026_radial_escape import superset_zeta, lead_basis, reduce_t
from collections import Counter
def pmul(u, v, n):
    r = 0; mask = (1 << n) - 1
    while u:
        i = (u & -u).bit_length() - 1; u ^= 1 << i
        r ^= ((v << i) | (v >> (n - i))) & mask
    return r
def sig(u, k, n):
    r = 0
    while u:
        i = (u & -u).bit_length() - 1; u ^= 1 << i; r ^= 1 << ((k * i) % n)
    return r
def c(f, n): return pmul(pmul(f, f, n), f, n) ^ sig(f, 3, n)
def dig(u, n): return superset_zeta([u >> i & 1 for i in range(n)], n)
def digs(u, n, top): return sum(b << k for k, b in enumerate(dig(u, n)[:top]))
def undig(D, n):
    r = 0; wk = 1
    for k in range(n):
        if D[k]: r ^= wk
        wk = pmul(wk, 0b11, n)
    return r
def wpow(k, n):
    r = 1
    for _ in range(k): r = pmul(r, 0b11, n)
    return r
def kernel(n):
    """all units f of R_n with c(f) = 0, by lifting the w-digits of f one at a time."""
    W = [wpow(k, n) for k in range(n)]
    out = []
    def extend(f, k):          # f has digits < k fixed; c(f) = 0 mod w^k already
        if k == n:
            out.append(f); return
        for b in (0, 1):
            g = f ^ (W[k] if b else 0)
            if dig(c(g, n), n)[k] == 0:      # c(g) = 0 mod w^{k+1}  (digits < k unchanged)
                extend(g, k + 1)
    extend(1, 1)               # units: digit 0 = 1
    return out
def dstar_pure(f, n):
    P = [t for t in range(n) if f >> t & 1]
    base = c(f, 2 * n); gamma = base >> n                             # W-component of c(base lift) in R_2n
    cols = [pmul(sig(f, 2, n), 1 << t, n) ^ sig(1 << t, 3, n) for t in P]
    B = lead_basis([digs(u, n, min(n, 12)) for u in cols]); dd = reduce_t(digs(gamma, n, min(n, 12)), B)
    return min(n, 12) if dd is None else dd
if __name__ == "__main__":
    ns = [int(a) for a in sys.argv[1:]] or [16, 32]
    for n in ns:
        t0 = time.time(); K = kernel(n); m = n.bit_length() - 1
        Hs = [sum(1 << j for j in range(n) if j % (1 << i) == 0) for i in range(m)]
        sub = set()
        for I in range(1 << m):
            g = 1
            for i in range(m):
                if I >> i & 1: g ^= Hs[i]
            for t in range(n): sub.add(pmul(1 << t, g, n))
        assert sub <= set(K) and len(K) == n ** 3 // 16, len(K)
        spec = Counter(); worst = 0
        for f in K:
            P = [t for t in range(n) if f >> t & 1]
            if len(P) < 3: continue
            mixed = any(t % 2 for t in P) and any(t % 2 == 0 for t in P)
            d = dstar_pure(f, n); typ = 'subgroup-xor' if f in sub else 'cancellation'
            spec[(typ, 'mixed' if mixed else 'lift', d)] += 1
            if mixed: worst = max(worst, d)
        assert worst <= 5, worst
        print(f"n={n} (h={2*n}): |K_n| = {len(K)} = {n} rotations x {len(K)//n} (n^3/16 = {n**3//16}); subgroup-xor {len(sub)}, cancellation {len(K)-len(sub)};  {time.time()-t0:.0f}s")
        print(f"   pure-fibre members of size >= 6 at h={2*n}: {sum(spec.values())}; d* spectrum by (type, parity):")
        for k, v in sorted(spec.items()): print("     ", k, v)
        print(f"   BORN BOUND on the whole pure-fibre branch at h={2*n}: max d* over mixed members = {worst}")
    print("all assertions passed")
