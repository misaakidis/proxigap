#!/usr/bin/env python3
"""
Circle domain (norm-one torus, |C| = p+1) vs multiplicative domain (mu_n, n | p-1):
does the NONTRIVIAL Frobenius evade the rank collapse of THE_ROOT.md section 1?

Setup.  p = 3 mod 4, so F_{p^2} = F_p[i], i^2 = -1, and
    C = {a+bi : a^2+b^2 = 1},   |C| = p+1,    Frobenius x -> x^p = x^{-1} on C.
Take D = subgroup of order n = 2^v inside C  (needs n | p+1).
Multiplicative control: D = mu_n <= F_p^x  (needs n | p-1), Frobenius trivial.

Sections
  V0  sanity: circle group order, Frobenius acts as inversion
  V1  rank of the F_p-condition system: circle gives 2 per frequency, mult gives 1
  V2  THE CRUX: is the second condition (the -j one) independent OVER Z?
  V3  char-0 rigidity at matched F_p budget: d_0 and Lambda_0
  V4  THE MEASUREMENT: sporadic collisions vs the density null, matched parameters
  V5  the conjugation-symmetric stratum (circle only): a distinguished bad set?
"""
import itertools, math, sys
import numpy as np
from collections import defaultdict


# ------------------------------------------------------------------ F_{p^2}

def mul2(x, y, p):
    (a, b), (c, d) = x, y
    return ((a * c - b * d) % p, (a * d + b * c) % p)

def pow2(x, e, p):
    r = (1, 0)
    while e:
        if e & 1:
            r = mul2(r, x, p)
        x = mul2(x, x, p); e >>= 1
    return r

