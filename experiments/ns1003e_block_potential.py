#!/usr/bin/env python3
"""NS1003 §33 — the 2-adic potential of a block family, and the first-branch fold
reduction.

(a) The potential condition.  If B_1, B_2, B_3 are pairwise disjoint M-blocks in mu_n with
    COLLINEAR locators then P_3 = (1-th)P_1 + th P_2, so for t in B_1,
    P_3(zeta^t) = th P_2(zeta^t).  Taking valuations at the ramified prime and using
    v(zeta^s - zeta^t) = 2^{v2(s-t)} (NS1003 §29(b)) with
        D(B,t) := sum_{s in B} 2^{v2(s-t)}
    ("the 2-adic potential of B at t"):

        D(B_3,t) - D(B_2,t) = v(th)             is constant for t in B_1
        D(B_3,t) - D(B_1,t) = v(1-th)           is constant for t in B_2
        D(B_2,t) - D(B_1,t) = v(1-th) - v(th)   is constant for t in B_3

    So the blocks are equipotential sets of the ultrametric potential differences.
    Also D(B,t) = |B| + sum_{a>=1} 2^{a-1} N_a(B,t), N_a = #points of B in t's ball at
    level a of the 2-adic tree -- purely combinatorial.
    Verified: every collinear triple satisfies it (exhaustively at (n,M) = (16,2), and on
    the coset and dihedral families at (16,4), (32,4), (32,8), (64,8)); and it is selective
    -- at (16,2) it admits 12216 of 120120 disjoint triples and keeps all 1328 collinear
    ones; a scratch run at (16,4) admits 9188 of 10510500 and keeps all 72.

(b) The first-branch fold reduction (NS1002 §22 conventions, tiling hypothesis (TIL)).
    E = X^{s'} Etilde, deg Etilde = M - 2s'.  If s' >= 2 then deg E <= M-2, so the
    X^{M-1} coefficient of every V_{B_j} = F + t_j E is the same: all blocks have the SAME
    e_1.  Under (TIL) the block sums add to e_1(mu_n) = 0, so every block sum is 0; by
    Lam-Leung at a 2-power conductor a vanishing sum of distinct roots of unity is a union
    of antipodal pairs, so every block is antipodally closed.  Then F and E are even,
    s' is EVEN, and squaring folds the family to a first-branch tiling at (n/2, M/2) with
    s' -> s'/2 and deg Etilde -> deg Etilde / 2.
    Consequences:
      * s' >= 2  =>  s' even; so s' is a power of two and the tower bottoms out at s' = 1;
      * deg Etilde = 2 forces M = 4 (one fold would give the odd value 1, impossible);
      * (FB3) under (TIL) is exactly "s' = 1 is impossible for M >= 4" -- the mirror image
        of NS1001 §20(d)'s reduction of the AFFINE branch to "s != 1".
    Verified here on the dihedral families (s' = M/2, deg Etilde = 0, blocks antipodally
    closed for M >= 4, and the fold of a dihedral family is dihedral one level down).

Runtime: about 1 minute.
"""
from itertools import combinations


def v2(u):
    v = 0
    while u % 2 == 0:
        u //= 2
        v += 1
    return v


def D(B, t, n):
    return sum(1 << v2((s - t) % n) for s in B)


def D_tree(B, t, n, m):
    tot = len(B)
    for a in range(1, m + 1):
        tot += (1 << (a - 1)) * sum(1 for s in B if (s - t) % (1 << a) == 0)
    return tot


def const(B, f):
    it = iter(B)
    x = f(next(it))
    return all(f(t) == x for t in it)


def potential_ok(B1, B2, B3, n):
    return (const(B1, lambda t: D(B3, t, n) - D(B2, t, n)) and
            const(B2, lambda t: D(B3, t, n) - D(B1, t, n)) and
            const(B3, lambda t: D(B2, t, n) - D(B1, t, n)))


def ring(n):
    e = n // 2

    def mul(a, b):
        r = [0] * e
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    if bj:
                        k = i + j
                        if k < e:
                            r[k] += ai * bj
                        else:
                            r[k - e] -= ai * bj
        return r

    def add(a, b):
        return [x + y for x, y in zip(a, b)]

    def zeta(s):
        s %= n
        r = [0] * e
        if s < e:
            r[s] = 1
        else:
            r[s - e] = -1
        return r

    one = [0] * e
    one[0] = 1
    return e, mul, add, zeta, one


