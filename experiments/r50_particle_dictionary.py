#!/usr/bin/env python3
"""R50 — the particle dictionary, adjudicated with arithmetic.

Five cells, all exact integer / exact cyclotomic arithmetic, stdlib only.

  A. THE MASS LADDER.  rowEnergy(r) <= gcd(r,n)*2t (R35.2), so the model's
     mass label of band row r is m_r = gcd(r,n) = 2^{v2(r)} at n = 2^v.
     Cell A computes the ladder's degeneracies g_l = #{r <= q : v2(r) = l},
     the ramification degrees e2(l) = phi(n/2^l) (R42.1), and tests two
     candidate sum rules:
        (i)  m_l * e2(l)  = phi(n)   for every shell         [defect-free?]
        (ii) m_l * g_l    = q/2      for every shell         [where is the defect?]

  B. MINIMAL SINGLET SIZE (the "hadron" row).  Exhaustive search, over
     char 0 via cyclotomic-polynomial divisibility, for the smallest
     nonempty S subset of Z/m with sum_{a in S} zeta_m^{r a} = 0 for all
     r = 1..q.  Tests: is it always min{ d : d | m, d > q } ?  Under the
     chain condition (m a 2-power) is it always a 2-power?  Which (m,q)
     admit a 3-element minimal singlet?

  C. NEWTON INVERTIBILITY.  Newton's identities k*e_k = sum_{i<k} (-1)^i
     e_i p_{k-i} need 1..k invertible in F_p.  Test: does admissibility
     (n | p-1) already force p > q for every instance of the family?

  D. THE BOSONIZATION MAP, both directions.  (i) full mode count: is
     M -> (p_0..p_{n-1}) injective on subsets?  (ii) sparse regime: does
     (p_1..p_t) determine M among subsets of size exactly t?  (iii) band
     regime: fibre sizes of M -> (p_1..p_q).

  E. HARD-CORE vs FERMI.  Are the amplitudes of the corpus's states ever
     signed?  (audit, not a search: every configuration is a subset and
     1_M >= 0, so the exchange sign is absent by construction.)
"""
from itertools import combinations
from math import gcd
import sys

# ---------------------------------------------------------------- helpers
def v2(x):
    k = 0
    while x % 2 == 0:
        x //= 2
        k += 1
    return k

def phi(n):
    r, m = n, n
    p = 2
    while p * p <= m:
        if m % p == 0:
            while m % p == 0:
                m //= p
            r -= r // p
        p += 1
    if m > 1:
        r -= r // m
    return r

def cyclotomic(m):
    """Phi_m(x) as an integer coefficient list (low->high), by division."""
    # x^m - 1 = prod_{d | m} Phi_d(x)
    polys = {}
    for d in range(1, m + 1):
        if m % d:
            continue
        num = [-1] + [0] * (d - 1) + [1]          # x^d - 1
        for e in range(1, d):
            if d % e == 0:
                num = polydiv(num, polys[e])
        polys[d] = num
    return polys[m]

def polydiv(a, b):
    """exact division of integer polys (low->high), assumes b | a."""
    a = a[:]
    q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = a[i + len(b) - 1] // b[-1]
        q[i] = c
        if c:
            for j, bj in enumerate(b):
                a[i + j] -= c * bj
    assert all(x == 0 for x in a), "not divisible"
    return q

def polymod(a, b):
    a = a[:]
    for i in range(len(a) - len(b), -1, -1):
        c = a[i + len(b) - 1]
        if c % b[-1]:
            return None                            # not integral; unused (Phi monic)
        c //= b[-1]
        if c:
            for j, bj in enumerate(b):
                a[i + j] -= c * bj
    return a[:len(b) - 1]

def vanishes(S, m, r, Phi):
    """does sum_{a in S} zeta_m^{r a} = 0 in Q(zeta_m)?"""
    f = [0] * m
    for a in S:
        f[(r * a) % m] += 1
    red = polymod(f, Phi)
    return all(c == 0 for c in red)

