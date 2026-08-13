#!/usr/bin/env python3
r"""(A) THE FLAT-WEIGHT SUBPROBLEM, EXACTLY, AT LARGE n.
    (B) THE WEIGHTED TREE AUTOMATON: are the levels statistically INDEPENDENT?

(A) FLAT WEIGHT.  BALLPLUS sec 4 isolated the one hard class: count
        Z(n,p) = #{eps in {+-1}^L : sum_{i<L} eps_i w^i = 0 in F_p},  L = n/2,
w of exact order n = 2^b -- the "one point per antipodal pair" subsets with zero
sum, i.e. the MAXIMAL-ASYMMETRY cell, where the multiplicity weights are flat
and no height suppression is available.

One condition => the DP state is a single element of F_p, so the whole
distribution is computable in L*p steps.  That reaches n = 2048 (tower depth
b = 11 against the prize's 20) and exact counts of order 2^1024.

ALL ARITHMETIC HERE IS EXACT.  The decisive quantity is the size of
        D := Z*p - 2^L        (an exact integer;  err = D/p)
against the square-root-cancellation scale sqrt(p * 2^L).  Reported in BITS:
        excess := log2|D| - (L + log2 p)/2.
excess <= 0 means square-root cancellation or better -- transversality would
survive all the way down to main ~ 1, i.e. to r_E.  Growth with n means a floor.
(An earlier version of this script computed Z - 2^L/p in floating point; for
n >= 128 that is catastrophic cancellation and printed a meaningless 0.000.)

PRE-REGISTERED: the n = 32 Fourier measurement (TRANSVERSALITY_attack sec 3)
showed an additive floor, so I expect `excess` to GROW with n, not stay <= 0.

(B) AUTOMATON.  The coset DP generalises to r conditions with state in F_p^r.
The right question is NOT whether (exact - structured)/annealed multiplies --
that baseline mixes the two levels' very different structured populations (an
earlier draft did this and produced a spurious "excess" of 3.8x-5.9x).  The
right question is statistical INDEPENDENCE of the levels:
        corr := c_{12} * N_bg / (c_1 * c_2),
c_K = #{A in background : p_k(A) = 0 for k in K}.  corr = 1 says the level-0 and
level-1 conditions are independent events over the background -- the statistical
form of Theorem T's diagonalization.  Validated against brute force at n = 32.
"""
import math
import time
from collections import defaultdict
from itertools import combinations, product


def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


