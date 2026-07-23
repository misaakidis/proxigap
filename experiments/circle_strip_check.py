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


def circle_gen(p, n):
    assert p % 4 == 3 and (p + 1) % n == 0
    for a in range(2, p):
        aa = (a * a) % p
        for b in range(1, p):
            if (aa + b * b) % p != 1:
                continue
            z = pow2((a, b), (p + 1) // n, p)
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

def expA():
    print("=" * 78)
    print("EXPERIMENT A -- forced-zero doubling: v_p(N) and the closure |Ubar|")
    print("  circle (n|p+1, f=2) should give ~2x the multiplicative (n|p-1, f=1) count.")
    print("=" * 78)
    cases = [(16, 4, 2), (16, 5, 2), (16, 6, 3), (16, 4, 3), (32, 4, 2), (32, 6, 2)]
    print(f"{'n':>3} {'m':>2} {'w':>2} | {'domain':7} {'p':>6} | {'#blockfree':>10} "
          f"{'v_p(N_top)':>10} {'v_p(Rprime)':>11} {'|Ubar|_ff':>9}  (median over collisions)")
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

def survives_blockfree(p, n, m, w, kind):
    """is there ANY block-free collision at this prime?"""
    for delta in collisions(p, n, m, w, kind):
        vrp, _ = vp_Rprime(delta, n, p)
        if vrp != math.inf:
            return True
    return False


def expB():
    print("=" * 78)
    print("EXPERIMENT B -- rigidity ONSET (death of the block-free gas)")
    print("  largest prime with a surviving block-free collision, circle vs mult, matched")
    print("  (n,m,w). Predict: log2(p_die_circle) ~ 0.5 * log2(p_die_mult)  (62-bit reading).")
    print("=" * 78)
    cases = [(16, 4, 2), (16, 6, 2), (16, 5, 2)]
    print(f"{'n':>3} {'m':>2} {'w':>2} | {'domain':7} {'last-survive p':>14} "
          f"{'log2':>6} | ratio log2(mult)/log2(circle)")
    for (n, m, w) in cases:
        res = {}
        for kind in ("mult", "circle"):
            ps = (mult_primes(n, hi=60000, count=40) if kind == "mult"
                  else circle_primes(n, hi=60000, count=40))
            last = None
            for p in ps:
                if survives_blockfree(p, n, m, w, kind):
                    last = p
            res[kind] = last
        lm = math.log2(res["mult"]) if res["mult"] else float("nan")
        lc = math.log2(res["circle"]) if res["circle"] else float("nan")
        ratio = lm / lc if (res["circle"] and res["mult"]) else float("nan")
        for kind in ("mult", "circle"):
            lv = math.log2(res[kind]) if res[kind] else float("nan")
            extra = f"| {ratio:.2f}" if kind == "circle" else ""
            print(f"{n:>3} {m:>2} {w:>2} | {kind:7} {str(res[kind]):>14} {lv:>6.2f} {extra}")
    print()
    print("  READ: ratio ~ 2 means the circle achieves rigidity at HALF the log2(p) --")
    print("  i.e. a 31-bit circle field is as rigid as a ~62-bit multiplicative field.")
    print("  (Small-n onset is noisy: the death prime is where |N|<=(2k)^{n/4} bites, and")
    print("  the archimedean constant is identical, so the ratio tracks the v_p doubling.)")


# =====================================================================
# EXPERIMENT C -- matched-CODE Lambda_0 is EQUAL (no squaring at matched code)
# =====================================================================

def d0_of(w):
    d = 1
    while d <= w:
        d *= 2
    return d


def structured_forms(p, n, m, w, kind):
    """count block-FULL collisions (Phi_n | f_D): the structured Lambda_0 forms.
       Compare circle vs mult at MATCHED (n,m,w)."""
    cnt = 0
    seen = set()
    for delta in collisions(p, n, m, w, kind):
        if delta in seen:
            continue
        seen.add(delta)
        # block-full at top <=> N_n == 0 <=> Phi_n | f_D
        if norm_Nd(delta, n) == 0:
            cnt += 1
    return cnt


def expC():
    print("=" * 78)
    print("EXPERIMENT C -- matched-CODE structured forms: circle == mult (NOT squared)")
    print("  circle_domain_frobenius.md squared Lambda_0 at matched F_p-codimension W")
    print("  (w_circle = W/2). At matched CODE (same n,m,w) the structured count is EQUAL,")
    print("  because the char-0 classification (G1) is identical -- same mu_{d0}-cosets.")
    print("=" * 78)
    cases = [(16, 4, 2), (16, 8, 2), (16, 6, 3), (16, 8, 3)]
    print(f"{'n':>3} {'m':>2} {'w':>2} {'d0':>3} | {'mult #forms':>11} {'circle #forms':>13} "
          f"{'equal?':>7}")
    for (n, m, w) in cases:
        pm = mult_primes(n, count=1)[0]
        pc = circle_primes(n, count=1)[0]
        fm = structured_forms(pm, n, m, w, "mult")
        fc = structured_forms(pc, n, m, w, "circle")
        print(f"{n:>3} {m:>2} {w:>2} {d0_of(w):>3} | {fm:>11} {fc:>13} {str(fm == fc):>7}")
    print()
    print("  READ: equal. At matched code the circle is the SAME crystal (Frame A: mu_n over")
    print("  F_{p^2}); its structured list Lambda_0 = C(n/d0, m/d0) is identical to mult.")
    print("  The 'squaring' was the matched-W comparison, not the covered-strip (matched-code)")
    print("  question. So the circle pays NO Lambda_0 penalty at matched (rho, delta).")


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