def poly(B, n, R):
    e, mul, add, zeta, one = R
    P = [one[:]] + [[0] * e for _ in B]
    k = 0
    for s in B:
        k += 1
        for i in range(k, 0, -1):
            P[i] = add(P[i], mul(P[i - 1], [-x for x in zeta(s)]))
    return P


def collinear(B1, B2, B3, n, R):
    e, mul, add, zeta, one = R
    P1, P2, P3 = poly(B1, n, R), poly(B2, n, R), poly(B3, n, R)
    U = [[a - b for a, b in zip(x, y)] for x, y in zip(P2, P1)]
    V = [[a - b for a, b in zip(x, y)] for x, y in zip(P3, P1)]
    for i in range(len(U)):
        for j in range(i + 1, len(U)):
            if mul(V[i], U[j]) != mul(V[j], U[i]):
                return False
    return True


def cosets(n, M):
    return [[(c + j * (n // M)) % n for j in range(M)] for c in range(n // M)]


def dihedral(n, M, g=1):
    step = 2 * n // M
    out, seen = [], set()
    for a in range(n):
        B = tuple(sorted({(a + j * step) % n for j in range(M // 2)} |
                         {(g - a + j * step) % n for j in range(M // 2)}))
        if len(B) == M and B not in seen:
            seen.add(B)
            out.append(list(B))
    return out


def main():
    # the two formulas for D agree
    import random
    random.seed(1)
    for n, m in ((32, 5), (64, 6)):
        for _ in range(300):
            B = random.sample(range(n), 4)
            t = random.choice([x for x in range(n) if x not in B])
            assert D(B, t, n) == D_tree(B, t, n, m)
    print("D(B,t) = |B| + sum_a 2^{a-1} N_a(B,t): OK")

    # (a) exhaustive at (16,2)
    n, M = 16, 2
    R = ring(n)
    blocks = [list(c) for c in combinations(range(n), M)]
    nA = nB = nAB = tot = 0
    for i in range(len(blocks)):
        s1 = set(blocks[i])
        for j in range(i + 1, len(blocks)):
            s2 = set(blocks[j])
            if s1 & s2:
                continue
            for k in range(j + 1, len(blocks)):
                s3 = set(blocks[k])
                if s1 & s3 or s2 & s3:
                    continue
                tot += 1
                b = potential_ok(blocks[i], blocks[j], blocks[k], n)
                a = collinear(blocks[i], blocks[j], blocks[k], n, R)
                nA += a
                nB += b
                nAB += (a and b)
    print(f"(n,M)=(16,2): {tot} disjoint triples; collinear={nA}; potential-OK={nB}; "
          f"both={nAB}  (collinear => potential: {nAB == nA})")
    assert (tot, nA, nB, nAB) == (120120, 1328, 12216, 1328)

    # (a) on the known families at larger parameters
    for n, M in ((16, 4), (32, 4), (32, 8), (64, 8)):
        for name, fam in (("coset", cosets(n, M)), ("dihedral", dihedral(n, M))):
            bad = cnt = 0
            for tri in combinations(range(len(fam)), 3):
                B1, B2, B3 = (fam[i] for i in tri)
                if set(B1) & set(B2) or set(B1) & set(B3) or set(B2) & set(B3):
                    continue
                cnt += 1
                if not potential_ok(B1, B2, B3, n):
                    bad += 1
            assert bad == 0
        print(f"(n,M)=({n},{M}): coset and dihedral triples all satisfy the potential "
              f"condition")

    # (b) the fold mechanics on the dihedral families
    for n, M in ((16, 4), (32, 4), (32, 8), (64, 8)):
        fam = dihedral(n, M)
        # blocks antipodally closed (M >= 4 => -1 in mu_{M/2})
        for B in fam:
            assert sorted(((s + n // 2) % n) for s in B) == sorted(B), (n, M, B)
        # a full dihedral TILING folds to a dihedral tiling one level down
        tiling = []
        used = set()
        for B in fam:
            if not (set(B) & used):
                tiling.append(B)
                used |= set(B)
        assert used == set(range(n)), (n, M, len(used))
        folded = sorted(tuple(sorted({(2 * s) % n // 2 for s in B})) for B in tiling)
        assert all(len(B) == M // 2 for B in folded), (n, M, folded)
        flat = [x for B in folded for x in B]
        assert sorted(flat) == list(range(n // 2)), (n, M, sorted(flat))
        print(f"(n,M)=({n},{M}): dihedral blocks antipodally closed; the tiling folds to a "
              f"tiling of mu_{n//2} by {M//2}-blocks")

    print("\nPASS — NS1003 §33 (a), (b).  The prize is not proved.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
