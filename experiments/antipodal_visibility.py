#!/usr/bin/env python3
"""M3 'visibility' falsification probe for condensate-certified FRI.

See notes/direction_condensate_certified_fri.md for the direction and the
registered predictions V1-V4. Question: do above-Johnson lists BEYOND the
trivial partition floor force antipodal/fold-persistent structure, or can an
adversary build large-list words that look like gas (high fold distance,
unpaired error geometry)?

RS[F_97, mu_16, k=2]; exact list counts via pair-interpolation (every codeword
with agr >= 2 is found; keys deduped by first two evaluations, valid since two
distinct lines agree on <= 1 point).
"""

import itertools
import random

import numpy as np

P, N, K = 97, 16, 2
T_MAIN, T_CTRL = 5, 6  # above-Johnson main threshold; below-Johnson control
rng = random.Random(13)


def primitive_root(p):
    fac, n, q = [], p - 1, 2
    while q * q <= n:
        if n % q == 0:
            fac.append(q)
            while n % q == 0:
                n //= q
        q += 1
    if n > 1:
        fac.append(n)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g


G = primitive_root(P)
ZETA = pow(G, (P - 1) // N, P)
X = [pow(ZETA, i, P) for i in range(N)]          # mu_16, index i -> zeta^i
assert pow(ZETA, N // 2, P) == P - 1              # zeta^8 = -1: pair (i, i+8)
MU8 = {i for i in range(N) if i % 2 == 0}         # positions in mu_8 (squares)
INV2 = pow(2, -1, P)
INVX = [pow(x, -1, P) for x in X]

# interpolation tensors: for each position pair (i,j), E[(i,j)][m,:] maps
# (f_i, f_j) -> eval at x_m of the unique line through the two points
PAIRS = list(itertools.combinations(range(N), 2))
E = np.zeros((len(PAIRS), N, 2), dtype=np.int64)
IDX = np.array(PAIRS)
for s, (i, j) in enumerate(PAIRS):
    inv = pow((X[i] - X[j]) % P, -1, P)
    for m in range(N):
        E[s, m, 0] = (X[m] - X[j]) * inv % P
        E[s, m, 1] = -(X[m] - X[i]) * inv % P
GAMMAS = [rng.randrange(P) for _ in range(16)]


def list_words(f, t):
    """All distinct codewords (as eval tuples) with agreement >= t."""
    fv = np.asarray(f, dtype=np.int64)
    vals = fv[IDX]                                # (S, 2)
    evals = np.einsum("smk,sk->sm", E, vals) % P  # (S, N)
    agr = (evals == fv).sum(axis=1)
    out = {}
    for s in np.nonzero(agr >= t)[0]:
        out[(evals[s, 0], evals[s, 1])] = evals[s]
    return list(out.values())


def d_fold(f):
    """Mean over gamma of relative distance of folded word to folded code
    (k=2 folds to constants on mu_8)."""
    fe = [(f[j] + f[j + 8]) * INV2 % P for j in range(8)]
    fo = [(f[j] - f[j + 8]) * INV2 * INVX[j] % P for j in range(8)]
    tot = 0
    for g in GAMMAS:
        vals = [(fe[j] + g * fo[j]) % P for j in range(8)]
        tot += 8 - max(vals.count(v) for v in set(vals))
    return tot / (len(GAMMAS) * 8)


def err_geometry(f, cw):
    """(paired fraction, mu_8 fraction) of the disagreement set with cw."""
    Epos = [i for i in range(N) if f[i] != cw[i]]
    if not Epos:
        return 1.0, 1.0
    es = set(Epos)
    paired = sum(1 for i in Epos if (i + 8) % N in es) / len(Epos)
    sub = sum(1 for i in Epos if i in MU8) / len(Epos)
    return paired, sub


def stats(f, t=T_MAIN):
    lst = list_words(f, t)
    L = len(lst)
    geo = [err_geometry(f, c) for c in lst] or [(float("nan"),) * 2]
    return L, d_fold(f), max(g[0] for g in geo), max(g[1] for g in geo)


def rand_line():
    a, b = rng.randrange(P), rng.randrange(P)
    return [(a + b * x) % P for x in X]


def with_error(c, support, vals=None):
    f = list(c)
    for i in support:
        f[i] = (f[i] + (rng.randrange(1, P) if vals is None else vals)) % P
    return f


def family(name, gen, n, t=T_MAIN):
    rows = [stats(gen(), t) for _ in range(n)]
    Ls = [r[0] for r in rows]
    hi = [r for r in rows if r[0] >= 3]
    print(f"{name:26s} n={n:5d}  L: max={max(Ls)} mean={np.mean(Ls):.2f} "
          f"P(L>=3)={np.mean([l >= 3 for l in Ls]):.3f} | "
          f"D_fold mean={np.mean([r[1] for r in rows]):.3f}"
          + (f" | L>=3: D_fold={np.mean([r[1] for r in hi]):.3f} "
             f"paired={np.nanmean([r[2] for r in hi]):.2f} "
             f"sub={np.nanmean([r[3] for r in hi]):.2f}" if hi else ""))
    return rows


def gen_random():
    return [rng.randrange(P) for _ in range(N)]


def gen_gas():
    return with_error(rand_line(), rng.sample(range(N), 11))


def gen_sub8():
    return with_error(rand_line(), list(MU8))


def gen_sub11():
    extra = rng.sample([i for i in range(N) if i not in MU8], 3)
    return with_error(rand_line(), list(MU8) + extra)


def gen_paired():
    ps = rng.sample(range(8), 5)
    sup = [i for pr in ps for i in (pr, pr + 8)] + [rng.choice(
        [i for i in range(N) if i % 8 not in ps])]
    return with_error(rand_line(), sup)


def gen_minpaired():
    # wt 11 with the minimum forced pairing: 8 singles (one per pair) + 3 mates
    singles = [pr + 8 * rng.randrange(2) for pr in range(8)]
    mates = [(i + 8) % N for i in rng.sample(singles, 3)]
    return with_error(rand_line(), singles + mates)


def gen_split3(paired):
    c = [rand_line() for _ in range(3)]
    if paired:
        prs = rng.sample(range(8), 8)
        blocks = [prs[:3], prs[3:5], prs[5:8]]  # 6+4+6? -> fix to 6+5+5 below
        pos = [[i for pr in b for i in (pr, pr + 8)] for b in blocks]
        pos[1].append(pos[2].pop())             # 6+5+5
    else:
        perm = rng.sample(range(N), N)
        pos = [perm[:6], perm[6:11], perm[11:]]
    f = [0] * N
    for cw, ps in zip(c, pos):
        for i in ps:
            f[i] = cw[i]
    return f


def climb(seed_words, steps, joint):
    """Hill-climb: maximize L (joint=False) or (L, D_fold) lex (joint=True)."""
    best = None
    for f in seed_words:
        s = stats(f)
        key = (s[0], s[1]) if joint else (s[0],)
        if best is None or key > best[0]:
            best = (key, list(f), s)
    for _ in range(steps):
        f = list(best[1])
        for _ in range(rng.choice([1, 1, 2])):
            f[rng.randrange(N)] = rng.randrange(P)
        s = stats(f)
        key = (s[0], s[1]) if joint else (s[0],)
        if key >= best[0]:
            best = (key, f, s)
    return best


def main():
    print(f"RS[F_{P}, mu_{N}, k={K}], t={T_MAIN} (above Johnson; "
          f"floor(n/t)={N // T_MAIN}), control t={T_CTRL}")
    pool = []
    pool += family("random", gen_random, 4000)
    pool += family("gas wt11", gen_gas, 3000)
    pool += family("subgroup mu8 wt8", gen_sub8, 2000)
    pool += family("subgroup mu8+3 wt11", gen_sub11, 2000)
    pool += family("paired 5pr+1 wt11", gen_paired, 2000)
    pool += family("min-paired wt11", gen_minpaired, 2000)
    sp = [gen_split3(False) for _ in range(2000)]
    su = [stats(f) for f in sp]
    print(f"{'split3 unpaired':26s} n=2000   L: max={max(r[0] for r in su)} "
          f"mean={np.mean([r[0] for r in su]):.2f} | "
          f"D_fold@L>=3={np.mean([r[1] for r in su if r[0] >= 3]):.3f} "
          f"paired@L>=3={np.nanmean([r[2] for r in su if r[0] >= 3]):.2f}")
    sq = [stats(gen_split3(True)) for _ in range(2000)]
    print(f"{'split3 paired':26s} n=2000   L: max={max(r[0] for r in sq)} "
          f"mean={np.mean([r[0] for r in sq]):.2f} | "
          f"D_fold@L>=3={np.mean([r[1] for r in sq if r[0] >= 3]):.3f}")

    seeds = [gen_split3(False) for _ in range(50)] + \
            [gen_sub11() for _ in range(50)] + [gen_paired() for _ in range(50)]
    bl = climb(seeds, 6000, joint=False)
    print(f"climb max-L:        L={bl[2][0]} D_fold={bl[2][1]:.3f} "
          f"paired={bl[2][2]:.2f} sub={bl[2][3]:.2f}")
    bj = climb(seeds, 6000, joint=True)
    print(f"climb max-(L,Dfold): L={bj[2][0]} D_fold={bj[2][1]:.3f} "
          f"paired={bj[2][2]:.2f} sub={bj[2][3]:.2f}")

    # Pareto: for each achieved L >= 3, the max-D_fold word seen anywhere
    print("\nPareto (max D_fold at each L>=3, all families + climbs):")
    allrows = pool + su + sq + [bl[2], bj[2]]
    for Lv in sorted({r[0] for r in allrows if r[0] >= 3}):
        sel = [r for r in allrows if r[0] == Lv]
        top = max(sel, key=lambda r: r[1])
        print(f"  L={Lv}: n={len(sel):5d}  max D_fold={top[1]:.3f} "
          f"(paired={top[2]:.2f}, sub={top[3]:.2f})")


if __name__ == "__main__":
    main()
