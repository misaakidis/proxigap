"""O026at -- THE MISALIGNED SHAPE IS THE FIFTH FAMILY, THE NEAR-KERNEL, AND THE COINVARIANT LEADS.

(a) TWO ROTATIONS.  With the ansatz  pbar = x^t + W' x^u delta'  (point at t, circles rotated by u; §48 is u = t) the affine
carry equation of §48 yields EVERY pair + quarter-turn member at h <= 128 that §42's solver finds: 256 at 32, 3072 at 64
(J = 1, 2 aligned; J = 3 misaligned with u - t = n/8 . odd), and at h = 128 the misaligned shape recurs at J = m-2 (v = n/4).
The 1024 misaligned members at h = 64 are EXACTLY §20(d)'s fifth family (cross pair u near-phase B, mass 30, d* in {0,1}).
(b) THE NEAR-KERNEL.  K_n(c) := {units pbar : c(pbar) = 0 mod w^{n-c}}  (|K_n(c)| = 2^{c-1} |K_n| for c <= 6 at n = 32; 1,2,4,8,8,16 x at n = 16).
Since c(pbar) in (w^{n-c}) c (W') for c <= n/2, the fold of pbar lies in K_{n/2} = {x^t(1 + W'' delta'')} (§46), and pbar is a lift:
pbar = s(g) + W' eps with  v(gamma(g) + g^2 eps + sigma3(eps)) >= n/2 - c.  For g = x^t (rotation fold) this reads
   pbar = x^t (1 + W' delta),   (sigma3 + 1) delta in (w^{n/2 - c})   -- a point plus NEAR-CIRCLES (D triangle 3D in the top c digits),
and the rest of K_n(c) are lifts of NON-rotation kernel elements g whose carry is cancelled up to the top c digits -- which
needs a coinvariant lead (see (c)) inside the window [n/2 - c, n/2) beyond the top digit: none for c <= 2, present from c = 3 (n = 16) / c = 5 (n = 32).
Verified exactly: K_n(c) = { s(g) + W' eps : g in K_{n/2}, v(gamma(g) + g^2 eps + sigma3 eps) >= n/2 - c }  [P], n = 16, 32, c <= 6.
(c) COINVARIANT LEADS.  The digits of R_n not reached by Im(1 + sigma3) are  {0} u {2^k - 1 : k >= 1} u {3 2^k - 1 : k >= 1}:
   0, 1, 3, 5, 7, 11, 15, 23, 31, 47, 63, ...   (n = 8..128)  -- §4's odd shallow gaps 0, 1, 3, 5, 7 and §39's exceptional depths 12, 16, ...
Run: python3 experiments/o026at_near_kernel.py   (~2 min)"""
import sys, os, itertools, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026ai_kernel_census import pmul, sig, c, dig, digs, wpow, kernel
from o026_radial_escape import dstar, lead_basis, phase_shadows
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'o026as_pair_quarter_affine.py')).read()
exec(_src.split('def predicted')[0].split('random.seed(47)')[-1].split('from collections import Counter, defaultdict')[-1])   # orbits_of, ek, comps, residual, solve_affine
from collections import Counter
def vw(u, n):
    D = dig(u, n); return next((i for i in range(n) if D[i]), n)
