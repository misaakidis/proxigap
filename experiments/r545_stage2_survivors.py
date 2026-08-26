#!/usr/bin/env python3
"""R545 stage 2 — realize or refute the (6,3) survivor matchings.

A survivor matching M imposes the linear system  <chi_A - chi_B, x> == h (mod 2h)
for its 10 matched pairs.  Realizing it with DISTINCT, PAIR-FREE addresses x in Z/2h
constructs a pair-free 6-set with e_3(U) = 0 (the matching realizes the antipodal
pairing of the 3-subset-sum distribution).  If no survivor is realizable at any h,
the (6,3) cell is closed by the syzygy calculus + this finite check per h.

Procedure: canonicalize survivors under S_6; for each representative and each
n in {32, 64, 128, 256}: parametrize all solutions via Smith normal form (exact,
2-adic), test distinctness + pair-freeness; verify any hit exactly in Z[zeta_n].
"""
import sys
from itertools import combinations, permutations, product

from r545_syzygy_calculus import snf, mat_vec, MatchingTester, perfect_matchings


def survivors_63():
    m, j = 6, 3
    verts = [frozenset(s) for s in combinations(range(m), j)]

    def allowed(v):
        return [u for u in verts if u != v and len(u & v) <= j - 2]

    out = []
    for M in perfect_matchings(verts, allowed):
        if MatchingTester(M, m).verdict() is None:
            out.append(M)
    return out


def canon(M, m=6):
    """Canonical form of a matching under S_m."""
    best = None
    pairs = [(tuple(sorted(A)), tuple(sorted(B))) for A, B in M]
    for perm in permutations(range(m)):
        img = sorted(
            tuple(sorted((tuple(sorted(perm[a] for a in A)),
                          tuple(sorted(perm[b] for b in B)))))
            for A, B in pairs
        )
        key = tuple(img)
        if best is None or key < best:
            best = key
    return best


def solve_system(M, n, cap=2_000_000):
    """All x in (Z/n)^6 with <chi_A - chi_B, x> == h (mod n) per matched pair.
    Returns (list of solutions (may be capped), capped_flag)."""
    h = n // 2
    m = 6
    rows = []
    for A, B in M:
        v = [0] * m
        for a in A:
            v[a] += 1
        for b in B:
            v[b] -= 1
        rows.append(v)
    k = len(rows)
    D, U, W = snf([row[:] for row in rows])   # U * A * W = D, A is k x m
    rank = sum(1 for i in range(min(k, m)) if D[i][i] != 0)
    b = mat_vec(U, [h] * k)                    # transformed RHS
    # rows beyond rank: consistency  0 == b_i (mod n)
    for i in range(rank, k):
        if b[i] % n != 0:
            return [], False
    # coordinate solutions for y (x = W y), y_i mod n
    coord_sets = []
    for i in range(m):
        if i < rank:
            d = D[i][i]
            import math
            g = math.gcd(d, n)
            if b[i] % g != 0:
                return [], False
            n_g = n // g
            y0 = ((b[i] // g) * pow(d // g, -1, n_g)) % n_g
            coord_sets.append([y0 + t * n_g for t in range(g)])
        else:
            coord_sets.append(list(range(n)))
    total = 1
    for cs in coord_sets:
        total *= len(cs)
    capped = total > cap
    sols = []
    count = 0
    for y in product(*coord_sets):
        count += 1
        if count > cap:
            break
        x = [v % n for v in mat_vec(W, list(y))]
        sols.append(x)
    return sols, capped


def valid_config(x, n):
    h = n // 2
    if len(set(x)) != 6:
        return False
    s = set(x)
    return all((c + h) % n not in s for c in x)


def e3_exact(addrs, n):
    """e_3 of {zeta^a} in Z[x]/(x^{n/2}+1); returns the coefficient vector."""
    h = n // 2
    p = [[0] * h for _ in range(4)]
    p[0][0] = 1

    def mms(c, vec, out):   # out -= x^c * vec
        c %= n
        s = -1
        if c >= h:
            c -= h
            s = 1
        for i in range(h):
            if vec[i]:
                jj = i + c
                if jj < h:
                    out[jj] += s * vec[i]
                else:
                    out[jj - h] -= s * vec[i]

    cnt = 0
    for a in addrs:
        cnt += 1
        for jj in range(min(cnt, 3), 0, -1):
            mms(a, p[jj - 1], p[jj])
    return p[3]


if __name__ == "__main__":
    print("collecting (6,3) survivors ...")
    surv = survivors_63()
    print(f"{len(surv)} survivors")
    reps = {}
    for M in surv:
        c = canon(M)
        reps.setdefault(c, M)
    print(f"{len(reps)} orbit representatives under S_6")

    ns = [int(a) for a in sys.argv[1:]] or [32, 64, 128, 256]
    for n in ns:
        found = []
        n_sols = 0
        any_capped = False
        for c, M in reps.items():
            sols, capped = solve_system(M, n)
            any_capped |= capped
            n_sols += len(sols)
            for x in sols:
                if valid_config(x, n):
                    found.append((x, M))
        print(f"n={n}: {n_sols} raw solutions over {len(reps)} reps"
              f"{' (CAPPED)' if any_capped else ''}; "
              f"valid pair-free configs: {len(found)}")
        for x, M in found[:3]:
            v = e3_exact(x, n)
            print(f"   candidate U={sorted(x)}  e_3 zero: {all(t == 0 for t in v)}")
