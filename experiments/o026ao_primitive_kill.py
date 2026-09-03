"""O026ao -- THE PRIMITIVE / LIFTED DICHOTOMY AT THE FIRST ODD RUNG, and the digit at which the section carry system dies.

At v = 2^J the odd part of the first odd rung is fibres over a unit set R c Z/v.  Call R PRIMITIVE if it is not contained in a
coset of 2Z/v (otherwise R = 2R' + c is the Frobenius image of a configuration at v/2).  For |R| = 3:
   v = 8: the 192 (R, section) configurations surviving two rungs (§43) are EXACTLY the lifted R = {0,2,4}, {0,2,6}, {0,4,6}
          (all 64 sections each); every primitive R dies at two rungs, and it dies EARLY: for 768 of the 1152 primitive
          configurations the fold equation F(z) c1bar = c3bar has no solution z at all, and for the other 384 the linear carry
          system sigma3(qbar) + qbar(F(z) + c2bar) = const is inconsistent already modulo w^2, for every z.
   v = 4: all 192 (R, section) configurations are primitive and the carry system is inconsistent modulo w^6 for every z.
So the two-rung kill of a primitive R is decided within six digits -- the born-bound window -- and lifted R die one rung later
(§44), exactly as lifts double depth.  This is the inductive shape of a proof of the antipodal law: two-rung kill for primitive
R (a finite, mod-w^6 statement), Frobenius descent for the rest.
Run: python3 experiments/o026ao_primitive_kill.py [8]   (v = 4 in a second; v = 8 about 7 minutes)"""
import sys, os, itertools, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026ai_kernel_census import pmul, sig, dig, wpow
from o026_radial_escape import lead_basis, reduce_t
from collections import Counter
def ek(S, k, n):
    r = 0
    for c in itertools.combinations(S, k): r ^= 1 << (sum(c) % n)
    return r
def comps(u, n): return (u & ((1 << n) - 1)) ^ (u >> n), u >> n
def frob_up(f, n):
    r = 0
    for t in range(n):
        if f >> t & 1: r ^= 1 << (2 * t)
    return r
def digs(u, n, top): return sum(b << k for k, b in enumerate(dig(u, n)[:top]))
def kill_digit(v, R, eps):
    """None if some z makes the section carry system solvable; 0 if the fold equation has no z; else the least D (max over z)
    such that the carry system is inconsistent modulo w^D."""
    n = 2 * v; h = 4 * v; A2 = sorted(set(R) | {r + v for r in R}); C = [u + (n if eps >> i & 1 else 0) for i, u in enumerate(A2)]
    c1, c2, c3 = ek(C, 1, h), ek(C, 2, h), ek(C, 3, h); c1b, c2b, c3b = comps(c1, n)[0], comps(c2, n)[0], comps(c3, n)[0]
    W = [wpow(k, n) for k in range(n)]; zl = []
    def ext(z, K):
        if K == n: zl.append(z); return
        for b in (0, 1):
            g = z ^ (W[K] if b else 0)
            if any(dig(pmul(sig(g, 2, n), c1b, n) ^ c3b, n)[:min(n, 2 * K + 2)]): continue
            ext(g, K + 1)
    ext(0, 0); worst = 0
    for z in zl:
        kappa = sig(z, 2, n) ^ c2b; const = c3b ^ comps(pmul(c1, frob_up(z, n), h), n)[1] ^ comps(c3, n)[1]
        cols = [sig(1 << t, 3, n) ^ pmul(1 << t, kappa, n) for t in range(n)]
        D = None
        for Dtry in range(1, n + 1):
            if reduce_t(digs(const, n, Dtry), lead_basis([digs(u, n, Dtry) for u in cols])) is not None: D = Dtry; break
        if D is None: return None
        worst = max(worst, D)
    return worst
vs = [int(a) for a in sys.argv[1:]] or [4]
for v in vs:
    t0 = time.time(); prof = Counter()
    for R in itertools.combinations(range(v), 3):
        if R[0] != 0: continue
        prim = not all(r % 2 == R[0] % 2 for r in R)
        for eps in range(64):
            D = kill_digit(v, list(R), eps)
            prof[('primitive' if prim else 'lifted', 'solvable' if D is None else ('no z' if D == 0 else f'inconsistent mod w^{D}'))] += 1
    print(f"v={v}, |R|=3 (R up to translation x 64 sections): {dict(sorted(prof.items()))}   {time.time()-t0:.0f}s")
    assert not any(k[0] == 'primitive' and k[1] == 'solvable' for k in prof)
    assert all(int(k[1].split('^')[1]) <= 6 for k in prof if k[1].startswith('inconsistent'))
    if v == 8: assert prof[('lifted', 'solvable')] == 192
print("all assertions passed")