def gen(p, n):
    w = pow(primitive_root(p), (p - 1) // n, p)
    assert pow(w, n // 2, p) == p - 1
    return w


def log2int(x):
    """Exact-ish log2 of a big integer (no float overflow)."""
    x = abs(x)
    if x == 0:
        return float("-inf")
    b = x.bit_length()
    if b <= 53:
        return math.log2(x)
    return (b - 53) + math.log2(x >> (b - 53))


# ----------------------------------------------------------------- part A


def flat_weight_dist(n, p):
    w = gen(p, n)
    st = [0] * p
    st[0] = 1
    for i in range(n // 2):
        y = pow(w, i, p)
        new = [0] * p
        for j in range(p):
            v = st[j]
            if v:
                a = j + y
                if a >= p:
                    a -= p
                b = j - y
                if b < 0:
                    b += p
                new[a] += v
                new[b] += v
        st = new
    return st


def part_A():
    print("=" * 112)
    print("(A) FLAT-WEIGHT CELL, EXACT:  Z = #{eps in {+-1}^{n/2} : sum eps_i w^i = 0 mod p}")
    print("=" * 112)
    print(f"  {'n':>6} {'p':>7} {'L':>5} {'log2 main':>10} {'log2|D|':>9} {'sqrt scale':>10}"
          f" {'excess':>8} {'log2|D|/sqrt(L)':>15} {'D exactly':>26} {'D/(p-1)':>12}")
    cells = [(64, 193), (64, 641), (64, 12289), (64, 65537),
             (128, 257), (128, 769), (128, 12289),
             (256, 257), (256, 769), (256, 12289),
             (512, 12289), (1024, 12289), (2048, 12289)]
    for (n, p) in cells:
        if (p - 1) % n:
            continue
        t0 = time.time()
        d = flat_weight_dist(n, p)
        L = n // 2
        tot = 1 << L
        Z = d[0]
        D = Z * p - tot                      # exact integer;  err = D/p
        lp = math.log2(p)
        sq = (L + lp) / 2
        # mean over v != 0 is (tot - Z)/(p-1); compare exactly in logs
        dq = f"{D // (p - 1)}" if D % (p - 1) == 0 else "-"
        ds = str(D) if abs(D) < 10 ** 24 else f"{'+' if D > 0 else '-'}2^{log2int(D):.2f}"
        print(f"  {n:>6} {p:>7} {L:>5} {L - lp:>10.3f} {log2int(D):>9.3f} {sq:>10.3f}"
              f" {log2int(D) - sq:>8.2f} {log2int(D) / math.sqrt(L):>15.3f} {ds:>26} {dq:>12}")
    print("\n  D = Z*p - 2^L exactly;  sqrt scale = log2 sqrt(p*2^L);  excess = log2|D| - scale.")
    print("  excess <= 0 <=> square-root cancellation or better.  log2|D|/sqrt(L) tests the")
    print("  prediction |D| = exp(Theta(sqrt(L))) from  int_0^1 log|2 cos(pi x)| dx = 0")
    print("  (the Mahler measure of 1 + x is 1: the cosine product has ZERO exponential rate,")
    print("   so its fluctuation is exp(O(sqrt(L))) rather than exp(Theta(L))).")


# ----------------------------------------------------------------- part B


def moment_dists(M, bases, p):
    r = len(bases)
    dist = [defaultdict(int) for _ in range(M + 1)]
    dist[0][(0,) * r] = 1
    for j in range(M):
        vals = tuple(pow(b, j, p) for b in bases)
        for c in range(min(j, M - 1), -1, -1):
            if not dist[c]:
                continue
            tgt = dist[c + 1]
            for tup, cnt in dist[c].items():
                tgt[tuple((tup[q] + vals[q]) % p for q in range(r))] += cnt
    return dist


def ball_plus_count(n, s, p, ks):
    w = gen(p, n)
    M, N = 1 << s, n >> s
    r = len(ks)
    dist = moment_dists(M, [pow(w, (N * k) % (p - 1), p) for k in ks], p)
    total = 0
    for c in range(M + 1):
        alph = dist[c]
        if not alph:
            continue
        states = defaultdict(int)
        states[(0,) * r] = 1
        for i in range(N):
            mults = [pow(w, (i * k) % (p - 1), p) for k in ks]
            shifts = defaultdict(int)
            for tup, cnt in alph.items():
                shifts[tuple((mults[q] * tup[q]) % p for q in range(r))] += cnt
            new = defaultdict(int)
            for st, a in states.items():
                for sh, bcnt in shifts.items():
                    ns = tuple((st[q] + sh[q]) % p for q in range(r))
                    new[ns] += a * bcnt
            states = new
        total += states.get((0,) * r, 0)
    return total


def brute_check(n, s, p):
    """Independent brute force over the ball background (n = 32, s = 2 only)."""
    w = gen(p, n)
    M, N = 1 << s, n >> s
    dom = [pow(w, e, p) for e in range(n)]
    c1 = c2 = c12 = tot = 0
    for c in range(M + 1):
        subs = list(combinations(range(M), c))
        # local (p_1, p_2) contributions per coset i and chosen subset
        loc = []
        for i in range(N):
            row = []
            for S in subs:
                e = [dom[i + j * N] for j in S]
                row.append((sum(e) % p, sum(x * x % p for x in e) % p))
            loc.append(row)
        for choice in product(range(len(subs)), repeat=N):
            a = b = 0
            for i, ci in enumerate(choice):
                u, v = loc[i][ci]
                a += u
                b += v
            a %= p
            b %= p
            tot += 1
            if a == 0:
                c1 += 1
            if b == 0:
                c2 += 1
            if a == 0 and b == 0:
                c12 += 1
    return tot, c1, c2, c12


def part_B():
    print("\n" + "=" * 112)
    print("(B) AUTOMATON: are level-0 and level-1 conditions INDEPENDENT over the background?")
    print("=" * 112)
    print(f"  {'n':>4} {'p':>6} {'s':>2} {'N':>3} {'N_bg':>16} {'c1 (p_1=0)':>14}"
          f" {'c2 (p_2=0)':>14} {'c12':>12} {'indep pred':>12} {'corr':>7}")
    for (n, p, s) in [(32, 97, 2), (32, 193, 2), (32, 641, 2), (32, 97, 3), (32, 193, 3),
                      (64, 193, 2), (64, 641, 2), (64, 193, 3)]:
        if (p - 1) % n:
            continue
        M, N = 1 << s, n >> s
        nb = sum(math.comb(M, c) ** N for c in range(M + 1))
        c1 = ball_plus_count(n, s, p, [1])
        c2 = ball_plus_count(n, s, p, [2])
        c12 = ball_plus_count(n, s, p, [1, 2])
        pred = c1 * c2 / nb
        print(f"  {n:>4} {p:>6} {s:>2} {N:>3} {nb:>16} {c1:>14} {c2:>14} {c12:>12}"
              f" {pred:>12.1f} {c12 / pred:>7.4f}")
    print("\n  corr = c12 * N_bg / (c1 * c2).  corr = 1 <=> the two levels' conditions are")
    print("  independent events over the background (statistical form of Theorem T).")
    t, b1, b2, b12 = brute_check(32, 2, 97)
    d1 = ball_plus_count(32, 2, 97, [1])
    d2 = ball_plus_count(32, 2, 97, [2])
    d12 = ball_plus_count(32, 2, 97, [1, 2])
    ok = (b1, b2, b12) == (d1, d2, d12)
    print(f"\n  BRUTE-FORCE CHECK (n=32, s=2, p=97, {t} configurations enumerated):")
    print(f"    brute (c1,c2,c12) = ({b1},{b2},{b12});  DP = ({d1},{d2},{d12});"
          f"  {'MATCH' if ok else 'MISMATCH'}")


def main():
    part_A()
    part_B()


if __name__ == "__main__":
    main()
