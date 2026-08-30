#!/usr/bin/env python3
r"""V009 -- t >= 3: what survives, what breaks, and what the fibre really is.

V008 closed t = 2 because B(y) = e1 + e3 y is LINEAR: one linear condition
determines B projectively, so B vanishes at the single fixed point
y* = g_{i-1}/g_i and the norm identity collapses to A(y*)^2 = V_Ubar(y*).
At carry grade t the shapes are
        A(y) = 1 + d_2 y + ... + d_{2t} y^t        (degree t,   t+1 coeffs)
        B(y) = d_1 + d_3 y + ... + d_{2t-1} y^{t-1} (degree t-1, t   coeffs)
so the single condition  [y^i](G B) = 0  cuts B down to a (t-1)-dimensional
space.  At t = 2 that is 1-dimensional -- projectively a point, hence a fixed
root.  AT t >= 3 IT IS NOT, and the t = 2 argument stops.  Three things survive.

 (S1) THE GALOIS INVOLUTION.  U -> -U (flip every unpaired point to its
      antipode) sends v_k -> -v_k, hence e_odd -> -e_odd and e_even -> e_even,
      i.e. (A, B) -> (A, -B).  In F[y][sqrt y] = F[z] with z = sqrt y that is
      exactly z -> -z, the nontrivial element of the Galois group -- and it
      fixes the norm.  The CONDITION is linear in B so it is preserved, and the
      CERTIFICATE depends only on A so it is INVARIANT.  Hence
              the fibre is even, and >= 2, at EVERY t.
      At t = 2 the measured fibre was exactly 2: it IS this involution.

 (S2) PARITY DUALITY ON THE SIGN WORD.  Writing U = { eps_k sigma_k } with
      sigma_k a fixed square root of s_k in Ubar and eps in {+-1}^{2t}, B is an
      ODD multilinear form in eps and A an EVEN one.  So the condition is an odd
      Boolean-Fourier polynomial set to zero and the certificate an even one --
      V007's complementary parity, now on the hypercube.  This is the S lane's
      own setting (SAFETY.md: support plus SIGN WORD; S002's affine sign system).

 (S3) THE REPLACEMENT FOR y*.  At EVERY t, at every root r of B,
              A(r)^2 = V_Ubar(r) ,
      because the norm identity A^2 - y B^2 = V_Ubar evaluated at r kills the B
      term.  B has t-1 roots, so A (degree t, with A(0) = 1 forced) is pinned at
      t points up to t-1 sign choices, leaving a one-parameter family.  At t = 2
      there is exactly one root and it is FIXED by G; at t >= 3 the roots move
      with U, which is precisely why the closed form does not extend.

This script proves nothing new by itself -- it verifies (S1) and (S3) exactly and
MEASURES the one number the symbolic argument cannot supply: the fibre at
t = 3 and t = 4.
"""
import itertools
import math
import random
import sys
from collections import Counter, defaultdict

random.seed(20260830)


def bigprime(n, f):
    c = f + (-f) % n + 1
    while True:
        if c > 2 and all(c % d for d in range(2, int(c ** .5) + 1)):
            return c
        c += n


def setup(p, n):
    w = next(a for a in range(2, p)
             if pow(a, n, p) == 1 and all(pow(a, d, p) != 1 for d in range(1, n)))
    return w, [pow(w, i, p) for i in range(n)]


def esym(vals, p):
    c = [1]
    for v in vals:
        c = [((c[k] if k < len(c) else 0)
              + (v * c[k - 1] if k else 0)) % p for k in range(len(c) + 1)]
    return c


