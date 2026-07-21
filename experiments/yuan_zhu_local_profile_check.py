#!/usr/bin/env python3
"""
Yuan-Zhu (arXiv 2605.07595v2) local-profile / witness-matrix transfer test for mu_n.

Charge: does mu_n satisfy the property P(L) that the LMS25 local-profile theorem
(Lemma 6.3 in Yuan-Zhu) consumes, or does it provably violate it?

Structural claim under test
---------------------------
Fibre members M (E_w(M)=z) are {0,1}^n vectors; a difference u = 1_M - 1_{M'} obeys
    sum_i u_i * alpha_i^j = 0   for j = 1..w        (alpha_i in mu_n)
i.e. u lies in the F_p-kernel C_w of the Vandermonde V = [alpha_i^j]_{j=1..w, i}.
C_w is the [n, n-w] dual-RS (MDS) code. Yuan-Zhu's rank reduction feeds on LOW-WEIGHT,
LOW-RANK families of vectors in this kernel ("witness matrices" -> "local profiles").

The LMS25 theorem says: for a RANDOM evaluation set, C_w contains NO such low-weight
low-dim local profile w.h.p. The property P(L) a fixed set must satisfy is exactly the
DETERMINISTIC absence of these profiles.

Test 1 (violation witness): for mu_n, each mu_{d0}-coset indicator 1_G (weight d0)
should lie in C_w (all w power sums vanish because d0 does not divide j<=w<d0). There are
B = n/d0 such disjoint {0,1} codewords -> an explicit low-weight, rank-B local profile.
For random evaluation sets we count how many {0,1} (and {-1,0,1}) vectors of weight <= 2d0
lie in C_w -> expected ~none. If mu_n has the family and random does not, P is violated.

Full prime band p == 1 mod n, p_min recorded. n <= 32. w = 2 flagged degenerate.
"""
import sys, itertools
import numpy as np
import sympy

def primes_cong_1_mod_n(n, count, start=None):
    ps = []
    x = (start if start else n)
    # smallest prime > n with p == 1 mod n
    x = n + 1
    while len(ps) < count:
        if x % n == 1 and sympy.isprime(x):
            ps.append(x)
        x += 1
    return ps

def mu_n(n, p):
    # generator of the order-n subgroup of F_p^*
    g0 = sympy.primitive_root(p)
    g = pow(g0, (p-1)//n, p)
    return [pow(g, i, p) for i in range(n)]

def vandermonde_kernel_dim(alphas, w, p):
    # rank of V (w x n), kernel dim = n - rank
    n = len(alphas)
    V = np.array([[pow(a, j, p) for a in alphas] for j in range(1, w+1)], dtype=object)
    # rank over F_p by gaussian elimination
    M = [[int(V[i][k]) % p for k in range(n)] for i in range(w)]
    rank = 0
    rows = w
    col = 0
    r = 0
    M = [row[:] for row in M]
    for c in range(n):
        piv = None
        for i in range(r, rows):
            if M[i][c] % p != 0:
                piv = i; break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], p-2, p)
        M[r] = [(x*inv) % p for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c] % p != 0:
                f = M[i][c]
                M[i] = [(M[i][k]-f*M[r][k]) % p for k in range(n)]
        r += 1
        if r == rows: break
    rank = r
    return n - rank, rank

def coset_indicator_in_Cw(alphas, n, d0, w, p):
    """For mu_n: check each mu_{d0}-coset indicator lies in C_w. Returns (num_cosets_in_Cw, B)."""
    B = n // d0
    # mu_n = [g^0..g^{n-1}] ordered by exponent; coset a = {exponent == a mod B}?
    # mu_{d0} = <g^B>, cosets g^a * mu_{d0} = {g^{a + B*t}: t=0..d0-1}, a=0..B-1
    good = 0
    profiles = []
    for a in range(B):
        idx = [a + B*t for t in range(d0)]  # positions in the exponent-ordered list
        u = np.zeros(n, dtype=int);
        for i in idx: u[i] = 1
        ok = True
        for j in range(1, w+1):
            s = sum(pow(alphas[i], j, p) for i in idx) % p
            if s != 0: ok = False; break
        if ok: good += 1; profiles.append(u)
        else:   profiles.append(None)
    return good, B, profiles

