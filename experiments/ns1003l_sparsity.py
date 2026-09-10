#!/usr/bin/env python3
"""NS1003 §43 — the sparsity criterion: a record cannot vanish with too few terms.

Setting (NS1003 §42).  n = 2^m, zeta = zeta_n, D = 2^d, N = n/D, xi = zeta^D;
V_c = {(t-c)/D : t in T, t = c mod D} subset Z/N, all fold-injective, sum_c |V_c| = |T|.
Grouping the expansion of e_j(T) by the residue of the zeta-exponent mod D,

    e_j(T) = sum_{i<D} zeta^i C_i,   C_i = sum_{r in R_i} xi^{floor(<r>/D)} prod_c e_{r_c}(V_c),

    R_i = { r : sum_c r_c = j,  0 <= r_c <= |V_c|,  <r> := sum_c c r_c = i mod D }.

(SP)  If full safety holds at conductor N = n/D, every product in every R_i is a NONZERO
      element of the domain Z[xi].  Hence e_j(T) = 0 forces |R_i| != 1 for every i:

          a singleton fibre is an outright contradiction,
          a fibre of size 2 is a TWO-TERM relation -- exactly O026 §79's shape.

Depth 1 (D = 2, S/U the parity halves) makes R the interval r_1 in
[max(0,j-|S|), min(j,|U|)], split by parity, so |R| = nu + 1 with

          nu := min(j, |S|, |U|, |T|-j),

and (SP) reads  nu >= 3  -- which is safety(1) and safety(2) and their duals, with no
analysis at all, and §40(d)'s min(|S|,|U|) >= 3 for EVERY j.  Moreover nu = 3 makes BOTH
depth-1 equations two-term (O026 §60(b)'s pair equations) and nu = 4 makes exactly one of
them two-term (NS1003 §41(a)'s (Q_4), with (P_4) carrying three terms) -- so §41(a) is a
counting fact about compositions.

Maximal depth d = m-1 (N = 2, every |V_c| <= 1, every e_1(V_c) = +-1): the fibre over i is
the number of j-subsets of T with sum = i mod n/2, which is N_j(i) + N_j(i+n/2); balance
makes it 2 N_j(i).  So EVERY maximal-depth fibre is even -- the mod-2 shadow of §36, which
recovers NS1002 §28(b) (binom(k,j) even) by summing, and which §29(e) already showed to be
strictly weaker than the truth.

[X] SPARSITY ALONE IS NOT SUFFICIENT.  T = {0,1,2,3,4,5} in Z/16, j = 3: no depth has a
singleton fibre (the fibre sizes are 2,3 at depth 3 and larger below), yet e_3(T) != 0.
Measured here: at n = 16 every (T,j) has minimum fibre size <= 2, but a singleton is missing
for 3840 of 28432 pairs.

Scratch runs: scratchpad/sparse.py, sparse2.py, sparse3.py.

This harness validates §43.  It does NOT prove safety(j) and it does NOT prove the prize.
"""
import itertools
import random
from math import comb


# ------------------------------------------------------------ Z[zeta_n] = Z[z]/(z^{n/2}+1)
def mul(a, b, h):
    r = [0] * h
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    k = i + j
                    if k < h:
                        r[k] += x * y
                    else:
                        r[k - h] -= x * y
    return r


def mono(e, h, coef=1):
    e %= 2 * h
    s = coef
    if e >= h:
        e -= h
        s = -s
    r = [0] * h
    r[e] = s
    return r


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def sub(a, b):
    return [x - y for x, y in zip(a, b)]


def iszero(a):
    return all(x == 0 for x in a)


def erec(T, n):
    h = n // 2
    P = [[1] + [0] * (h - 1)]
    for t in T:
        z = mono(t, h)
        Q = [list(c) for c in P] + [[0] * h]
        for i, c in enumerate(P):
            Q[i + 1] = add(Q[i + 1], mul(c, z, h))
        P = Q
    return P


