"""O026x -- CASE (i) WITH A PAIR: the pair-hosts of Z/32 are exactly the lifts of the 16 base hosts of Z/16, and the born bound
lifts with them  [M + P].

A pair-host is X subset Z/n, |X| = 0 mod 4, with e2(X) in {0, 1} (mod 2; 1 = the all-ones = w'^{n-1}) and e3(X) = eta^c x for an even c.
Then S = 2X u (2{p,q}+1), p + q = c - 1, is a phase member of Z/2n (O026 §20: case (i) with Y a pair), and over Z[eta] (O026 §26):
   OO+ = y e2(X) exactly,  EE+ = x3(x) + x (e2(X) + eta^c),  so  o_0 = [e2(X) = 1],  e_0 = [(x3(x) + eta^c x)/2]_0  (alpha >= 2),
   and d* = 0  <=>  e_0 != o_0.
SEARCH (exhaustive, via the tower: e2(X)_odd = x'x'' must be 0 or 1''): Z/16 has 16 pair-hosts (|X| = 12, alpha = 4, e2 = 0: a class
mod 2 plus four odd points), Z/32 has 32, all of the form 2X0 or 2X0+1 with X0 a base host.  Members with the host as the even half:
128 at h = 32, 512 at h = 64 (the mirror shape doubles them), all with d* = 0.
LIFTING LAW [P]: F: eta -> eta^2 is a ring endomorphism of Z[eta] commuting with sigma3 and with F(g) = g mod pi, so for X = 2X0, c = 2c0
(and X = 2X0+1, c = 2c0+2, a translate):
   e_0(X, c) = e_0(X0, c0) and o_0(X, c) = o_0(X0, c0).  Hence d* = 0 on every iterated lift of a base host with d* = 0.
So case (i) with a pair is proved at every conductor IF every pair-host is a lift of a base host (measured at n = 16, 32; open beyond).
Run: python3 experiments/o026x_pair_hosts.py   (~1 min)"""
import sys, os, itertools, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026b_spine_defect import ek, depth, superset_zeta
from o026_radial_escape import dstar
from o026u_sign_operator import pincer
from collections import Counter
T0 = time.time()
def b2i(v): return sum(b << i for i, b in enumerate(v))
def bits(u, n): return superset_zeta([p & 1 for p in u], n)
def hosts_of(n):
    """all pair-hosts of Z/n, by the tower search on the halves in Z/(n/2)"""
    N = n // 2; ONE = 1 << (N - 1); mask = (1 << N) - 1
    E1 = {m: b2i(superset_zeta(ek([j for j in range(N) if m >> j & 1], 1, N), N)) for m in range(1, 1 << N)}
    def vv(x): return N if x == 0 else (x & -x).bit_length() - 1
    byv = {}
    for m, x in E1.items(): byv.setdefault(vv(x), []).append(m)
    def wmul(a, b):
        r = 0
        while b:
            i = (b & -b).bit_length() - 1; r ^= (a << i) & mask; b &= b - 1
        return r
    cands = [(m, 0) for m in range(1, 1 << N)] + [(0, m) for m in range(1, 1 << N)]
    for k in range(1, N):
        for m1 in byv.get(k, []):
            for k2 in range(N - k, N + 1):
                for m2 in byv.get(k2, []):
                    if wmul(E1[m1], E1[m2]) in (0, ONE): cands.append((m1, m2))
    out = []
    for m1, m2 in cands:
        X = sorted([2 * a for a in range(N) if m1 >> a & 1] + [2 * b + 1 for b in range(N) if m2 >> b & 1])
        if len(X) % 4 or len(X) < 4: continue
        z = bits(ek(X, 2, n), n)
        if any(z[:n - 1]): continue
        e3 = ek(X, 3, n); x = ek(X, 1, n)
        for c in range(0, n, 2):
            if e3 == [x[(i - c) % n] for i in range(n)]: out.append((tuple(X), c, z[n - 1]))
    return out
H16 = hosts_of(16); H32 = hosts_of(32)
print(f"pair-hosts: {len(H16)} in Z/16, {len(H32)} in Z/32  [{time.time()-T0:.0f}s]")
assert len(H16) == 16 and len(H32) == 32
base = {X for X, c, o in H16}
for X, c, o in H16:
    assert len(X) == 12 and depth(ek(list(X), 1, 16), 16) == 4 and o == 0
    ev = [x for x in X if x % 2 == 0]; od = [x for x in X if x % 2]
    assert (len(ev), len(od)) in ((8, 4), (4, 8))                                   # a class mod 2 plus four points of the other parity
lifted = 0
for X, c, o in H32:
    assert len(X) == 12 and o == 0
    if all(x % 2 == 0 for x in X): X0 = tuple(x // 2 for x in X); c0 = c // 2                 # 2X0:   c = 2c0
    elif all(x % 2 for x in X): X0 = tuple(x // 2 for x in X); c0 = (c - 2) // 2              # 2X0+1: c = 2c0 + 2
    else: raise AssertionError("a pair-host of Z/32 that is not a lift")
    assert X0 in base and (X0, c0 % 16, 0) in H16; lifted += 1
print(f"every pair-host of Z/32 is a lift of a base host with c = 2c0: {lifted}/32")
# the members, their digits, and d*
tot = Counter()
for n, H in ((16, H16), (32, H32)):
    h = 2 * n
    for X, c, o0 in H:
        A = [(s, 0) for s in X]
        for p in range(n):
            q = (c - 1 - p) % n
            if q <= p: continue
            B = [(p, 0), (q, 0)]
            EEp, OOp, ap, bp, E2p = pincer(A, B, n)
            e = bits([v // 2 for v in EEp], n); o = bits([v // 2 for v in OOp], n)
            assert e[0] == 1 and o[0] == 0 == o0
            S = sorted([2 * a for a in X] + [2 * p + 1, 2 * q + 1])
            d = dstar(S, h)[0]; assert d == 0; tot[h] += 1
print(f"members with e_0 = 1, o_0 = 0, d* = 0: {dict(tot)}  [{time.time()-T0:.0f}s]")
assert tot == Counter({32: 128, 64: 512})              # host-even shape; the mirror shape (host odd) doubles these: 256 at h = 32
print("all assertions passed")
