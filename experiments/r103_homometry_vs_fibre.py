#!/usr/bin/env python3
"""R103 (task #166) item 4 -- HOMOMETRY adjudicated on OUR OWN DATA, before
the literature note lands.

DEEP's mean-ification tower (2026-07-30) proposes:

    stage 0->1  c -> chat            unitary, loses nothing
    stage 1->2  chat -> |chat|^2     averages the PHASE TORUS
                                     fibre = HOMOMETRIC sets   <-- this one
    stage 2->3  |chat|^2 -> P_c(l)   averages GALOIS orbits
                                     fibre = R92's factor-49 witnesses
    stage 3->4  instance -> E[N]     averages the ENSEMBLE
                                     fibre = R85's instance/ensemble gap

and flags two kill-risks for R103: (a) is the homometry literature VOCAB or
CONTENT for our stage-1->2 fibre; (b) "injectivity of the composite" must not
be over-read.  This script settles what can be settled WITHOUT the literature,
using exact integer arithmetic only.

DEFINITIONS (all exact, all integer).
  Autocorrelation of a real vector c on Z/n: A_c(k) = sum_x c(x) c(x+k).
  A_c determines and is determined by (|chat(m)|^2)_m -- Wiener-Khinchin.
  Two t-subsets A, B of Z/n are HOMOMETRIC iff their DIFFERENCE MULTISETS
  agree, i.e. A_{1_A} = A_{1_B}.  TRIVIALLY homometric: B = A + k or
  B = -A + k (translation / reflection).  Otherwise NONTRIVIAL.
  FIBRE-EQUIVALENT at (p, q): same band syndrome, sum_{a in A} g^{ra} =
  sum_{b in B} g^{rb} in F_p for r = 1..q, with g of exact order n.

WHAT IS TESTED.

  T1  R92's FACTOR-49 PAIR IS *NOT* HOMOMETRIC -- it is a strictly HIGHER-
      stage impostor.  One-line proof: equal autocorrelation gives equal
      |chat(m)| at EVERY m, hence equal prod_{m odd}|chat(m)| = equal |N|;
      R92's pair has |N| = 2 and 98.  Verified here by exhibiting the pair
      and printing both autocorrelations.  (Keeps the tower's stages
      straight, as its own kill-risk note demands: same shell profile is
      WEAKER than same autocorrelation.)

  T2  HOMOMETRY AND FIBRE-EQUIVALENCE ARE INCOMPARABLE -- neither refines
      the other.  Exhibited both ways: a homometric pair with DIFFERENT
      syndrome, and a same-syndrome pair that is NOT homometric.  This is
      the load-bearing adjudication: the band is a RESTRICTION to few
      frequencies that KEEPS the phase, while stage 1->2 is an AVERAGING
      over all frequencies that DESTROYS the phase.  Restriction is not
      averaging, so harith does not factor through stage 1->2 and the
      homometry uniqueness literature cannot price the band.

  T3  THE SIZE OF OUR STAGE-1->2 FIBRE, measured: the number of NONTRIVIAL
      homometric classes among t-subsets of Z/n.

  T4  INJECTIVITY AT THE CRYSTAL, AT STAGE 1: is any full block-union
      homometric to a configuration that is NOT a block-union?  If yes the
      crystal already fails stage-1 injectivity; if no, the crystal is
      stage-1 rigid and the difficulty lives strictly downstream.

Run: python3 experiments/r103_homometry_vs_fibre.py
"""
import json
import sys
from fractions import Fraction as Fr
from itertools import combinations, product

sys.path.insert(0, "/home/user/proxigap")
from experiments.pte_pair_census import (  # noqa: E402
    is_prime, order_n_generator, d0, is_block_config)
from experiments.r92_logical_relations import (  # noqa: E402
    norm_pow2, radial_profile)

OUT_JSON = "/home/user/proxigap/experiments/results_r103_homometry.json"


def autocorr(c, n):
    """A_c(k) = sum_x c(x) c(x+k), exact integers."""
    return tuple(sum(c[x] * c[(x + k) % n] for x in range(n)) for k in range(n))


def diff_multiset(S, n):
    """difference multiset of a subset, as a count vector -- equals the
    autocorrelation of the indicator."""
    cnt = [0] * n
    for a in S:
        for b in S:
            cnt[(a - b) % n] += 1
    return tuple(cnt)


def trivial_images(S, n):
    """translations and reflections of S (the trivially homometric ones)."""
    out = set()
    for k in range(n):
        out.add(tuple(sorted((x + k) % n for x in S)))
        out.add(tuple(sorted((-x + k) % n for x in S)))
    return out