def count_lowweight_pm1_in_Cw(alphas, n, w, p, maxwt, cap=200000):
    """Brute count of {-1,0,1} vectors of weight in [w+1, maxwt] lying in C_w (n small only).
       Returns dict weight->count of {0,1}-only and {-1,0,1}. Skips if too large."""
    from math import comb
    # only feasible for small n; count support sets, test if some sign assignment kills power sums
    res01 = {}   # {0,1} indicator codewords
    respm = {}   # {-1,0,1} codewords (difference-type)
    total = 0
    for wt in range(w+1, maxwt+1):
        c01 = 0; cpm = 0
        combs = itertools.combinations(range(n), wt)
        for supp in combs:
            total += 1
            if total > cap:
                return res01, respm, True  # truncated
            # {0,1}: all-ones on supp
            ok01 = all(sum(pow(alphas[i], j, p) for i in supp) % p == 0 for j in range(1, w+1))
            if ok01: c01 += 1
            # {-1,0,1}: does there exist signs eps in {+-1}^wt with sum eps_i alpha_i^j = 0 all j?
            # solve linear system over F_p in variables? signs are not linear. Brute for tiny wt.
            if wt <= 12:
                found = False
                for signs in itertools.product((1,-1), repeat=wt):
                    if signs[0] == -1: continue  # fix sign (global scale), and skip all-equal dup
                    good = True
                    for j in range(1, w+1):
                        s = sum(signs[t]*pow(alphas[supp[t]], j, p) for t in range(wt)) % p
                        if s != 0: good=False; break
                    if good: found=True; break
                if found: cpm += 1
        res01[wt] = c01; respm[wt] = cpm
    return res01, respm, False

def run():
    print("="*80)
    print("YUAN-ZHU LOCAL-PROFILE TRANSFER TEST for mu_n")
    print("="*80)
    for n in [8, 16, 32]:
        # choose gamma ~ 1/8 style: w around n/8, d0 least power of 2 > w
        for w in sorted(set([2, max(2, n//8), max(2, n//4)])):
            if w >= n: continue
            d0 = 1
            while d0 <= w: d0 *= 2
            if d0 > n: continue
            B = n // d0
            band = primes_cong_1_mod_n(n, 6)
            pmin = band[0]
            print(f"\n--- n={n}, w={w}{'  [w=2 DEGENERATE]' if w==2 else ''}, d0={d0}, B={B} ---")
            print(f"    prime band (p==1 mod {n}), {len(band)} primes, p_min={pmin}: {band}")
            for p in band[:3]:
                al = mu_n(n, p)
                kdim, vr = vandermonde_kernel_dim(al, w, p)
                good, Bc, profs = coset_indicator_in_Cw(al, n, d0, w, p)
                # rank of the coset-indicator family over F_p
                mats = [profs[a] for a in range(B) if profs[a] is not None]
                fam_rank = 0
                if mats:
                    A = np.array(mats) % p
                    # rank over F_p
                    A = A.tolist(); rows=len(A); ncol=n; r=0
                    for c in range(ncol):
                        piv=None
                        for i in range(r,rows):
                            if A[i][c]%p!=0: piv=i;break
                        if piv is None: continue
                        A[r],A[piv]=A[piv],A[r]
                        inv=pow(A[r][c],p-2,p); A[r]=[(x*inv)%p for x in A[r]]
                        for i in range(rows):
                            if i!=r and A[i][c]%p!=0:
                                f=A[i][c]; A[i]=[(A[i][k]-f*A[r][k])%p for k in range(ncol)]
                        r+=1
                        if r==rows:break
                    fam_rank=r
                print(f"    p={p}: dim C_w = {kdim} (=n-w={n-w}? {kdim==n-w}); "
                      f"mu_d0-coset indicators in C_w: {good}/{B}, family F_p-rank={fam_rank}")
            # random-set comparison at p_min only (cheap brute) for small n
            if n <= 16:
                p = pmin
                import random
                random.seed(680)
                allF = list(range(1, p))
                trials = 20
                rand_hits01 = 0; rand_hitspm = 0
                for _ in range(trials):
                    S = random.sample(allF, n)
                    r01, rpm, trunc = count_lowweight_pm1_in_Cw(S, n, w, p, maxwt=min(2*d0, 8), cap=60000)
                    rand_hits01 += sum(r01.values()); rand_hitspm += sum(rpm.values())
                # mu_n same brute
                al = mu_n(n, p)
                m01, mpm, trunc = count_lowweight_pm1_in_Cw(al, n, w, p, maxwt=min(2*d0,8), cap=200000)
                print(f"    [brute wt<= {min(2*d0,8)}, p={p}] mu_n: {{0,1}}-codewords in C_w = {sum(m01.values())}"
                      f" (by wt {m01}); {{-1,0,1}}-codewords = {sum(mpm.values())}")
                print(f"    [brute] random sets (avg over {trials}): {{0,1}}={rand_hits01/trials:.2f}, "
                      f"{{-1,0,1}}={rand_hitspm/trials:.2f} per set")

if __name__ == "__main__":
    run()
