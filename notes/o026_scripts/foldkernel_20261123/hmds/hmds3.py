"""Smooth-domain higher-order MDS, first case l = 3: triple intersections of secant planes.

Pi_E = span{h_x : x in E}, h_x = (x, x^2, ..., x^D) in F_p^D. For |E1| = |E2| = |E3| = e <= D,
dim(Pi_1 ∩ Pi_2 ∩ Pi_3) = 3e - rank [[B1, -B2, 0], [B1, 0, -B3]].
Defect = dim on mu_N minus the generic dimension (max over random domains, index-wise). Defect triples are classified:
common involution of D_N (rotation by -1, reflections x -> zeta^t/x) preserving all three supports; all three unions
of mu_2-cosets; or none (sporadic).
usage: python3 hmds3.py N D e p mode   (mode = all | sample:K)
"""
import sys, itertools, random
from collections import Counter


def rank_mod(rows, p):
    M = [r[:] for r in rows]; rk = 0; ncol = len(M[0]) if M else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(M)) if M[i][c] % p), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        iv = pow(M[rk][c], p - 2, p); M[rk] = [v * iv % p for v in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f = M[i][c]; M[i] = [(a - f * b) % p for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk


def tri_dim(H, E1, E2, E3, p):
    D = len(H[0]); e1, e2, e3 = len(E1), len(E2), len(E3)
    rows = []
    for r in range(D):
        rows.append([H[x][r] for x in E1] + [(-H[x][r]) % p for x in E2] + [0] * e3)
    for r in range(D):
        rows.append([H[x][r] for x in E1] + [0] * e2 + [(-H[x][r]) % p for x in E3])
    return e1 + e2 + e3 - rank_mod(rows, p)


def cols(dom, D, p):
    return [[pow(x, j, p) for j in range(1, D + 1)] for x in dom]


def main():
    N, D, e, p = map(int, sys.argv[1:5]); mode = sys.argv[5]
    g = next(g for g in range(2, p) if pow(pow(g, (p - 1) // N, p), N // 2, p) == p - 1)
    w = pow(g, (p - 1) // N, p)
    smooth = [pow(w, i, p) for i in range(N)]
    rng = random.Random(4)
    randoms = [rng.sample(range(1, p), N) for _ in range(3)]
    Hs = cols(smooth, D, p); Hr = [cols(d, D, p) for d in randoms]
    subs = list(itertools.combinations(range(N), e))
    if mode == 'all':
        triples = itertools.combinations(range(len(subs)), 3)
    else:
        K = int(mode.split(':')[1])
        triples = (tuple(sorted(rng.sample(range(len(subs)), 3))) for _ in range(K))
    invols = [('rot', lambda i: (i + N // 2) % N)] + [(f'ref{t}', (lambda t: (lambda i: (t - i) % N))(t)) for t in range(N)]

    def stable(S, f): return set(map(f, S)) == set(S)

    stats = Counter(); examples = []
    total = 0
    for a, b, c in triples:
        E1, E2, E3 = subs[a], subs[b], subs[c]
        ds = tri_dim(Hs, E1, E2, E3, p)
        dg = max(tri_dim(H, E1, E2, E3, p) for H in Hr)
        total += 1
        if ds > dg:
            com = [name for name, f in invols if all(stable(E, f) for E in (E1, E2, E3))]
            cos = all(stable(E, invols[0][1]) for E in (E1, E2, E3))
            kind = 'common-involution' if com else 'sporadic'
            stats[(ds - dg, kind)] += 1
            if len(examples) < 6:
                examples.append((E1, E2, E3, ds, dg, com))
        else:
            stats[(0, 'none')] += 1
    print(f"N={N} D={D} e={e} p={p} triples={total} defect counts: {dict(sorted(stats.items()))}")
    for ex in examples:
        print("   example", ex)


if __name__ == '__main__':
    main()
