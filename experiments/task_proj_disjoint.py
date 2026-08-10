#!/usr/bin/env python3
"""
TASK 1: does rotation/reflection disjointness survive PROJECTIVELY?

Syndrome coordinates a_j, j in [k, n-1];  c := n+k-1.
  rotation  T_zeta : a_j -> zeta^j a_j          (zeta in mu_n)
  reflection T^i R : a_j -> h^{ij} a_{c-j}

PROJECTIVE fixedness (the right notion -- the incidence count is scalar-invariant):
  T_zeta a = c1 a   and   T^i R a = c2 a   for some scalars c1, c2 in F_q^*.

SUPPORT ARGUMENT (exact, q-free, i-free).  Both conditions constrain the SUPPORT S:
  * T_zeta a = c1 a with zeta of order m  =>  zeta^j = c1 for all j in S  =>  S lies in a single
    residue class mod m;
  * T^i R a = c2 a  =>  a_{c-j} = 0 iff a_j = 0  =>  c - S = S.
Together: j in S => c-j in S and c-j = j (mod m), so 2j = c (mod m).  The map j -> c-j does NOT
depend on i, so the obstruction is the same for BOTH reflection conjugacy classes.

This script (i) enumerates ALL supports satisfying both conditions, for every (n,k,m) -- a complete
and finite decision, and (ii) verifies it exhaustively at the syndrome level at n=8 over every one
of the 2n group elements and several q.
Agent's work.  NOT vouched by the orchestrator.
"""
import sys, itertools, json
import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
from symmetry_lib import Ctx
from branches import hpow


def support_level(n, k):
    """for each m | n, m>=2: is there a nonempty S in [k,n-1] with S in one class mod m and c-S=S?"""
    c = n + k - 1
    out = {}
    for m in [x for x in range(2, n + 1) if n % x == 0]:
        good = []
        for r in range(m):
            pos = [j for j in range(k, n) if j % m == r]
            # need every j in S to satisfy c-j in S; restrict to the involution's orbits inside pos
            ok = [j for j in pos if (c - j) % n in pos or (c - j) in pos]
            if ok:
                good.append((r, ok))
        out[m] = good
    return c, out


def syndrome_level(n, k, q, verbose=True):
    """exhaustive: every nonzero syndrome, every m | n (m>=2), every reflection T^i R."""
    ctx = Ctx(n, k, q, build_subsets=False)
    r = n - k
    assert q ** r <= 2 * 10 ** 6, "exhaustive only for tiny cells"
    S = np.array(list(itertools.product(range(q), repeat=r)), dtype=np.int64)
    S = S[np.any(S != 0, axis=1)]
    c = n + k - 1
    # projective rotation stabiliser order (gcd of exponent differences) -- computed in symmetry_lib
    from syndrome_tools import stab_from_syndrome
    lin, prj = stab_from_syndrome(S, n, k)
    # projective reflection-fixed by T^i R, for each i
    reflfix = np.zeros(len(S), dtype=bool)
    which = np.full(len(S), -1)
    lead = np.argmax(S != 0, axis=1)
    lv = S[np.arange(len(S)), lead]
    for i in range(n):
        diag = np.array([hpow(ctx, i * (k + t)) for t in range(r)], dtype=np.int64)
        G = ctx.MUL[S[:, ::-1], diag[None, :]]           # (T^i R a)_j = h^{ij} a_{c-j}
        gv = G[np.arange(len(S)), lead]
        cc = ctx.MUL[gv, ctx.INV[np.maximum(lv, 1)]]
        hit = np.all(G == ctx.MUL[cc[:, None], S], axis=1)
        which[hit & (which < 0)] = i
        reflfix |= hit
    both = reflfix & (prj > 1)
    res = dict(n=n, k=k, q=q, n_syndromes=int(len(S)),
               n_rotfix=int((prj > 1).sum()), n_reflfix=int(reflfix.sum()),
               n_BOTH=int(both.sum()),
               refl_classes_seen=sorted(set(int(x) for x in which[reflfix])),
               refl_class_parities=sorted(set(int(x) % 2 for x in which[reflfix])))
    if verbose:
        print(f"  n={n} k={k} q={q} c={c}: {len(S)} nonzero syndromes; "
              f"rot-fixed(proj, m>=2) {res['n_rotfix']}; refl-fixed(proj) {res['n_reflfix']} "
              f"(reflection classes i={res['refl_classes_seen']}, parities "
              f"{res['refl_class_parities']}); **FIXED BY BOTH: {res['n_BOTH']}**", flush=True)
    return res


if __name__ == "__main__":
    out = {"support_level": {}, "syndrome_level": []}
    print("### support-level decision (exact, q-free, independent of the reflection class i)")
    for (n, k) in [(8, 4), (16, 8), (32, 16), (16, 4), (32, 8), (16, 12), (32, 24)]:
        c, res = support_level(n, k)
        tot = sum(len(v) for v in res.values())
        print(f"  n={n} k={k} rho={k/n}: c=n+k-1={c} ({'odd' if c % 2 else 'even'})  "
              f"supports fixed by BOTH a nontrivial rotation and a reflection: {tot}"
              + ("" if tot == 0 else f"   {res}"), flush=True)
        out["support_level"][f"{n},{k}"] = dict(c=c, total=tot,
                                                per_m={str(m): len(v) for m, v in res.items()})
    print("\n### syndrome-level exhaustive verification (all 2n group elements)")
    for (n, k, q) in [(8, 4, 9), (8, 4, 17), (8, 4, 97), (8, 2, 9), (8, 6, 9),
                      (16, 12, 17)]:
        if q ** (n - k) <= 2 * 10 ** 6:
            out["syndrome_level"].append(syndrome_level(n, k, q))
    json.dump(out, open("/home/user/proxigap/experiments/lp_data/proj_disjoint.json", "w"),
              indent=1)