# ------------------------------------------------------------------ T1 ---
def t1_r92_pair():
    n = 8
    buckets = {}
    for c in product((-1, 0, 1), repeat=n):
        if sum(c) != 0:
            continue
        buckets.setdefault(radial_profile(c, n), []).append(c)
    for key, members in buckets.items():
        norms = {}
        for c in members:
            norms.setdefault(norm_pow2(list(c), n), []).append(c)
        if len(norms) > 1:
            ks = sorted(norms)
            if ks[0] == 2 and ks[-1] == 98:
                c1, c2 = norms[ks[0]][0], norms[ks[-1]][0]
                a1, a2 = autocorr(c1, n), autocorr(c2, n)
                return dict(n=n, radial_profile=list(key),
                            c1=list(c1), N1=ks[0],
                            c2=list(c2), N2=ks[-1],
                            autocorr_c1=list(a1), autocorr_c2=list(a2),
                            homometric=(a1 == a2),
                            distinct_N_on_profile=len(norms))
    return None


# ------------------------------------------------------------------ T2 ---
def t2_incomparable(n, t, q, p):
    """exhibit BOTH directions of non-containment."""
    D = d0(q)
    g = order_n_generator(p, n)
    pts = [pow(g, i, p) for i in range(n)]

    def syn(S):
        return tuple(sum(pow(pts[x], r, p) for x in S) % p
                     for r in range(1, q + 1))

    by_diff, by_syn = {}, {}
    for S in combinations(range(n), t):
        by_diff.setdefault(diff_multiset(S, n), []).append(S)
        by_syn.setdefault(syn(S), []).append(S)

    homo_not_fibre = None
    homo_pairs = 0
    nontrivial_homo_pairs = 0
    for _, fam in by_diff.items():
        if len(fam) < 2:
            continue
        for A, B in combinations(fam, 2):
            homo_pairs += 1
            triv = B in trivial_images(A, n)
            if not triv:
                nontrivial_homo_pairs += 1
            if homo_not_fibre is None and syn(A) != syn(B):
                homo_not_fibre = dict(A=list(A), B=list(B), trivial=triv,
                                      synA=list(syn(A)), synB=list(syn(B)))

    fibre_not_homo = None
    fibre_pairs = 0
    for _, fam in by_syn.items():
        if len(fam) < 2:
            continue
        for A, B in combinations(fam, 2):
            fibre_pairs += 1
            if fibre_not_homo is None and \
                    diff_multiset(A, n) != diff_multiset(B, n):
                fibre_not_homo = dict(A=list(A), B=list(B))
    return dict(n=n, t=t, q=q, p=p, D=D,
                total_subsets=sum(len(v) for v in by_diff.values()),
                homometric_pairs=homo_pairs,
                nontrivial_homometric_pairs=nontrivial_homo_pairs,
                fibre_pairs=fibre_pairs,
                homometric_but_not_fibre=homo_not_fibre,
                fibre_but_not_homometric=fibre_not_homo,
                incomparable=(homo_not_fibre is not None and
                              fibre_not_homo is not None))


# ------------------------------------------------------------------ T3 ---
def t3_fibre_size(n, t):
    """number of NONTRIVIAL homometry classes among t-subsets of Z/n."""
    by_diff = {}
    for S in combinations(range(n), t):
        by_diff.setdefault(diff_multiset(S, n), []).append(S)
    n_classes = len(by_diff)
    nontrivial_classes = 0
    example = None
    for _, fam in by_diff.items():
        if len(fam) < 2:
            continue
        triv = trivial_images(fam[0], n)
        if any(S not in triv for S in fam):
            nontrivial_classes += 1
            if example is None:
                other = next(S for S in fam if S not in triv)
                example = [list(fam[0]), list(other)]
    return dict(n=n, t=t, subsets=sum(len(v) for v in by_diff.values()),
                homometry_classes=n_classes,
                nontrivial_classes=nontrivial_classes, example=example)


