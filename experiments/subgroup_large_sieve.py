#!/usr/bin/env python3
"""The subgroup large sieve, measured -- and a correction to which inequality is actually missing.

I named the missing input last round as a large sieve for the Mellin transforms T_j themselves:

        Sum_{j in H^perp} | Sum_xi a_xi T_j(xi) |^2   <<   Delta * Sum_xi |a_xi|^2 .

THAT INEQUALITY IS AN IDENTITY, AND IT IS VACUOUS.  Directly,

        Sum_xi T_j(xi) conj(T_j'(xi))
              =  Sum_{a,b} rho^j(a) rho^{-j'}(b) Sum_xi e_p(xi_1(a-b) + xi_2(a^2-b^2))
              =  p^2 Sum_{a=b} rho^{j-j'}(a)  =  p^2 (p-1) delta_{j,j'} ,

so the twist channels are EXACTLY ORTHOGONAL in L^2(xi) and the sharp constant is p^2(p-1) with
no arithmetic input at all. A large sieve for the T_j cannot be the missing ingredient because
there is nothing to prove.

WHAT IS ACTUALLY MISSING is the same statement one tensor power up. Writing
P^k = d^{-k} Sum_J m(J) P_J with P_J = prod_{i} T_{J_i} over multisets J,

        p^2 R_k  =  d^{-2k} * c* G c ,     c_J = m(J),   G(J;K) = Sum_xi P_J conj(P_K) = p^2 F(J;K),

so  R_k <= d^{-2k} lambda_max(G) Sum_J m(J)^2 / p^2 , and since Sum_J m(J)^2 ~ k! d^k and the
target is R_k ~ k! n^k = k! ((p-1)/d)^k, what (V) needs is exactly

        lambda_max(G)  ~  p^2 (p-1)^k        =  the size of a DIAGONAL entry G(J;J), J != 0.

>>> (V) is ALMOST-ORTHOGONALITY OF THE k-FOLD TWIST PRODUCTS: the Gram's operator norm must be
>>> comparable to its own diagonal, once the trivial twist J = 0 (which carries the annealed main
>>> term, G(0;0) ~ p^{2k}) is separated off.

This script measures lambda_max(G) and lambda_max(G') (G with the trivial multiset removed)
against the diagonal, and tracks how the ratio degrades as d grows toward sqrt p -- which is the
quantitative form of "the subgroup large sieve at index p^{1/2-eps}".

Usage:
    python3 experiments/subgroup_large_sieve.py --k 3 --d 3 4 5 6 8 --pmax 900
"""

import argparse
import itertools
import math
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from sa_twist_decomposition import isprime, primitive_root, twist_gram      # noqa: E402


def orthogonality_check(p, d):
    """Verify Sum_xi T_j conj(T_j') = p^2 (p-1) delta -- the k = 1 case, an identity."""
    mss, G, mult = twist_gram(p, d, 1)
    G = G * p ** 2                                    # twist_gram divides by p^2
    off = max(abs(G[i, l]) for i in range(len(mss)) for l in range(len(mss)) if i != l)
    diag = min(abs(G[i, i]) for i in range(len(mss)))
    return float(diag), float(off), p ** 2 * (p - 1)


def run(ks, ds, pmax, ratio=1.5):
    print("=" * 106)
    print("Subgroup large sieve.  k=1: exact orthogonality (identity, no content).")
    print("k>=2: lambda_max of the k-fold product Gram vs its diagonal -- THIS is what (V) needs.")
    print("=" * 106)
    for d in ds:
        ps, nxt = [], 25
        for p in range(11, pmax):
            if isprime(p) and (p - 1) % d == 0 and p >= nxt:
                ps.append(p)
                nxt = int(p * ratio)
        if not ps:
            continue
        print(f"\n### d = {d}")
        dg, off, pred = orthogonality_check(ps[0], d)
        print(f"  [k=1 identity check at p={ps[0]}]  diag {dg:.6g} vs p^2(p-1) = {pred:.6g}; "
              f"max off-diagonal {off:.3g}  -> {'ORTHOGONAL' if off < 1e-6*dg else 'FAILS'}")
        for k in ks:
            M = math.comb(d + k - 1, k)
            if M > 400:
                print(f"  k = {k}: {M} multisets, skipped")
                continue
            print(f"  {'k':>3} {'p':>6} {'#mset':>6} {'lam_max(G)':>13} {'G(0;0)':>13} "
                  f"{'lam_max(G-prime)':>17} {'max diag j!=0':>14} {'ratio':>8} {'d^?':>7}")
            rows = []
            for p in ps:
                mss, G, mult = twist_gram(p, d, k)
                G = G * p ** 2
                H = (G + G.conj().T) / 2                       # Hermitian by construction
                lam = float(np.linalg.eigvalsh(H)[-1])
                i0 = mss.index(tuple([0] * k))
                keep = [i for i in range(len(mss)) if i != i0]
                Hp = H[np.ix_(keep, keep)]
                lamp = float(np.linalg.eigvalsh(Hp)[-1])
                dmax = float(max(abs(H[i, i]) for i in keep))
                r = lamp / dmax
                rows.append((p, r))
                print(f"  {k:>3} {p:>6} {len(mss):>6} {lam:>13.5g} {abs(H[i0,i0]):>13.5g} "
                      f"{lamp:>17.5g} {dmax:>14.5g} {r:>8.4f} "
                      f"{r/ d:>7.4f}")
                sys.stdout.flush()
            if len(rows) >= 3:
                lp = np.log([r[0] for r in rows])
                lr = np.log([r[1] for r in rows])
                s = float(np.polyfit(lp, lr, 1)[0])
                print(f"       ratio scales as p^{s:+.3f} at this d "
                      f"(flat = almost-orthogonality holds)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, nargs="+", default=[2, 3])
    ap.add_argument("--d", type=int, nargs="+", default=[3, 4, 5, 6, 8, 10, 12])
    ap.add_argument("--pmax", type=int, default=900)
    args = ap.parse_args()
    run(args.k, args.d, args.pmax)


if __name__ == "__main__":
    main()
