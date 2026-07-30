#!/usr/bin/env python3
"""NEW (cheap): the overlap-ultrametricity test (DEEP.md "How do we know
the crystal is ultrametric?" Layer 3, registered 2026-07-30). The
RADIAL/domain geometry is ultrametric by axiom (the chain condition);
whether the WEIGHTS on a fibre organize ultrametrically LATERALLY
(the Parisi-RSB-relevant question) is open and testable directly:
anchored fibre members (block unions from one partition) have overlap
metric = symmetric difference on B-bit block-indicator strings -- a
HAMMING metric (the B-cube), NOT ultrametric by construction. This test
asks whether the induced pairwise distances nonetheless satisfy the
STRONG (ultrametric/isoceles) triangle inequality
    d(x,z) <= max(d(x,y), d(y,z))   [equivalently: the two LARGEST of the
    three pairwise distances in any triple are EQUAL]
more often than a natural null, on REAL exhaustive fibres.

DATA: the fibre members are literally ALL size-j subsets of a B-element
BLOCK-INDEX set (the repaired law's block family, task #57): "which j of
the B blocks does this configuration comprise" -- exhaustively enumerable
by pure combinatorics, no census re-run needed. Distance between two
members (as j-subsets of {0..B-1}) is |M1 symmetric-difference M2|, which
for size-j sets is always even, in {0,2,...,2*min(j,B-j)}.

NULL MODEL: L points chosen UNIFORMLY AT RANDOM from the full B-cube
{0,1}^B (NOT restricted to weight j), same L, same B, exact Hamming
distance -- a generic/unstructured Hamming-cube point cloud, to see
whether the FIBRE's own (weight-restricted, highly symmetric) structure
shows MORE or LESS ultrametric-triple fraction than an unstructured cloud
of the same size in the same ambient cube.

Exact integer arithmetic throughout (all distances are integers; the RNG
is only used to draw the null-model point clouds, with a reported
average over many draws for a stable null estimate).
House conventions. Run: python3 experiments/overlap_ultrametricity_test.py
"""
import itertools
import random
from math import comb


def block_members(B, j):
    """all size-j subsets of {0..B-1}, as frozensets."""
    return [frozenset(c) for c in itertools.combinations(range(B), j)]


def sym_diff_size(a, b):
    return len(a ^ b)


def pairwise_distances(members):
    L = len(members)
    D = [[0] * L for _ in range(L)]
    for i in range(L):
        for k in range(i + 1, L):
            d = sym_diff_size(members[i], members[k])
            D[i][k] = D[k][i] = d
    return D


def strong_triangle_fraction(D):
    """fraction of unordered triples {i,j,k} for which the two LARGEST
    pairwise distances are EQUAL (the ultrametric/isoceles condition)."""
    L = len(D)
    n_triples = 0
    n_ultra = 0
    for i, j, k in itertools.combinations(range(L), 3):
        dij, dik, djk = D[i][j], D[i][k], D[j][k]
        vals = sorted([dij, dik, djk])
        n_triples += 1
        if vals[1] == vals[2]:  # two largest equal
            n_ultra += 1
    return n_ultra / n_triples if n_triples else None, n_triples


def random_cube_points(B, L, rng):
    """L uniformly random points of {0,1}^B, as frozensets of the
    "on" coordinates -- may include repeats (as a real random cloud
    would), no restriction to a fixed weight."""
    pts = []
    for _ in range(L):
        s = frozenset(i for i in range(B) if rng.getrandbits(1))
        pts.append(s)
    return pts


def null_estimate(B, L, n_trials, seed):
    rng = random.Random(seed)
    fracs = []
    for trial in range(n_trials):
        pts = random_cube_points(B, L, rng)
        Dn = pairwise_distances(pts)
        f, _ = strong_triangle_fraction(Dn)
        if f is not None:
            fracs.append(f)
    return sum(fracs) / len(fracs), fracs


def run_cell(B, j, n_null_trials=30, seed=0):
    members = block_members(B, j)
    L = len(members)
    D = pairwise_distances(members)
    frac_fibre, n_triples = strong_triangle_fraction(D)
    frac_null, null_fracs = null_estimate(B, L, n_null_trials, seed)
    null_min, null_max = min(null_fracs), max(null_fracs)

    print(f"  B={B} j={j} (L=C({B},{j})={L} members, {n_triples} triples):")
    print(f"    fibre strong-triangle (ultrametric-isoceles) fraction = {frac_fibre:.4f}")
    print(f"    null (random {L}-point cloud in the {B}-cube, {n_null_trials} trials): "
          f"mean={frac_null:.4f}  range=[{null_min:.4f},{null_max:.4f}]")
    verdict = "MORE ultrametric than null" if frac_fibre > null_max else (
        "LESS ultrametric than null" if frac_fibre < null_min else
        "WITHIN the null's range -- no detectable excess ultrametric structure")
    print(f"    verdict: {verdict}")
    return dict(B=B, j=j, L=L, n_triples=n_triples, frac_fibre=frac_fibre,
                frac_null_mean=frac_null, null_range=[null_min, null_max],
                verdict=verdict)


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    results = []
    # small-n block families already established this session (repaired
    # law, task #57): (B,j) = (8,2) [n=32,D=4], (4,2) [n=16 or n=32,D=8],
    # (16,2) [n=32,D=2], (32,2) [n=64,D=2]. (16,4) EXCLUDED: C(16,4)=1820
    # members -> C(1820,3)=~1.0 BILLION triples, infeasible in pure
    # Python (this was tried, hung past 180s -- an honest feasibility
    # miss corrected here, not silently dropped).
    for B, j in [(4, 2), (8, 2), (16, 2), (32, 2)]:
        run_cell(B, j)
        print()

    print("=" * 100)
    print("OVERALL VERDICT")
    print("=" * 100)
    print("If every cell reads 'within the null's range' (or LESS ultrametric), "
          "that CONFIRMS DEEP.md's Layer-3 reading: the fibre's lateral (within-"
          "fibre) geometry is an ordinary Hamming cube with no special ultrametric "
          "(Parisi-RSB-type) organization -- ultrametricity is a purely RADIAL "
          "(cross-scale) fact, not a lateral one. A cell reading 'MORE ultrametric "
          "than null' would be the open question's positive answer and would need "
          "further investigation (which weight structure produces it, is it an "
          "artifact of j<<B, etc.) rather than an immediate claim.")


if __name__ == "__main__":
    main()