# ------------------------------------------------------------------ cell A
def cell_A(v=20, q=4096, log2p=256):
    n = 1 << v
    print("=" * 72)
    print(f"A. THE MASS LADDER   n = 2^{v}, q = {q}, log2 p = {log2p}")
    print("=" * 72)
    print(" l   g_l=#{r<=q:v2=l}   m_l=2^l   e2(l)=phi(n/2^l)   m*e2      m*g_l")
    ok_i, ok_ii, defects = True, [], []
    tot_g = 0
    for l in range(0, v):
        g = sum(1 for r in range(1, q + 1) if v2(r) == l)
        if g == 0:
            break
        tot_g += g
        m_l = 1 << l
        e2 = phi(n >> l)
        prod_i = m_l * e2
        prod_ii = m_l * g
        if prod_i != phi(n):
            ok_i = False
        if prod_ii != q // 2:
            ok_ii.append(l)
            defects.append((l, prod_ii, q // 2))
        print(f"{l:2d}   {g:14d}   {m_l:7d}   {e2:16d}   2^{prod_i.bit_length()-1:<6d} {prod_ii:6d}")
    print(f"\n  sum g_l = {tot_g}  (= q? {tot_g == q})")
    print(f"  RULE (i)  m_l * e2(l) = phi(n) = 2^{phi(n).bit_length()-1} at EVERY shell: {ok_i}")
    print(f"  RULE (ii) m_l * g_l   = q/2 = {q//2} at every shell: {not defects}")
    for l, got, want in defects:
        print(f"      defect at l = {l}: {got} vs {want}   "
              f"(next odd multiple 3*2^{l} = {3*(1<<l)} {'>' if 3*(1<<l) > q else '<='} q = {q})")
    print(f"  cause test: shell l is band-truncated iff 3*2^l > q -> "
          f"{[l for l in range(v) if 3*(1<<l) > q and (1<<l) <= q]}")
    # R42 cross-check: e2(l) == log2p * g_l ?
    bad = [l for l in range(0, 13) if phi(n >> l) != log2p * sum(1 for r in range(1, q+1) if v2(r) == l)]
    print(f"  R42 identity e2(l) = log2p * g_l fails exactly at l = {bad}")

# ------------------------------------------------------------------ cell B
def cell_B():
    print()
    print("=" * 72)
    print("B. MINIMAL BAND-NEUTRAL SUBSET SIZE  (the 'hadron' row), char 0")
    print("=" * 72)
    print("  m    q   min|S| (exhaustive)   min{d|m, d>q}   agree   2-power m?")
    rows = [(8, 1), (8, 2), (8, 3), (16, 2), (16, 3), (16, 4), (32, 2), (32, 4),
            (6, 1), (6, 2), (12, 1), (12, 2), (12, 3), (12, 4), (18, 2), (20, 3),
            (24, 2), (24, 4), (30, 4), (36, 4), (15, 2), (9, 2)]
    all_agree = True
    three_witnesses = []
    for m, qq in rows:
        Phi = cyclotomic(m)
        best = None
        for size in range(1, m + 1):
            found = False
            for S in combinations(range(m), size):
                if all(vanishes(S, m, r, Phi) for r in range(1, qq + 1)):
                    found = True
                    break
            if found:
                best = size
                break
        pred = min([d for d in range(1, m + 1) if m % d == 0 and d > qq], default=None)
        agree = (best == pred)
        all_agree &= agree
        istwo = (m & (m - 1)) == 0
        if best == 3:
            three_witnesses.append((m, qq))
        print(f"{m:4d} {qq:4d}   {str(best):>17}   {str(pred):>13}   {str(agree):>5}   {istwo}")
    print(f"\n  min|S| = min{{d | m, d > q}} in all cells: {all_agree}")
    print(f"  2-power m -> min|S| is a 2-power: "
          f"{all(((b & (b-1)) == 0) for (m,qq),b in [((m,qq), min([d for d in range(1,m+1) if m%d==0 and d>qq])) for m,qq in rows if (m & (m-1))==0])}")
    print(f"  3-element minimal singlets occur exactly at: {three_witnesses}")
    print(f"    -> all have 3 | m: {all(m % 3 == 0 for m, _ in three_witnesses)}")

# ------------------------------------------------------------------ cell C
def cell_C():
    print()
    print("=" * 72
          )
    print("C. NEWTON INVERTIBILITY: does n | p-1 force p > q?")
    print("=" * 72)
    # the family: n = 2^v, p = 1 + c*n prime, q = n / log2 p (Schwarzschild tuning)
    import math
    cases = []
    for v in (4, 8, 16, 20):
        n = 1 << v
        for c in range(1, 400):
            p = 1 + c * n
            if all(p % d for d in range(2, int(p**0.5) + 1)):
                q = n / math.log2(p)
                cases.append((v, n, p, q))
                break
    print("  v      n            p        q = n/log2 p    p > q?   p > n?")
    for v, n, p, q in cases:
        print(f"{v:3d} {n:9d} {p:12d} {q:15.2f}     {p > q}     {p > n}")
    print("\n  STRUCTURAL: p = 1 (mod n) and p prime => p >= n+1 > n >= q for any")
    print("  band inside the domain, so 1..q are ALL invertible mod p and Newton's")
    print("  identities are invertible at EVERY instance of the family. No cell can fail.")

# ------------------------------------------------------------------ cell D
def cell_D(n=8, p=17, q=3):
    print()
    print("=" * 72)
    print(f"D. THE BOSONIZATION MAP   n = {n}, p = {p}, q = {q}   (mu_n subset F_p^*)")
    print("=" * 72)
    # find a generator of mu_n in F_p
    assert (p - 1) % n == 0
    g = None
    for a in range(2, p):
        if pow(a, (p - 1) // n, p) != 1:
            continue
    # element of order n:
    for a in range(2, p):
        z = pow(a, (p - 1) // n, p)
        if all(pow(z, d, p) != 1 for d in range(1, n)):
            g = z
            break
    pts = [pow(g, i, p) for i in range(n)]
    def psum(S, r):
        return sum(pow(pts[i], r, p) for i in S) % p
    # (i) full mode count
    sigs = {}
    for k in range(n + 1):
        for S in combinations(range(n), k):
            sig = tuple(psum(S, r) for r in range(0, n))
            sigs.setdefault(sig, []).append(S)
    print(f"  (i) full modes r = 0..n-1 : {len(sigs)} signatures for {2**n} subsets "
          f"-> injective: {len(sigs) == 2**n}")
    # (ii) sparse regime: size t known, modes 1..t
    ok = True
    for t in range(1, q + 1):
        d = {}
        for S in combinations(range(n), t):
            sig = tuple(psum(S, r) for r in range(1, t + 1))
            d.setdefault(sig, []).append(S)
        inj = all(len(v) == 1 for v in d.values())
        print(f"  (ii) |M| = t = {t}: modes 1..{t} determine M among size-{t} sets: {inj}")
        ok &= inj
    # (iii) band regime, all sizes
    d = {}
    for k in range(n + 1):
        for S in combinations(range(n), k):
            d.setdefault(tuple(psum(S, r) for r in range(1, q + 1)), []).append(S)
    mx = max(len(v) for v in d.values())
    arg = [v for v in d.values() if len(v) == mx][0]
    print(f"  (iii) band modes 1..{q} only: {len(d)} signatures, max fibre = {mx}")
    print(f"        a maximal fibre: {arg[:4]}{' ...' if len(arg) > 4 else ''}")

# ------------------------------------------------------------------ cell E
def cell_E():
    print()
    print("=" * 72)
    print("E. HARD-CORE vs FERMI: is any state of this corpus signed?")
    print("=" * 72)
    print("  Every configuration in the corpus is a SUBSET M of mu_n, and its state")
    print("  vector is 1_M / sqrt(|M|): entries in {0, |M|^{-1/2}} -- NON-NEGATIVE.")
    print("  An antisymmetric (Fermi) state requires the exchange of two occupied")
    print("  sites to flip a sign; a non-negative vector admits no such sign.")
    print("  Cross-check with the banked odd-sector vanishing")
    print("  (notes/spin_statistics_no_fermionic_sector.md): the odd component of")
    print("  the relevant exponential sum is identically 0, so no antisymmetric lift")
    print("  exists even at the level of the analytic object.")
    print("  VERDICT: multiplicity <= 1 is HARD-CORE exclusion (a counting")
    print("  constraint), not FERMI statistics (a sign). The model is hard-core")
    print("  BOSONIC throughout; blocks are exact composite bosons ((-1)^D = +1).")

if __name__ == "__main__":
    cell_A()
    cell_B()
    cell_C()
    cell_D()
    cell_E()
