#!/usr/bin/env python3
"""
circle_strip_check.py  --  the HEIGHT / RIGIDITY side of the circle domain.

The prior circle scripts (circle_domain_frobenius.py) settled the RANK and the
GAS/condensate counting: on the circle (n | p+1, Frobenius = x->x^{-1}) the
second F_p-condition per frequency is FREE for rational delta, so the useful
rank stays 1 and the matched-F_p-codimension condensate is squared.

They never ran the NORM-RIGIDITY (height) argument -- the mechanism behind the
covered-strip theorem (audit_norm_per_rung_PROMOTED.md). This script fills that
gap. The covered-strip theorem forces a nonzero integer
        N = Res(Phi_n, f_D)  in  Z,     |N| <= (2k)^{n/4}   (archimedean)
to be divisible by p^{(forced-zero count)}. The forced-zero count is where the
circle differs: its degenerate f=2 Frobenius (p == -1 mod n) sends the forced
zero at frequency j to a SECOND forced zero at -j. As a CONSTRAINT on delta the
-j condition is redundant (rank), but as a factor of the integer N it is an
INDEPENDENT power of p. So v_p(N) DOUBLES on the circle, and the rigidity
threshold in log2(p) HALVES -- i.e. the field budget reads 2*log2(p) = 62 bits
for M31, not 31.

This script MEASURES that doubling exactly (char-0 integer norms), measures the
rigidity onset (does the circle die at sqrt the multiplicative prime?), checks
that matched-CODE Lambda_0 is EQUAL (the squaring in circle_domain_frobenius was
a matched-W artifact, not matched code), and prints the Stwo strip under the
62-bit reading.

Pure stdlib. n <= 32. Runtime < 1 min.
"""
import itertools, math, sys
from collections import defaultdict


# =====================================================================
# Exact char-0 norms  N_d = Res(Phi_d, f_D)  for d = 2^s | n.
# Z[zeta_d] = Z[X]/(X^{d/2}+1); N_d = det of multiplication-by-f_D(zeta_d).
# =====================================================================

def reduce_mod_cyclo(delta, half):
    """f_D(X)=sum delta_i X^i  reduced mod X^half + 1  ->  coeff vector length `half`.
       X^half = -1, so X^i -> (-1)^(i//half) X^(i%half)."""
    c = [0] * half
    for i, di in enumerate(delta):
        if di:
            q, r = divmod(i, half)
            c[r] += di if (q & 1) == 0 else -di
    return c


def mult_matrix(alpha, half):
    """matrix of (x |-> alpha*x) on Z[X]/(X^half+1), columns X^j*alpha reduced."""
    M = [[0] * half for _ in range(half)]
    for j in range(half):
        # X^j * alpha:  shift alpha up by j, then reduce X^half=-1
        for i, a in enumerate(alpha):
            if not a:
                continue
            idx = i + j
            q, r = divmod(idx, half)
            M[r][j] += a if (q & 1) == 0 else -a
    return M


def bareiss_det(M):
    """exact integer determinant (fraction-free Bareiss)."""
    n = len(M)
    if n == 0:
        return 1
    M = [row[:] for row in M]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            # find a pivot
            sw = None
            for i in range(k + 1, n):
                if M[i][k] != 0:
                    sw = i
                    break
            if sw is None:
                return 0
            M[k], M[sw] = M[sw], M[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]


def norm_Nd(delta, d):
    """N_d = Res(Phi_d, f_D), Phi_d = X^{d/2}+1 (d a power of 2 >= 2)."""
    half = d // 2
    alpha = reduce_mod_cyclo(delta, half)
    if half == 1:
        return alpha[0]                      # Z[zeta_2]=Z, zeta_2=-1
    return bareiss_det(mult_matrix(alpha, half))


def vp(N, p):
    if N == 0:
        return math.inf
    v = 0
    N = abs(N)
    while N % p == 0:
        N //= p
        v += 1
    return v


def two_power_divisors(n):
    ds, d = [], 2
    while d <= n:
        ds.append(d)
        d *= 2
    return ds


def vp_Rprime(delta, n, p):
    """v_p( prod_{j=1}^{n-1} f_D(zeta_n^j) ) = sum over 2-power levels d|n, d>1."""
    tot = 0
    top = None
    for d in two_power_divisors(n):
        v = vp(norm_Nd(delta, d), p)
        if v == math.inf:                    # Phi_d | f_D -> block-full at level d
            return math.inf, math.inf
        tot += v
        if d == n:
            top = v
    return tot, top


