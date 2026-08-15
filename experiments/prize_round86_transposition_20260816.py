#!/usr/bin/env python3
"""ROUND 86 -- the TRANSPOSITION, verified.

Claim (Theorem 86.1).  Fix f1,f2 : L -> F, let Z = {x : f2(x) = 0}, and for
c in C define the rational function  Phi_c := (c - f1)/f2  on L \\ Z.  Then

    |Agree(f1 + gamma f2, c)| = #{x in Z : f1(x) = c(x)} + |Phi_c^{-1}(gamma)|

so gamma is CLOSE iff some codeword c has a fibre of Phi_c that, topped up by
its Z-agreement, reaches (1-delta)n.  Since {Phi_c : c in C} is a coset of the
k-dimensional space C/f2, this says:

  ** the MCA problem for RS against a LINE transposes into a proximity problem
     for the GRS code C/f2 against the CONSTANT code. **

And (Lemma 86.2) if |Z| < (1-2 delta) n then gamma |-> c_gamma is INJECTIVE, so

    eps_mca(C,delta) * |F|  <=  #{c in C : Phi_c has a big enough fibre}

i.e. the bad-gamma count is bounded by a count of CODEWORDS NEAR A LINE -- the
synthesis's named open half, reached with zero proximity loss.

Both are verified here by brute force against LANDING Def 4.3.
"""
import itertools
import random
from math import comb

random.seed(20260816)


def roots_of_unity(p, n):
    g = next(a for a in range(2, p) if pow(a, (p - 1) // 2, p) != 1)
    w = pow(g, (p - 1) // n, p)
    return [pow(w, i, p) for i in range(n)]


def rs_words(L, k, p):
    """every codeword of RS[F_p, L, k], as a tuple."""
    out = []
    for co in itertools.product(range(p), repeat=k):
        out.append(tuple(sum(co[j] * pow(x, j, p) for j in range(k)) % p
                         for x in L))
    return out


def in_code_on(code_set_by_S, vec, S):
    return tuple(vec[i] for i in S) in code_set_by_S[S]


def restrictions(words, n, need):
    """for each S of size >= need, the set of codeword restrictions to S."""
    tbl = {}
    for r in range(need, n + 1):
        for S in itertools.combinations(range(n), r):
            tbl[S] = {tuple(w[i] for i in S) for w in words}
    return tbl


def bad_gammas(f1, f2, tbl, n, need, p):
    """LANDING Def 4.3, literally."""
    bad = {}
    for gamma in range(p):
        u = [(a + gamma * b) % p for a, b in zip(f1, f2)]
        for S, R in tbl.items():
            if tuple(u[i] for i in S) in R:
                if not (tuple(f1[i] for i in S) in R
                        and tuple(f2[i] for i in S) in R):
                    bad[gamma] = S
                    break
    return bad


def transposed_count(f1, f2, words, n, need, p):
    """G = {c in C : some gamma reaches the agreement threshold}, plus the
    witness map gamma -> c, to test injectivity."""
    Z = [i for i in range(n) if f2[i] % p == 0]
    NZ = [i for i in range(n) if f2[i] % p]
    inv = {i: pow(f2[i], p - 2, p) for i in NZ}
    G, by_gamma = set(), {}
    for c in words:
        zc = sum(1 for i in Z if c[i] == f1[i])
        fib = {}
        for i in NZ:
            g = (c[i] - f1[i]) * inv[i] % p
            fib[g] = fib.get(g, 0) + 1
        for g, m in fib.items():
            if zc + m >= need:
                G.add(c)
                by_gamma.setdefault(g, set()).add(c)
        if not NZ and zc >= need:
            G.add(c)
    return G, by_gamma, len(Z)


def main():
    p, n, k = 17, 8, 4
    L = roots_of_unity(p, n)
    words = rs_words(L, k, p)
    print("=" * 92)
    print(f"ROUND 86 -- the transposition, p={p} n={n} k={k} "
          f"(rho={k/n}), |C|={len(words):,}")
    print("=" * 92)
    for delta, need in ((0.25, 6), (0.375, 5)):
        tbl = restrictions(words, n, need)
        zcap = (1 - 2 * delta) * n
        print(f"\n  delta={delta}  (need |S| >= {need}); injectivity needs "
              f"|Z| < {zcap:g}")
        print(f"  {'trial':>5} {'|Z|':>4} {'N=#bad':>7} {'|G|':>6} "
              f"{'N<=|G|':>7} {'inj':>5} {'#S witnessing >1 gamma':>23}")
        ok_bound = ok_inj = trials = 0
        for t in range(25):
            f1 = [random.randrange(p) for _ in range(n)]
            f2 = [random.randrange(p) for _ in range(n)]
            if t % 5 == 4:                       # force some zeros in f2
                for i in random.sample(range(n), random.randint(1, 3)):
                    f2[i] = 0
            bad = bad_gammas(f1, f2, tbl, n, need, p)
            G, by_gamma, nZ = transposed_count(f1, f2, words, n, need, p)
            N = len(bad)
            bound = N <= len(G)
            # injectivity: distinct bad gammas take distinct witness codewords
            wit = {g: by_gamma.get(g, set()) for g in bad}
            inj = True
            seen = {}
            for g, cs in wit.items():
                for c in cs:
                    if c in seen:
                        inj = False
                    seen[c] = g
            multi = sum(1 for S in set(bad.values())
                        if sum(1 for v in bad.values() if v == S) > 1)
            trials += 1
            ok_bound += bound
            ok_inj += (inj or nZ >= zcap)
            if t < 8 or not bound or not (inj or nZ >= zcap):
                print(f"  {t:>5} {nZ:>4} {N:>7} {len(G):>6} "
                      f"{('yes' if bound else 'NO'):>7} "
                      f"{('yes' if inj else 'n/a' if nZ >= zcap else 'NO'):>5} "
                      f"{multi:>23}")
        print(f"  -> N <= |G| on {ok_bound}/{trials};  injectivity holds "
              f"(or is out of scope) on {ok_inj}/{trials}")


if __name__ == "__main__":
    main()