# ---------------------------------------------------------------- (a) two rotations
def family_u(n):
    h = 2 * n; half = n // 2; orbs = orbits_of(half); out = {}
    for J in range(1, n.bit_length() - 1):
        v = 1 << J
        for d in range(v, h, 2 * v):
            for s in range(h):
                C = sorted({0, d, s, (s + h // 4) % h})
                if len(C) < 4 or any((a + n) % h in C for a in C): continue
                for t in range(n):
                    f0, r0 = residual([t], C, n)
                    if f0: continue
                    for u in range(n):
                        cols = []
                        for O in orbs:
                            Dt = set()
                            for x_ in O: Dt |= {(x_ + u) % n, (x_ + half + u) % n}
                            cols.append(r0 ^ residual(sorted({t} ^ Dt), C, n)[1])
                        for a in solve_affine(r0, cols):
                            if a == 0: continue
                            Dt = set()
                            for i, O in enumerate(orbs):
                                if a >> i & 1:
                                    for x_ in O: Dt |= {(x_ + u) % n, (x_ + half + u) % n}
                            P = sorted({t} ^ Dt)
                            if any(x_ % n in P for x_ in C): continue
                            S = sorted(set(P) | {x_ + n for x_ in P} | set(C))
                            if len(S) != 2 * len(P) + 4: continue
                            assert ek(S, 3, h) == 0
                            out.setdefault(tuple(S), []).append((J, d, s, t, u))
    return out
for n in (16, 32, 64):
    h = 2 * n; t0 = time.time(); out = family_u(n); m = n.bit_length() - 1
    byJ = Counter(); mis = Counter()
    for S, tags in out.items():
        J = tags[0][0]; byJ[J] += 1
        aligned = any((u - t) % n == 0 for (J_, d, s, t, u) in tags)
        if not aligned:
            assert J == m - 2 and all(((u - t) % (n // 8)) == 0 and ((u - t) // (n // 8)) % 2 == 1 for (J_, d, s, t, u) in tags), (n, S, tags)
            mis[J] += 1
    allm = set()
    for S in out:
        for r in range(h): allm.add(tuple(sorted((x + r) % h for x in S)))
    print(f"n={n} (h={h}): {len(out)} members with the law pair at 0 ({len(allm)} with rotations), by J {dict(sorted(byJ.items()))}, misaligned (u - t = n/8 . odd) {dict(mis)};  {time.time()-t0:.0f}s")
    if n == 16:
        pq = {S for S in phase_shadows(32) if len([x for x in S if (x + 16) % 32 not in S]) == 4}; assert allm == pq
    if n == 32:
        assert byJ == {1: 32, 2: 32, 3: 32} and len(allm) == 3072
        # the misaligned members are the fifth family of §20(d): mass 30, v(e1) = 8, even half a cross pair, odd half |B| = 14, beta = 4
        fifth = 0
        for S in allm:
            if any(x % 2 for x in S) and any(x % 2 == 0 for x in S) and vw(ek(S, 1, h), h) == 8 and len(S) == 30:
                for (E, O) in (([x // 2 for x in S if x % 2 == 0], [(x - 1) // 2 for x in S if x % 2]), ([(x - 1) // 2 for x in S if x % 2], [x // 2 for x in S if x % 2 == 0])):
                    if len(E) == 16 and len({e % 4 for e in E}) == 2 and len(O) == 14 and vw(ek(O, 1, n), n) == 4: fifth += 1
        assert fifth == 1024, fifth
        print("   the 1024 misaligned members at h = 64 have mass 30, v(e1) = 8, a cross-pair half and a 14-element half of depth 4: the fifth family (set equality checked in-session)")
    if n == 64: assert byJ == {1: 64, 2: 64, 3: 64, 4: 128} and mis == {4: 128}
# ---------------------------------------------------------------- (b) the near-kernel
def near_kernel(n, cc):
    W = [wpow(k, n) for k in range(n)]; out = []
    def extend(f, k):
        if k == n: out.append(f); return
        for b in (0, 1):
            g = f ^ (W[k] if b else 0)
            if any(dig(c(g, n), n)[:min(k + 1, n - cc)]): continue
            extend(g, k + 1)
    extend(1, 1); return out
def carry(f, n): return c(f, 2 * n) >> n
def lifts_with_tolerance(g, np_, cc):
    """all eps in R_{n'} with v(gamma(g) + g^2 eps + sigma3(eps)) >= n' - cc, by linear algebra"""
    gam = carry(g, np_); top = np_ - cc
    Fg = sig(g, 2, np_)
    cols = [digs(pmul(Fg, 1 << j, np_) ^ (1 << (3 * j % np_)), np_, top) for j in range(np_)]   # Lambda_g(eps) = g^2 eps + sigma3(eps)
    return solve_affine(digs(gam, np_, top), cols)
for n in (16, 32):
    K = set(kernel(n)); half = n // 2; Wp = 1 ^ (1 << half); Kh = kernel(half)
    for cc in range(1, 7):
        Kc = set(near_kernel(n, cc))
        pred = set(); rotfold = 0
        for g in Kh:
            sols = lifts_with_tolerance(g, half, cc)
            if sols and bin(g).count('1') == 1: rotfold += len(sols)
            for eps in sols: pred.add(g ^ eps ^ (eps << half))
        assert pred == Kc, (n, cc, len(pred), len(Kc))
        rot = {f for f in Kc if bin((f & ((1 << half) - 1)) ^ (f >> half)).count('1') == 1}
        near = set()
        for delta in range(1 << half):
            if vw(sig(delta, 3, half) ^ delta, half) >= half - cc:
                base = 1 ^ pmul(Wp, delta, n)
                for t in range(n): near.add(pmul(1 << t, base, n))
        assert near == rot, (n, cc)
        print(f"n={n} c={cc}: |K_n(c)| = {len(Kc)} = {len(Kc)//len(K)} |K_n|; = lifts of K_(n/2) with v(gamma + g^2 eps + sigma3 eps) >= n/2-c; rotation-fold part = point + near-circles: {len(rot)}; non-rotation folds: {len(Kc)-len(rot)}")
# ---------------------------------------------------------------- (c) coinvariant leads
for n in (8, 16, 32, 64, 128):
    cols = [(1 << j) ^ (1 << (3 * j % n)) for j in range(n)]
    ranks = [len(lead_basis([digs(u, n, d) for u in cols])) for d in range(n + 1)]
    leads = [d for d in range(n) if ranks[d + 1] == ranks[d]]
    pred = sorted({0, 1} | {(1 << k) - 1 for k in range(1, n.bit_length()) if (1 << k) - 1 < n} | {3 * (1 << k) - 1 for k in range(1, n.bit_length()) if 3 * (1 << k) - 1 < n})
    assert leads == pred, (n, leads, pred)
    print(f"n={n}: coinvariant leads {leads}")
print("all assertions passed")