def parts(T, n, d):
    D = 1 << d
    N = n // D
    return [sorted(((t - c) // D) % N for t in T if t % D == c) for c in range(D)]


def compositions(j, D):
    if D == 1:
        yield (j,)
        return
    for first in range(j + 1):
        for rest in compositions(j - first, D - 1):
            yield (first,) + rest


def fibre_counts(prof, j, D):
    """counts[i] = |R_i|, by a DP over the classes (no enumeration)."""
    cur = [[0] * D for _ in range(j + 1)]
    cur[0][0] = 1
    for c, nc in enumerate(prof):
        if nc == 0:
            continue
        nxt = [[0] * D for _ in range(j + 1)]
        for x in range(j + 1):
            row = cur[x]
            if not any(row):
                continue
            for r in range(0, min(nc, j - x) + 1):
                sh = (c * r) % D
                tgt = nxt[x + r]
                for i in range(D):
                    v = row[i]
                    if v:
                        tgt[(i + sh) % D] += v
        cur = nxt
    return cur[j]


def foldinj_sets(n, minsize=1):
    h = n // 2
    for eps in itertools.product((None, 0, 1), repeat=h):
        T = [c + h * e for c, e in enumerate(eps) if e is not None]
        if len(T) >= minsize:
            yield T


def rnd_foldinj(n, p, rng):
    return [c + (n // 2) * rng.randint(0, 1) for c in range(n // 2) if rng.random() < p]


# --------------------------------------------------------------------------------- checks
def check_safety_base():
    """the induction base: full safety at conductors 4, 8, 16."""
    bad = tot = 0
    for n in (4, 8, 16):
        for V in foldinj_sets(n):
            E = erec(V, n)
            for r in range(1, len(V) + 1):
                tot += 1
                if iszero(E[r]):
                    bad += 1
    print(f"(A) safety base: {tot} records e_r(V), r <= |V|, over every fold-injective V at "
          f"n = 4, 8, 16 -- vanishing: {bad}")
    return bad


def check_fibre_is_term_count(rng):
    """|R_i| (DP) == #admissible compositions == #nonzero terms of C_i over Z[xi]."""
    bad = tot = 0
    for (n, d, j) in ((32, 1, 4), (32, 2, 4), (64, 2, 5), (64, 3, 6)):
        D = 1 << d
        N = n // D
        hN = N // 2
        for _ in range(15):
            T = sorted(rnd_foldinj(n, 0.45, rng))     # fold-injective, as (SP) requires
            if len(T) < j:
                continue
            V = parts(T, n, d)
            E = [erec(V[c], N) for c in range(D)]
            prof = [len(V[c]) for c in range(D)]
            cnt = fibre_counts(prof, j, D)
            direct = [0] * D
            nonzero = [0] * D
            for r in compositions(j, D):
                if any(r[c] > prof[c] for c in range(D)):
                    continue
                direct[sum(c * r[c] for c in range(D)) % D] += 1
                term = [1] + [0] * (hN - 1)
                for c in range(D):
                    term = mul(term, E[c][r[c]], hN)
                if not iszero(term):
                    nonzero[sum(c * r[c] for c in range(D)) % D] += 1
            tot += 1
            if cnt != direct or direct != nonzero:
                bad += 1
    print(f"(B) |R_i| = #admissible compositions = #nonzero terms of C_i : {tot} tests, {bad} failures")
    return bad


def check_depth1(rng):
    """|R| = nu + 1 with nu = min(j,|S|,|U|,k-j); and the two-term corollary."""
    bad = tot = 0
    both = one = neither = 0
    for _ in range(4000):
        a = rng.randint(0, 12)
        b = rng.randint(0, 12)
        k = a + b
        if k < 1:
            continue
        for j in range(0, k + 1):
            cnt = fibre_counts([a, b], j, 2)
            nu = min(j, a, b, k - j)
            tot += 1
            if sum(cnt) != nu + 1:
                bad += 1
            twos = sum(1 for v in cnt if v == 2)
            if nu == 3 and twos != 2:
                bad += 1
            if nu == 4 and twos != 1:
                bad += 1
            if nu == 3:
                both += 1
            elif nu == 4:
                one += 1
            elif nu >= 5:
                neither += 1
    print(f"(C) depth 1: |R| = min(j,|S|,|U|,k-j) + 1, and nu = 3 => both equations two-term, "
          f"nu = 4 => exactly one : {tot} tests, {bad} failures")
    print(f"    (nu = 3 in {both} cases, nu = 4 in {one}, nu >= 5 in {neither})")
    return bad


def minfibre(T, n, j):
    m = n.bit_length() - 1
    best = 10 ** 9
    for d in range(1, m):
        D = 1 << d
        prof = [0] * D
        for t in T:
            prof[t % D] += 1
        c = fibre_counts(prof, j, D)
        mn = min([v for v in c if v > 0], default=10 ** 9)
        best = min(best, mn)
    return best


def check_completeness():
    """n = 16 exhaustive: how far does (SP) reach?"""
    hist = {}
    for T in foldinj_sets(16, 2):
        for j in range(1, len(T)):
            hist[min(minfibre(T, 16, j), 4)] = hist.get(min(minfibre(T, 16, j), 4), 0) + 1
    tot = sum(hist.values())
    print(f"(D) n = 16 exhaustive, {tot} pairs (T, j): minimum fibre size over all depths "
          f"{dict(sorted(hist.items()))}")
    assert 3 not in hist and 4 not in hist, "min fibre size >= 3 found at n = 16"
    # the witness: no singleton anywhere, yet e_3 != 0
    W = [0, 1, 2, 3, 4, 5]
    sizes = {}
    for d in (1, 2, 3):
        D = 1 << d
        prof = [0] * D
        for t in W:
            prof[t % D] += 1
        sizes[d] = sorted(v for v in fibre_counts(prof, 3, D) if v > 0)
    e3 = erec(W, 16)[3]
    print(f"(D') [X] witness T = {W} in Z/16, j = 3: nonempty fibre sizes by depth {sizes}, "
          f"no singleton anywhere -- yet e_3(T) != 0 is {not iszero(e3)}")
    assert not iszero(e3) and all(1 not in v for v in sizes.values())
    return 0


def check_maxdepth():
    """max depth: every fibre even (= the mod-2 shadow); recovers binom(k,j) even."""
    bad = tot = 0
    odd_seen = 0
    for n in (8, 16):
        h = n // 2
        for T in foldinj_sets(n, 2):
            k = len(T)
            E = erec(T, n)
            for j in range(1, k + 1):
                # fibre sizes mod n/2 = the mod-2 shadow of e_j
                cnt = [0] * h
                for S in itertools.combinations(T, j):
                    cnt[sum(S) % h] += 1
                shadow = [c % 2 for c in cnt]
                direct = [x % 2 for x in E[j]]
                tot += 1
                if shadow != direct:
                    bad += 1
                if any(shadow):
                    odd_seen += 1
                if iszero(E[j]) and any(shadow):
                    bad += 1                      # balance must make every fibre even
                if iszero(E[j]) and comb(k, j) % 2:
                    bad += 1                      # NS1002 §28(b)
    print(f"(E) max depth: fibre parities = e_j mod 2 in F_2[Z/(n/2)]; balance forces every "
          f"fibre even : {tot} tests, {bad} failures ({odd_seen} certified nonzero by parity alone)")
    return bad


def check_sample32(rng):
    hist = {}
    for _ in range(400):
        T = rnd_foldinj(32, 0.5, rng)
        for j in range(1, len(T)):
            hist[min(minfibre(T, 32, j), 4)] = hist.get(min(minfibre(T, 32, j), 4), 0) + 1
    tot = sum(hist.values())
    hard = hist.get(3, 0) + hist.get(4, 0)
    print(f"(F) n = 32 sampled, {tot} pairs: minimum fibre size {dict(sorted(hist.items()))} "
          f"-- {hard} pairs ({100*hard/tot:.1f}%) reach neither a singleton nor a two-term fibre")
    return 0


def check_affine_invariance(rng):
    """t -> u t + s  sends the class c to u c + s and <r> to u <r> + s j, an affine bijection
    of Z/D: the fibre-SIZE multiset at every depth is an exact affine invariant."""
    bad = tot = 0
    for n in (32, 64):
        m = n.bit_length() - 1
        for _ in range(25):
            T = rnd_foldinj(n, 0.5, rng)
            if len(T) < 4:
                continue
            for j in (2, 3, 4, 5):
                if j > len(T):
                    continue
                for d in range(1, m):
                    D = 1 << d
                    base = None
                    for u in (1, 3, 5, 7, n - 1):
                        for sft in (0, 1, 2, 5):
                            prof = [0] * D
                            for t in T:
                                prof[(u * t + sft) % n % D] += 1
                            sizes = sorted(v for v in fibre_counts(prof, j, D) if v > 0)
                            if base is None:
                                base = sizes
                            else:
                                tot += 1
                                if sizes != base:
                                    bad += 1
    print(f"(G) the fibre-size multiset is an exact affine invariant : {tot} tests, {bad} failures")
    return bad


def check_trend(rng):
    """how far (SP) reaches as the conductor grows."""
    rows = []
    for n, nsets, p in ((16, None, None), (32, 400, 0.5), (64, 60, 0.5)):
        hist = {}
        src = foldinj_sets(16, 2) if n == 16 else (rnd_foldinj(n, p, rng) for _ in range(nsets))
        for T in src:
            for j in range(1, len(T)):
                hist[min(minfibre(T, n, j), 4)] = hist.get(min(minfibre(T, n, j), 4), 0) + 1
        tot = sum(hist.values())
        reach = (hist.get(1, 0) + hist.get(2, 0)) / tot
        rows.append((n, tot, hist.get(1, 0), hist.get(2, 0), hist.get(3, 0) + hist.get(4, 0), reach))
    print("(H) reach of (SP) against the conductor:")
    print(f"    {'n':>5} {'pairs':>8} {'singleton':>10} {'two-term':>9} {'>=3':>7} {'reach':>8}")
    for n, tot, a, b, c, r in rows:
        print(f"    {n:>5} {tot:>8} {a:>10} {b:>9} {c:>7} {100*r:>7.1f}%")
    assert rows[0][5] == 1.0 and rows[-1][5] < 0.75, "expected the reach to decay with n"
    return 0


def main():
    rng = random.Random(20260907)
    bad = 0
    bad += check_safety_base()
    bad += check_fibre_is_term_count(rng)
    bad += check_depth1(rng)
    bad += check_maxdepth()
    bad += check_completeness()
    bad += check_affine_invariance(rng)
    bad += check_trend(rng)
    assert bad == 0, f"{bad} failures"
    print("\nPASS — NS1003 §43.  (SP) is exact: a singleton fibre contradicts e_j(T) = 0 outright and a\n"
          "two-element fibre is O026 §79's two-term relation.  Depth 1 alone gives\n"
          "min(j, |S|, |U|, |T|-j) >= 3 -- safety(1), safety(2) and their duals with no analysis --\n"
          "and explains why j = 3 has two two-term equations and j = 4 only one.  But [X] sparsity is\n"
          "NOT sufficient: T = {0,...,5} in Z/16 with j = 3 has no singleton fibre at any depth, and at\n"
          "n = 32 a few percent of pairs reach no fibre smaller than 3.  The keystone is reduced to the\n"
          "two-term case, not closed -- and its reach DECAYS with the conductor.  The prize is not proved.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