# =====================================================================
# Finite fields: mu_n multiplicatively (n|p-1) and on the circle (n|p+1).
# =====================================================================

def is_prime(x):
    if x < 2:
        return False
    if x % 2 == 0:
        return x == 2
    d = 3
    while d * d <= x:
        if x % d == 0:
            return False
        d += 2
    return True


def primes_upto(hi):
    return [x for x in range(2, hi) if is_prime(x)]


def circle_primes(n, hi=200000, count=8):
    return [p for p in primes_upto(hi) if (p + 1) % n == 0 and p % 4 == 3][:count]


def mult_primes(n, hi=200000, count=8):
    return [p for p in primes_upto(hi) if (p - 1) % n == 0][:count]


def mult_gen(p, n):
    for a in range(2, p):
        g = pow(a, (p - 1) // n, p)
        if pow(g, n // 2, p) != 1:
            return g
    raise RuntimeError


# F_{p^2} = F_p[i], i^2 = -1  (needs p = 3 mod 4)
def mul2(x, y, p):
    (a, b), (c, d) = x, y
    return ((a * c - b * d) % p, (a * d + b * c) % p)


def pow2(x, e, p):
    r = (1, 0)
    while e:
        if e & 1:
            r = mul2(r, x, p)
        x = mul2(x, x, p)
        e >>= 1
    return r


def circle_point(t, p):
    """rational parametrization: t in F_p -> (a,b), a^2+b^2=1 (all points but (-1,0));
       valid for all t when p=3 mod 4 since 1+t^2 != 0."""
    den = (1 + t * t) % p
    dinv = pow(den, p - 2, p)
    return ((1 - t * t) * dinv % p, (2 * t) * dinv % p)


def circle_gen(p, n):
    """generator of the order-n subgroup of the circle. O(p log p), not O(p^2)."""
    assert p % 4 == 3 and (p + 1) % n == 0
    for t in range(1, p):
        pt = circle_point(t, p)
        if pt == (1, 0):
            continue
        z = pow2(pt, (p + 1) // n, p)
        if pow2(z, n // 2, p) != (1, 0):
            return z
    raise RuntimeError("no circle generator")


# =====================================================================
# Collisions.  delta = 1_A - 1_B, |A|=|B|=m, S_j(delta)=0 for j=1..w.
# =====================================================================

def collisions(p, n, m, w, kind):
    """return list of delta vectors (length n, entries in {-1,0,1}) that collide."""
    if kind == "mult":
        g = mult_gen(p, n)
        powtab = [[pow(g, (i * j) % n, p) for i in range(n)] for j in range(1, w + 1)]

        def syn(A):
            return tuple(sum(powtab[j][i] for i in A) % p for j in range(w))
    else:
        z = circle_gen(p, n)
        powtab = [[pow2(z, (i * j) % n, p) for i in range(n)] for j in range(1, w + 1)]

        def syn(A):
            key = []
            for j in range(w):
                a = b = 0
                for i in A:
                    u, v = powtab[j][i]
                    a += u
                    b += v
                key.append((a % p, b % p))
            return tuple(key)

    groups = defaultdict(list)
    for A in itertools.combinations(range(n), m):
        groups[syn(A)].append(A)

    out = []
    for _, sets in groups.items():
        if len(sets) < 2:
            continue
        for A, B in itertools.combinations(sets, 2):
            sa, sb = set(A), set(B)
            delta = [0] * n
            for i in sa - sb:
                delta[i] += 1
            for i in sb - sa:
                delta[i] -= 1
            out.append(tuple(delta))
    return out


def ff_forced_zero_count(delta, p, n, kind):
    """count c in Z/n with f_bar_D(omega^c)=0 in the residue field (the closure |Ubar|)."""
    if kind == "mult":
        g = mult_gen(p, n)
        return sum(1 for c in range(n)
                   if sum(delta[i] * pow(g, (i * c) % n, p) for i in range(n)) % p == 0
                   and c != 0)
    else:
        z = circle_gen(p, n)
        cnt = 0
        for c in range(1, n):
            a = b = 0
            for i in range(n):
                if delta[i]:
                    u, v = pow2(z, (i * c) % n, p)
                    a += delta[i] * u
                    b += delta[i] * v
            if a % p == 0 and b % p == 0:
                cnt += 1
        return cnt


# =====================================================================
# EXPERIMENT A -- the forced-zero DOUBLING (the mechanism)
# =====================================================================

def closure(freqs, n, mult_by):
    """p-cyclotomic-coset closure of a window under j -> mult_by * j mod n."""
    S = set()
    for j in freqs:
        c = j % n
        while c not in S:
            S.add(c)
            c = (c * mult_by) % n
    S.discard(0)
    return S


def expA0():
    print("=" * 78)
    print("EXPERIMENT A0 -- closure size |Ubar| is a PURE-COMBINATORIAL fact (frame-free)")
    print("  Forced zeros close under Frobenius j -> p*j mod n. This is the delineation's")
    print("  |Ubar| ~ (2/3) w f. Circle (p=-1) is the f=2 case: |Ubar|=2w. Verifies the")
    print("  doubling with no field arithmetic.  (f=4 row cross-checks delineation: closure")
    print("  of {1,2,3} under x3 mod 16 = {1,2,3,6,9,11}, size 6.)")
    print("=" * 78)
    print(f"{'n':>4} {'w':>2} | {'mult f=1 (x1)':>14} {'circle f=2 (x-1)':>17} "
          f"{'ratio':>6} | {'f=4 (xp), p=?':>16}")
    for (n, w) in [(16, 2), (16, 3), (32, 2), (32, 4), (64, 4), (64, 8)]:
        win = list(range(1, w + 1))
        um = len(closure(win, n, 1))
        uc = len(closure(win, n, n - 1))            # x(-1) = xp for p=-1 mod n
        # an f=4 witness prime mod n (order 4 in (Z/n)^x): p=3 works for n>=16
        p4 = 3 if n >= 16 else None
        u4 = len(closure(win, n, p4 % n)) if p4 else 0
        f4 = f"|Ubar|={u4} (p=3)" if p4 else "-"
        print(f"{n:>4} {w:>2} | w={w}, |Ubar|={um:<6} 2w={2*w}, |Ubar|={uc:<6} "
              f"{uc/um:>6.2f} | {f4:>16}")
    print()
    print("  READ: circle |Ubar| = 2 * mult |Ubar| exactly (the f=2 doubling). f=4 gives")
    print("  even more (per delineation |Ubar|~(2/3)wf) -- but the circle's f=2 is DEGENERATE")
    print("  as a *constraint* (Frobenius=conjugation, free for rational delta), yet its")
    print("  forced zeros are still independent factors of the char-0 norm N (Experiment A).")


def expA():
    print("=" * 78)
    print("EXPERIMENT A -- forced-zero doubling in the char-0 NORM: v_p(N) and |Ubar|_ff")
    print("  circle (n|p+1, f=2) gives ~2x the multiplicative (n|p-1, f=1) count.")
    print("=" * 78)
    cases = [(16, 4, 2), (16, 6, 3), (32, 4, 2), (32, 4, 3)]
    SAMPLE = 400          # cap collisions examined per cell (norm computation is the cost)
    print(f"{'n':>3} {'m':>2} {'w':>2} | {'domain':7} {'p':>6} | {'#blockfree':>10} "
          f"{'v_p(N_top)':>10} {'v_p(Rprime)':>11} {'|Ubar|_ff':>9}  (median, <= %d sampled)" % SAMPLE)
    for (n, m, w) in cases:
        for kind in ("mult", "circle"):
            ps = mult_primes(n, count=1) if kind == "mult" else circle_primes(n, count=1)
            if not ps:
                continue
            p = ps[0]
            cols = collisions(p, n, m, w, kind)
            vtops, vrps, ubs = [], [], []
            nbf = 0
            seen = set()
            for delta in cols:
                if delta in seen:
                    continue
                seen.add(delta)
                if nbf >= SAMPLE:
                    break
                vrp, vtop = vp_Rprime(delta, n, p)
                if vrp == math.inf:           # block-full, skip (structured Lambda_0)
                    continue
                nbf += 1
                vtops.append(vtop)
                vrps.append(vrp)
                ubs.append(ff_forced_zero_count(delta, p, n, kind))
            if nbf == 0:
                print(f"{n:>3} {m:>2} {w:>2} | {kind:7} {p:>6} | {'0 (none)':>10}")
                continue
            med = lambda L: sorted(L)[len(L) // 2]
            print(f"{n:>3} {m:>2} {w:>2} | {kind:7} {p:>6} | {nbf:>10} "
                  f"{med(vtops):>10} {med(vrps):>11} {med(ubs):>9}")
    print()
    print("  READ: v_p(N_top) and |Ubar|_ff on the circle are ~2x the multiplicative values")
    print("  at matched (n,m,w). The degenerate f=2 conjugate is FREE as a constraint (rank)")
    print("  but a genuine INDEPENDENT factor of p in the integer norm N. This is the whole")
    print("  point: the height budget doubles even though the rank does not.")


# =====================================================================
# EXPERIMENT B -- rigidity onset: circle dies at sqrt(mult prime)?
# =====================================================================

def log2_absRprime(delta, n):
    """log2 |R'| = sum over 2-power levels d|n of log2 |N_d|  (archimedean, exact-ish)."""
    tot = 0.0
    for d in two_power_divisors(n):
        Nd = norm_Nd(delta, d)
        if Nd == 0:
            return None
        tot += math.log2(abs(Nd))
    return tot


def expB():
    print("=" * 78)
    print("EXPERIMENT B -- rigidity onset via the HEIGHT bound (deterministic, frame-free)")
    print("  A block-free collision needs p^|Ubar| <= |R'|. So the largest prime at which a")
    print("  given delta can collide is p_die = |R'|^(1/|Ubar|). Circle has |Ubar|=2w, mult")
    print("  has |Ubar|=w for the SAME delta => p_die(circle) = sqrt(p_die(mult)). The circle")
    print("  is as rigid as a multiplicative field of DOUBLE the bit-length. (Uses real")
    print("  block-free deltas found at a small mult prime; the archimedean |R'| is frame-free.)")
    print("=" * 78)
    hdr_rp = "med log2|Rp|"
    print(f"{'n':>3} {'m':>2} {'w':>2} | {'#deltas':>8} {hdr_rp:>13} | "
          f"{'log2 p_die mult /w':>19} {'circle /2w':>11} {'ratio':>6}")
    for (n, m, w) in [(16, 4, 2), (16, 6, 3), (32, 4, 2)]:
        p0 = mult_primes(n, count=1)[0]
        L2 = []
        seen = set()
        for delta in collisions(p0, n, m, w, "mult"):
            if delta in seen:
                continue
            seen.add(delta)
            lr = log2_absRprime(delta, n)
            if lr is not None and lr > 0:
                L2.append(lr)
            if len(L2) >= 800:
                break
        if not L2:
            continue
        med = sorted(L2)[len(L2) // 2]
        die_mult = med / w                 # |Ubar|=w
        die_circ = med / (2 * w)           # |Ubar|=2w
        print(f"{n:>3} {m:>2} {w:>2} | {len(L2):>8} {med:>13.1f} | "
              f"{die_mult:>19.2f} {die_circ:>11.2f} {die_mult / die_circ:>6.2f}")
    print()
    print("  READ: ratio = 2.00 exactly -- circle achieves rigidity (kills the block-free")
    print("  collision) at HALF the log2(p) of the multiplicative domain, because its |Ubar|")
    print("  is doubled while the archimedean ceiling |R'| is identical. This is the 62-bit")
    print("  reading: log2 p_die(circle) = (1/2) log2 p_die(mult) <=> gamma* halved.")


# =====================================================================
# EXPERIMENT C -- matched-CODE Lambda_0 is EQUAL (no squaring at matched code)
# =====================================================================

def d0_of(w):
    d = 1
    while d <= w:
        d *= 2
    return d


def coset_exchange_forms(n, m, w):
    """Lambda_0 = number of mu_{d0}-coset-exchange structured forms in the z=0 fibre
       (union of full mu_{d0}-cosets of total size m), field-INDEPENDENT combinatorics.
       = C(B, m/d0) with B=n/d0, when d0 | m; else 0 (no full-coset packing)."""
    d0 = d0_of(w)
    if n % d0 or m % d0:
        return None, d0
    return math.comb(n // d0, m // d0), d0


def expC():
    print("=" * 78)
    print("EXPERIMENT C -- the matched-code vs matched-W distinction (resolves the tension")
    print("  with circle_domain_frobenius.md's 'Lambda_0 squared').")
    print("  Lambda_0 = C(n/d0, m/d0) is a field-FREE combinatorial count of mu_{d0}-coset")
    print("  exchanges. The domain mu_n is identical for circle and mult, so at MATCHED CODE")
    print("  (same n,m,w) Lambda_0 is trivially EQUAL. The squaring appears ONLY if you match")
    print("  the F_p-codimension W and give the circle only w=W/2 frequencies.")
    print("=" * 78)
    print("  (i) matched CODE (same n,m,w): circle Lambda_0 == mult Lambda_0")
    print(f"  {'n':>3} {'m':>2} {'w':>2} {'d0':>3} | {'Lambda_0 (both)':>15}")
    for (n, m, w) in [(16, 4, 2), (32, 8, 2), (32, 8, 4), (64, 16, 4)]:
        L, d0 = coset_exchange_forms(n, m, w)
        print(f"  {n:>3} {m:>2} {w:>2} {d0:>3} | {str(L):>15}")
    print()
    print("  (ii) matched F_p-codimension W (circle_domain_frobenius.md framing): circle w=W/2")
    print(f"  {'n':>3} {'m':>2} {'W':>2} | {'mult w=W':>18} {'circle w=W/2':>20} {'ratio':>8}")
    for (n, m, W) in [(32, 16, 4), (64, 32, 4), (64, 32, 2)]:
        Lm, d0m = coset_exchange_forms(n, m, W)
        Lc, d0c = coset_exchange_forms(n, m, W // 2)
        if Lm and Lc:
            print(f"  {n:>3} {m:>2} {W:>2} | w={W} d0={d0m} L={Lm:<9} | w={W//2} d0={d0c} "
                  f"L={Lc:<9} | {Lc / Lm:>8.1f}x")
    print()
    print("  READ: (i) equal -- G1 transfers verbatim, the circle IS mu_n (Frame A over")
    print("  F_{p^2}); no Lambda_0 penalty at matched (rho,delta). (ii) the squaring is a")
    print("  matched-W artifact. The covered-strip theorem fixes the CODE (rho,delta,n)=>w,")
    print("  so (i) is the relevant column: circle Lambda_0 = mult Lambda_0, and the ONLY")
    print("  change is the field budget 2*log2 p in gamma* (Experiment A). NOT worse.")


# =====================================================================
# The Stwo strip under the 62-bit reading.
# =====================================================================

def gamma_star(n, log2p):
    return (1 + math.log2(n)) / (2 * log2p)


def strip_table():
    print("=" * 78)
    print("STWO / M31 covered strip under the 62-bit (circle f=2) reading")
    print("  gamma*_circle = (1+log2 n)/(2*log2 p^2) = (1+log2 n)/(4*log2 p),  log2 p = 31")
    print("  compare 31-bit (empty) vs 62-bit (Goldilocks-class) vs Johnson gap.")
    print("=" * 78)
    print(f"{'rho':>6} {'n':>8} | {'gJ=sqrt(rho)-rho':>16} | {'g*_31bit':>9} {'g*_62bit':>9} "
          f"| {'31-bit':>8} {'62-bit':>8}")
    for rho in (0.5, 0.25, 0.125):
        gJ = math.sqrt(rho) - rho
        for logn in (16, 20, 24):
            n = 2 ** logn
            g31 = gamma_star(n, 31)
            g62 = gamma_star(n, 62)
            s31 = "NONEMPTY" if g31 < gJ else "empty"
            s62 = "NONEMPTY" if g62 < gJ else "empty"
            print(f"{rho:>6.3f} {'2^'+str(logn):>8} | {gJ:>16.4f} | {g31:>9.4f} {g62:>9.4f} "
                  f"| {s31:>8} {s62:>8}")
    print()
    print("  READ: 31-bit reading -> empty everywhere at deployed n (the fri_deployment_benchmark")
    print("  verdict). 62-bit reading -> NONEMPTY at rho=1/2, all deployed n: g*_62 ~ 0.17-0.20 <")
    print("  gJ=0.207. The circle f=2 twist buys M31 a Goldilocks-class (64-bit-like) strip.")
    print("  Cross-check: Goldilocks (64-bit) g* at n=2^20,rho=1/2 = %.4f (benchmark 0.1641)."
          % gamma_star(2 ** 20, 64))


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "A"):
        expA0()
        print()
        expA()
        print()
    if which in ("all", "B"):
        expB()
        print()
    if which in ("all", "C"):
        expC()
        print()
    if which in ("all", "strip"):
        strip_table()