def run(n, m, j, t, sampleP=None, label=""):
    h = n // 2
    i = (j - 1) // 2
    npb = (m - 2 * t) // 2
    if npb < 0 or i > npb or i - (t - 1) < 0:
        print(f"  {label}: parameters inadmissible (npb={npb}, i={i}, t={t})")
        return
    p = bigprime(n, 400 * math.comb(h, max(m // 2, 1)))
    w, pts = setup(p, n)
    cells = list(range(h))
    Ps = list(itertools.combinations(cells, npb))
    if sampleP and len(Ps) > sampleP:
        Ps = random.sample(Ps, sampleP)
        note = f"(P-bar sampled: {sampleP} of {math.comb(h, npb)})"
    else:
        note = f"(all {len(Ps)} P-bar)"
    fib = Counter()
    tot_cond = 0
    flip_bad = root_bad = root_checked = 0
    for Pbar in Ps:
        G = esym([(-pts[(2 * c) % n]) % p for c in Pbar], p)

        def g(k):
            return G[k] if 0 <= k < len(G) else 0
        free = [c for c in cells if c not in Pbar]
        if len(free) < 2 * t:
            continue
        certs = defaultdict(list)
        for quad in itertools.combinations(free, 2 * t):
            for signs in itertools.product((0, 1), repeat=2 * t):
                U = [c + s * h for c, s in zip(quad, signs)]
                v = [pts[u] for u in U]
                e = esym(v, p)
                cond = sum(e[2 * b + 1] * g(i - b) for b in range(t)) % p
                if cond:
                    continue
                tot_cond += 1
                cert = sum(e[2 * a] * g(i + 1 - a) for a in range(t + 1)) % p
                certs[cert].append(tuple(sorted(U)))
                # (S1) the flip
                Uf = tuple(sorted((u + h) % n for u in U))
                vf = [pts[u] for u in Uf]
                ef = esym(vf, p)
                cf = sum(ef[2 * b + 1] * g(i - b) for b in range(t)) % p
                crt = sum(ef[2 * a] * g(i + 1 - a) for a in range(t + 1)) % p
                if cf != 0 or crt != cert:
                    flip_bad += 1
                # (S3) A(r)^2 = V_Ubar(r) at every root r of B
                B = [e[2 * b + 1] for b in range(t)]
                A = [e[2 * a] for a in range(t + 1)]
                for r in range(p if p < 4000 else 0):
                    br = 0
                    for c_ in reversed(B):
                        br = (br * r + c_) % p
                    if br:
                        continue
                    ar = 0
                    for c_ in reversed(A):
                        ar = (ar * r + c_) % p
                    VU = 1
                    for x in v:
                        VU = VU * (1 - x * x % p * r) % p
                    root_checked += 1
                    if ar * ar % p != VU:
                        root_bad += 1
        for cv, lst in certs.items():
            fib[len(lst)] += 1
    print(f"  {label}  n={n} m={m} j={j} i={i} t={t} p={p} {note}")
    print(f"      condition-satisfying carry words: {tot_cond}")
    print(f"      (S1) flip U -> -U preserves condition and certificate: "
          f"{'OK' if not flip_bad else str(flip_bad) + ' FAIL'}")
    print(f"      (S3) A(r)^2 = V_Ubar(r) at roots of B: "
          f"{'OK (' + str(root_checked) + ' roots)' if not root_bad else str(root_bad) + ' FAIL'}"
          f"{'  [root scan skipped: p too large]' if p >= 4000 else ''}")
    print(f"      FIBRE SPECTRUM (certificate value -> #carry words): "
          f"{dict(sorted(fib.items()))}")
    if fib:
        avg = tot_cond / sum(fib.values())
        print(f"      mean fibre = {avg:.3f}   "
              f"{'== 2, the Galois involution and nothing more' if set(fib) == {2} else 'HAS STRUCTURE BEYOND THE FLIP'}")
    print()
    sys.stdout.flush()


print("=" * 78)
print("V009  t >= 3 : the Galois involution, the moving roots, and the fibre")
print("=" * 78)
print()
run(16, 10, 5, 2, label="t=2 control")
run(16, 10, 5, 3, label="t=3      ")
run(32, 10, 5, 3, label="t=3 FULL ")
run(32, 14, 7, 4, sampleP=16, label="t=4      ")

# ---------------------------------------------------------------- resonance
print("=" * 78)
print("V009-B  THE RESONANCE: which paired parts break the fibre-2 rule")
print("=" * 78)
print(r"""  At t = 3, n = 32, |Pbar| = 2 the fibre is 2 on most paired parts and jumps
  on a thin locus.  Sorting the 120 paired parts by the 2-adic valuation of the
  cell difference (CHAIN B3's LOWBIT LAW: v_q(x^c - 1) = 2^{v_2(c)}, so v_2 of
  the difference IS the q-adic depth of the pair):""")
print()
n, m, j, t = 32, 10, 5, 3
h = n // 2
i = (j - 1) // 2
npb = (m - 2 * t) // 2
p = bigprime(n, 400 * math.comb(h, m // 2))
w, pts = setup(p, n)
cells = list(range(h))
byv = defaultdict(Counter)
words = defaultdict(int)
for Pbar in itertools.combinations(cells, npb):
    G = esym([(-pts[(2 * c) % n]) % p for c in Pbar], p)

    def g(k):
        return G[k] if 0 <= k < len(G) else 0
    d = (Pbar[1] - Pbar[0]) % h
    v2 = 0
    dd = d
    while dd % 2 == 0 and dd:
        dd //= 2
        v2 += 1
    free = [c for c in cells if c not in Pbar]
    certs = Counter()
    for quad in itertools.combinations(free, 2 * t):
        for signs in itertools.product((0, 1), repeat=2 * t):
            U = [c + s * h for c, s in zip(quad, signs)]
            v = [pts[u] for u in U]
            e = esym(v, p)
            if sum(e[2 * b + 1] * g(i - b) for b in range(t)) % p:
                continue
            certs[sum(e[2 * a] * g(i + 1 - a) for a in range(t + 1)) % p] += 1
    byv[v2] += Counter(certs.values())
    words[v2] += sum(certs.values())
print(f"  {'v2(c2-c1)':>10} {'#Pbar':>6} {'cond words':>11} {'cert values':>12} "
      f"{'mean fibre':>11} {'fibre spectrum':>26}")
for v2 in sorted(byv):
    npar = sum(1 for P in itertools.combinations(cells, npb)
               if (lambda d: len(bin(d & -d)) - 3)((P[1] - P[0]) % h) == v2)
    tot = sum(k * c for k, c in byv[v2].items())
    nv = sum(byv[v2].values())
    mf = f"{tot / nv:.3f}" if nv else "EMPTY"
    print(f"  {v2:>10} {npar:>6} {tot:>11} {nv:>12} {mf:>11} "
          f"{str(dict(sorted(byv[v2].items()))) if nv else '-- no witnesses --':>26}")
print(f"  {'TOTAL':>10} {sum(1 for _ in itertools.combinations(cells, npb)):>6} "
      f"{sum(k * c for v in byv.values() for k, c in v.items()):>11} "
      f"{sum(sum(v.values()) for v in byv.values()):>12}")
print()
print(r"""  So the fibre is EXACTLY 2 -- the Galois flip and nothing more -- except on
  the paired parts of q-adic depth 2 (v_2 of the cell difference equal to 1),
  where it jumps to 4 and 36.  The concentration at t >= 3 is not generic: it
  is an ARITHMETIC RESONANCE between the paired part and the fold tower, read
  off by B3's lowbit law.""")


# ============================================================================
def sqrts(a, p):
    if a == 0:
        return [0]
    if pow(a, (p - 1) // 2, p) != 1:
        return []
    if p % 4 == 3:
        r = pow(a, (p + 1) // 4, p)
        return [r, p - r]
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    mm, c, tt, r = s, pow(z, q, p), pow(a, q, p), pow(a, (q + 1) // 2, p)
    while tt != 1:
        k, x = 0, tt
        while x != 1:
            x = x * x % p
            k += 1
        b = pow(c, 1 << (mm - k - 1), p)
        mm, c, tt, r = k, b * b % p, tt * b * b % p, r * b % p
    return [r, p - r]


print()
print("=" * 78)
print("V009-C  (S3) VERIFIED WITH EXACT ROOT-FINDING (Tonelli-Shanks), t = 3")
print("=" * 78)
print("    at every root r of B:   A(r)^2 = V_Ubar(r)")
n, m, j, t = 32, 10, 5, 3
h = n // 2
i = (j - 1) // 2
npb = (m - 2 * t) // 2
p = bigprime(n, 400 * math.comb(h, m // 2))
w, pts = setup(p, n)
cells = list(range(h))
ok = bad = 0
for Pbar in itertools.combinations(cells, npb):
    G = esym([(-pts[(2 * c) % n]) % p for c in Pbar], p)

    def g(k):
        return G[k] if 0 <= k < len(G) else 0
    free = [c for c in cells if c not in Pbar]
    for quad in itertools.combinations(free, 2 * t):
        for signs in itertools.product((0, 1), repeat=2 * t):
            U = [c + s * h for c, s in zip(quad, signs)]
            v = [pts[u] for u in U]
            e = esym(v, p)
            if sum(e[2 * b + 1] * g(i - b) for b in range(t)) % p:
                continue
            B = [e[1], e[3], e[5]]          # B is quadratic at t = 3
            if not B[2]:
                continue
            disc = (B[1] * B[1] - 4 * B[2] * B[0]) % p
            for rt in sqrts(disc, p):
                r = (-B[1] + rt) * pow(2 * B[2], p - 2, p) % p
                A = [e[0], e[2], e[4], e[6]]
                ar = 0
                for cc in reversed(A):
                    ar = (ar * r + cc) % p
                VU = 1
                for x in v:
                    VU = VU * (1 - x * x % p * r) % p
                if ar * ar % p == VU:
                    ok += 1
                else:
                    bad += 1
print(f"    roots checked: {ok + bad};  identity holds: {ok};  failures: {bad}"
      f"   {'OK' if not bad else 'FAIL'}")
print()
print(r"""  So (S3) is the general replacement for t = 2's fixed point y*: A is pinned at
  the t-1 roots of B, up to a sign at each, plus A(0) = 1.  At t = 2 there is
  ONE root and G FIXES it (y* = g_{i-1}/g_i), which is why the closed form
  exists there; at t >= 3 the roots move with U and the pinning no longer
  factors through the paired part alone.""")