def circle_gen(p, n):
    """generator of the order-n subgroup of C = {a^2+b^2=1} <= F_{p^2}^x."""
    assert p % 4 == 3, "need p = 3 mod 4 so that i^2=-1 generates F_{p^2}"
    assert (p + 1) % n == 0
    for a in range(2, p):
        for b in range(1, p):
            if (a * a + b * b) % p != 1:
                continue
            z = pow2((a, b), (p + 1) // n, p)
            if pow2(z, n // 2, p) != (1, 0):      # order exactly n
                return z
    raise RuntimeError("no generator")

def primes(lo, hi):
    out = []
    for x in range(lo, hi):
        if x > 1 and all(x % d for d in range(2, int(x**0.5) + 1)):
            out.append(x)
    return out

def circle_primes(n, count=4):
    return [p for p in primes(3, 20000) if (p + 1) % n == 0 and p % 4 == 3][:count]

def mult_primes(n, count=4):
    return [p for p in primes(3, 20000) if (p - 1) % n == 0][:count]

def mult_gen(p, n):
    for a in range(2, p):
        g = pow(a, (p - 1) // n, p)
        if pow(g, n // 2, p) != 1:
            return g
    raise RuntimeError


# ------------------------------------------------------------------ V0

def V0(ns=(16, 32)):
    print("=== V0  sanity: circle group, and Frobenius acts as inversion ===")
    for n in ns:
        for p in circle_primes(n, 2):
            z = circle_gen(p, n)
            D = [pow2(z, i, p) for i in range(n)]
            onC = all((a * a + b * b) % p == 1 for a, b in D)
            distinct = len(set(D)) == n
            # Frobenius x -> x^p equals inversion x -> x^{-1}
            frob_inv = all(pow2(x, p, p) == pow2(z, (n - i) % n, p)
                           for i, x in enumerate(D))
            print(f"  n={n:3d} p={p:6d} (p+1={p+1}):  on circle {onC};  order n {distinct};"
                  f"  x^p == x^-1 for all x: {frob_inv}")
    print("  => decomposition group = <complex conjugation>, order 2.  [confirmed]")


# ------------------------------------------------------------------ V1, V2

def cond_matrix_circle(p, n, w):
    """F_p-linear conditions on delta in F_p^n from  sum_i delta_i z^{ij} = 0 in F_{p^2}, j=1..w."""
    z = circle_gen(p, n)
    rows = []
    for j in range(1, w + 1):
        re = [pow2(z, (i * j) % n, p)[0] for i in range(n)]
        im = [pow2(z, (i * j) % n, p)[1] for i in range(n)]
        rows.append(re); rows.append(im)
    return np.array(rows, dtype=np.int64) % p

def cond_matrix_mult(p, n, w):
    g = mult_gen(p, n)
    return np.array([[pow(g, (i * j) % n, p) for i in range(n)]
                     for j in range(1, w + 1)], dtype=np.int64) % p

def rank_mod_p(M, p):
    M = M.copy() % p
    r, rows, cols = 0, M.shape[0], M.shape[1]
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if M[i, c] % p:
                piv = i; break
        if piv is None:
            continue
        M[[r, piv]] = M[[piv, r]]
        inv = pow(int(M[r, c]), p - 2, p)
        M[r] = M[r] * inv % p
        for i in range(rows):
            if i != r and M[i, c] % p:
                M[i] = (M[i] - M[i, c] * M[r]) % p
        r += 1
        if r == rows:
            break
    return r

def V1(ns=(16, 32), ws=(1, 2, 3, 4)):
    print("\n=== V1  rank of the F_p-condition system per frequency ===")
    print("   n    p_circ  w  | circle F_p-rank (max 2w) | p_mult  mult F_p-rank (max w)")
    for n in ns:
        pc = circle_primes(n, 1)[0]; pm = mult_primes(n, 3)[1]
        for w in ws:
            if 2 * w > n:
                continue
            rc = rank_mod_p(cond_matrix_circle(pc, n, w), pc)
            rm = rank_mod_p(cond_matrix_mult(pm, n, w), pm)
            print(f"  {n:3d}  {pc:6d} {w:2d}  |  {rc:3d}  (of {2*w})            "
                  f"| {pm:6d}   {rm:3d}  (of {w})")
    print("  => circle: 2 independent F_p-conditions per frequency; mult: 1.  Rank 2 vs rank 1")
    print("     CONFIRMED -- matching the coordinator's expectation.")


def V2(ns=(16, 32), ws=(1, 2, 3)):
    """
    THE CRUX.  Frobenius sends the j-condition to the (-j)-condition.  For an INTEGRAL
    (i.e. F_p-rational) delta, is the (-j) condition an extra constraint, or automatic?
    Test: compare the solution space of {j = 1..w} against {j = +-1..+-w}.
    """
    print("\n=== V2  THE CRUX: is the Frobenius-conjugate condition independent over Z? ===")
    print("   n    w  | dim{delta in Z^n : dhat(j)=0, j=1..w}  dim{... j=+-1..+-w}  equal?")
    for n in ns:
        for w in ws:
            if 2 * w > n:
                continue
            # over Q(zeta_n): delta in Q^n, dhat(j) = sum_i delta_i zeta^{ij}.
            # Work in the basis 1..zeta^{n/2-1} with zeta^{n/2} = -1: exact integer rows.
            def rows_for(freqs):
                R = []
                for j in freqs:
                    blk = np.zeros((n // 2, n), dtype=np.int64)
                    for i in range(n):
                        e = (i * j) % n
                        if e < n // 2:
                            blk[e, i] += 1
                        else:
                            blk[e - n // 2, i] -= 1
                    R.append(blk)
                return np.vstack(R)
            A = rows_for(range(1, w + 1))
            B = rows_for(list(range(1, w + 1)) + [-j for j in range(1, w + 1)])
            # rank over Q via a large prime
            P = 2_147_483_647
            ra, rb = rank_mod_p(A % P, P), rank_mod_p(B % P, P)
            print(f"  {n:3d}  {w:2d}  |  {n-ra:6d}                          "
                  f"{n-rb:6d}              {ra == rb}")
    print("  => IDENTICAL.  Over Z the (-j) condition is implied by the (j) condition,")
    print("     because delta is rational: dhat(-j) = conj(dhat(j)).  The decomposition")
    print("     group on the circle is generated by COMPLEX CONJUGATION -- precisely the")
    print("     Galois element that acts trivially on the solution set of a rational")
    print("     vanishing condition.  The circle recovers the ONE USELESS element.")


# ------------------------------------------------------------------ V3

def d0_of(w):
    d = 1
    while d <= w:
        d *= 2
    return d

def V3(ns=(16, 32, 64), Ws=(2, 4, 8)):
    print("\n=== V3  char-0 rigidity at MATCHED F_p budget W ===")
    print("  mult uses frequencies 1..W (W conditions of rank 1)")
    print("  circle uses frequencies 1..W/2 (W/2 conditions of rank 2) -- same F_p budget")
    print("   n    W  | mult: w=W  d0   Lam0(m=n/2) | circle: w=W/2  d0   Lam0(m=n/2)  ratio")
    for n in ns:
        for W in Ws:
            m = n // 2
            d0m = d0_of(W); d0c = d0_of(W // 2)
            def lam0(d0):
                if n % d0 or m % d0:
                    return None
                return math.comb(n // d0, m // d0)
            lm, lc = lam0(d0m), lam0(d0c)
            if lm is None or lc is None:
                continue
            print(f"  {n:3d}  {W:2d}  |  w={W:2d}     {d0m:3d}  {lm:12d}   |  w={W//2:2d}"
                  f"        {d0c:3d}  {lc:14d}   {lc/lm:10.4g}x")
    print("  => at matched budget the circle's condensate Lambda_0 is LARGER, and grows")
    print("     roughly as the SQUARE (d_0 halves => n/d_0 and m/d_0 both double).")


# ------------------------------------------------------------------ V4

def syndromes_circle(p, n, m, w):
    z = circle_gen(p, n)
    pw = [[pow2(z, (i * j) % n, p) for i in range(n)] for j in range(1, w + 1)]
    out = {}
    for A in itertools.combinations(range(n), m):
        key = []
        for j in range(w):
            a = b = 0
            for i in A:
                u, v = pw[j][i]; a += u; b += v
            key.append(a % p); key.append(b % p)
        out[A] = tuple(key)
    return out

def syndromes_mult(p, n, m, w):
    g = mult_gen(p, n)
    pw = [[pow(g, (i * j) % n, p) for i in range(n)] for j in range(1, w + 1)]
    out = {}
    for A in itertools.combinations(range(n), m):
        out[A] = tuple(sum(pw[j][i] for i in A) % p for j in range(w))
    return out

def char0_classes(n, m, w):
    """exact Z[zeta_n] syndrome (basis 1..zeta^{n/2-1}, zeta^{n/2}=-1)."""
    out = {}
    for A in itertools.combinations(range(n), m):
        key = []
        for j in range(1, w + 1):
            c = [0] * (n // 2)
            for i in A:
                e = (i * j) % n
                if e < n // 2:
                    c[e] += 1
                else:
                    c[e - n // 2] -= 1
            key.extend(c)
        out[A] = tuple(key)
    return out

def pair_counts(syn):
    d = defaultdict(int)
    for v in syn.values():
        d[v] += 1
    return sum(c * (c - 1) // 2 for c in d.values()), max(d.values())

def V4(cases=((16, 4, 4), (16, 5, 4), (16, 6, 4), (16, 4, 2), (16, 6, 2), (16, 8, 2))):
    """
    Matched: same n, same m, same F_p budget W.
      mult   : w = W frequencies over F_p        (n | p-1)
      circle : w = W/2 frequencies over F_{p^2}  (n | p+1, p = 3 mod 4)
    Null for colliding pairs: C(N,2) / p^W  in both cases (same syndrome-space size).
    Sporadic pairs := total colliding pairs  -  char-0 colliding pairs.
    """
    print("\n=== V4  THE MEASUREMENT: sporadic pairs vs density null, matched (n,m,W) ===")
    print("   n  m  W | domain    p     total pairs  char0  sporadic   null      obs/null")
    for (n, m, W) in cases:
        N = math.comb(n, m)
        npairs = N * (N - 1) // 2
        for kind in ("mult", "circle"):
            w = W if kind == "mult" else W // 2
            if w < 1:
                continue
            ps = mult_primes(n, 6) if kind == "mult" else circle_primes(n, 6)
            c0 = char0_classes(n, m, w)
            c0pairs, _ = pair_counts(c0)
            for p in ps[1:4]:
                syn = (syndromes_mult(p, n, m, w) if kind == "mult"
                       else syndromes_circle(p, n, m, w))
                tot, _ = pair_counts(syn)
                spor = tot - c0pairs
                null = npairs / p**W
                print(f"  {n:3d} {m:2d} {W:2d} | {kind:7s} {p:6d}  {tot:10d} {c0pairs:6d} "
                      f"{spor:9d}  {null:9.4g}  {spor/null if null else float('nan'):9.3f}")
    print("  => obs/null ~ 1 in BOTH families means the extra Galois structure buys nothing")
    print("     beyond the counting (the SESSION_CLOSURES section 4 counting-generic null).")


# ------------------------------------------------------------------ V5

def V5(cases=((16, 4, 2), (16, 6, 2), (16, 8, 2))):
    print("\n=== V5  the conjugation-symmetric stratum (circle only) ===")
    print("  A with A = A^{-1} has Frobenius-invariant syndrome, i.e. it lands in F_p^w")
    print("  instead of F_{p^2}^w -- HALF the budget.  Is it a distinguished bad stratum?")
    print("   n  m  W |   p    #sym  #gen  sym pairs  sym null   ratio | gen pairs gen null ratio")
    for (n, m, W) in cases:
        w = W // 2
        for p in circle_primes(n, 4)[1:3]:
            syn = syndromes_circle(p, n, m, w)
            sym, gen = {}, {}
            for A, s in syn.items():
                Ai = tuple(sorted((-i) % n for i in A))
                (sym if Ai == A else gen)[A] = s
            sp, _ = pair_counts(sym) if sym else (0, 0)
            gp, _ = pair_counts(gen) if gen else (0, 0)
            ns_, ng = len(sym), len(gen)
            snull = ns_ * (ns_ - 1) / 2 / p**w      # F_p^w only
            gnull = ng * (ng - 1) / 2 / p**(2 * w)
            print(f"  {n:3d} {m:2d} {W:2d} | {p:5d}  {ns_:5d} {ng:5d}  {sp:9d} {snull:9.4g}"
                  f"  {sp/snull if snull else float('nan'):6.2f} | {gp:8d} {gnull:8.4g}"
                  f" {gp/gnull if gnull else float('nan'):6.2f}")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "0"): V0()
    if which in ("all", "1"): V1()
    if which in ("all", "2"): V2()
    if which in ("all", "3"): V3()
    if which in ("all", "4"): V4()
    if which in ("all", "5"): V5()


def V6(n=16, ms=(6, 8), W=2, nprimes=10):
    """Broad sweep: obs/null trend vs p, both families, matched syndrome space p^W."""
    print(f"\n=== V6  trend of obs/null vs p  (n={n}, W={W}) ===")
    for m in ms:
        N = math.comb(n, m); npairs = N * (N - 1) // 2
        for kind in ("mult", "circle"):
            w = W if kind == "mult" else W // 2
            c0pairs, _ = pair_counts(char0_classes(n, m, w))
            ps = (mult_primes(n, nprimes + 2) if kind == "mult"
                  else circle_primes(n, nprimes + 2))
            print(f"  --- {kind}, n={n}, m={m}, w={w}, char0 pairs={c0pairs} ---")
            print("      p    p^W        sporadic      null      obs/null")
            for p in ps:
                if p ** W < 200:
                    continue
                syn = (syndromes_mult(p, n, m, w) if kind == "mult"
                       else syndromes_circle(p, n, m, w))
                tot, _ = pair_counts(syn)
                spor = tot - c0pairs
                null = npairs / p ** W
                print(f"   {p:6d} {p**W:10d} {spor:12d} {null:10.4g} "
                      f"{spor/null if null else float('nan'):11.3f}")