# ------------------------------------------------------------------ T4 ---
def t4_crystal_stage1(n, t, q):
    """is any full block-union homometric to a NON-block-union?"""
    D = d0(q)
    if t % D:
        return dict(n=n, t=t, q=q, D=D, skipped="t not a multiple of D")
    by_diff = {}
    for S in combinations(range(n), t):
        by_diff.setdefault(diff_multiset(S, n), []).append(S)
    n_blockunions = 0
    leaks = []
    for _, fam in by_diff.items():
        bl = [S for S in fam
              if is_block_config(sum(1 << x for x in S), n, D)]
        nb = [S for S in fam
              if not is_block_config(sum(1 << x for x in S), n, D)]
        n_blockunions += len(bl)
        if bl and nb:
            leaks.append(dict(block=list(bl[0]), nonblock=list(nb[0])))
    return dict(n=n, t=t, q=q, D=D, block_unions=n_blockunions,
                crystal_stage1_leaks=len(leaks), examples=leaks[:3])


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    out = {}

    print("=" * 78)
    print("T1 -- R92's FACTOR-49 PAIR: IS IT HOMOMETRIC?")
    print("=" * 78)
    r = t1_r92_pair()
    out["T1"] = r
    if r:
        print(f"  radial profile {r['radial_profile']} carries "
              f"{r['distinct_N_on_profile']} distinct |N|")
        print(f"  c1 = {r['c1']}   |N| = {r['N1']}")
        print(f"  c2 = {r['c2']}   |N| = {r['N2']}")
        print(f"  autocorr(c1) = {r['autocorr_c1']}")
        print(f"  autocorr(c2) = {r['autocorr_c2']}")
        print(f"  HOMOMETRIC: {r['homometric']}   "
              f"(equal autocorrelation would force equal |N|; 2 != 98)")
    else:
        print("  PAIR NOT FOUND -- investigate")

    print()
    print("=" * 78)
    print("T2 -- HOMOMETRY vs FIBRE-EQUIVALENCE: comparable or not?")
    print("=" * 78)
    t2 = []
    for (n, t, q, p) in ((8, 3, 1, 17), (12, 4, 1, 13), (16, 4, 1, 97),
                         (16, 5, 1, 97), (16, 4, 2, 97), (24, 5, 1, 73)):
        try:
            r = t2_incomparable(n, t, q, p)
        except (StopIteration, AssertionError, ValueError) as e:
            print(f"  n={n} t={t} q={q} p={p}: SKIPPED ({e})")
            continue
        t2.append(r)
        print(f"  n={n:>3} t={t} q={q} p={p:>4}: subsets={r['total_subsets']:>7} "
              f"homometric-pairs={r['homometric_pairs']:>6} "
              f"(nontrivial {r['nontrivial_homometric_pairs']:>5})  "
              f"fibre-pairs={r['fibre_pairs']:>7}  "
              f"INCOMPARABLE={r['incomparable']}")
        if r["homometric_but_not_fibre"]:
            h = r["homometric_but_not_fibre"]
            print(f"       homometric, DIFFERENT syndrome: A={h['A']} B={h['B']} "
                  f"(trivial homometry: {h['trivial']})")
        if r["fibre_but_not_homometric"]:
            f = r["fibre_but_not_homometric"]
            print(f"       same syndrome, NOT homometric:  A={f['A']} B={f['B']}")
    out["T2"] = t2

    print()
    print("=" * 78)
    print("T3 -- THE SIZE OF OUR STAGE-1->2 FIBRE (nontrivial homometry)")
    print("=" * 78)
    t3 = []
    for (n, t) in ((8, 3), (8, 4), (12, 4), (16, 4), (16, 5), (16, 6),
                   (24, 4), (32, 4)):
        r = t3_fibre_size(n, t)
        t3.append(r)
        print(f"  n={n:>3} t={t}: {r['subsets']:>7} subsets -> "
              f"{r['homometry_classes']:>7} homometry classes, "
              f"{r['nontrivial_classes']:>5} NONTRIVIAL"
              + ("" if not r["example"] else f"   e.g. {r['example']}"))
    out["T3"] = t3

    print()
    print("=" * 78)
    print("T4 -- STAGE-1 INJECTIVITY AT THE CRYSTAL")
    print("=" * 78)
    t4 = []
    for (n, t, q) in ((8, 4, 1), (16, 4, 1), (16, 6, 1), (16, 8, 3),
                      (24, 4, 1), (32, 4, 1), (32, 4, 3)):
        r = t4_crystal_stage1(n, t, q)
        t4.append(r)
        if "skipped" in r:
            print(f"  n={n:>3} t={t} q={q}: {r['skipped']}")
            continue
        print(f"  n={n:>3} t={t} q={q} D={r['D']}: block-unions="
              f"{r['block_unions']:>4}   CRYSTAL LEAKS AT STAGE 1 = "
              f"{r['crystal_stage1_leaks']}"
              + ("" if not r["examples"] else f"   e.g. {r['examples'][0]}"))
    out["T4"] = t4

    with open(OUT_JSON, "w") as f:
        json.dump(out, f, indent=1)
    print(f"\nwrote {OUT_JSON}")


if __name__ == "__main__":
    main()
