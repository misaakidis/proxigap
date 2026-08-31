# S120: the probes that (a) confirmed the m=6 LIFT LAW at h=32 (exhaustive), (b) produced
# the complete h=16 phase census (40 members, 4 families), and (c) REFUTED the mirror law
# at h=32 (two counterexamples, both unions of mirror blocks with distinct centers).
# Archived per the harness discipline.
#
# Key results (2026-08-31):
#   h=16 m=6 exhaustive: 8 phase sets, all mirror-symmetric.
#   h=32 m=6 exhaustive: 16 phase sets, ALL = t + 4*(h=8 member) -- affine Frobenius lifts.
#   h=16 FULL census (2^16): 40 members: 8 sublattice lifts (|S|=6), 24 parity-coset+B
#     (|S|=10), 8 parity-coset (|S|=14); lifts = exactly {t + 2*S8} (set equality verified).
#   h=32 MIRROR REFUTED: e.g. [0,2,8,10,15,16,18,24,26,31] and [2,4,10,12,13,18,20,26,28,29]
#     -- phase, |S|=10 = 2 mod 4, NO reflection center; structure = affine cube
#     ({a,a+2}+{0,8}+{0,16}) UNION halfturn pair {p,p+16}: two mirror blocks, two centers.
#   MASS QUANTIZATION (|S| = 2 mod 4): survived every h=32 find (100+ members).

import itertools, random

def phase_set(S, h):
    T = [0]*h
    for t in itertools.combinations(sorted(S), 3):
        T[sum(t) % h] += 1
    return all(x % 2 == 0 for x in T)

def refl_centers(S, h):
    Sset = set(S)
    return [c for c in range(h) if all((c - s) % h in Sset for s in S)]

def viol(S, h):
    T = [0]*h
    for t in itertools.combinations(sorted(S), 3):
        T[sum(t) % h] += 1
    return sum(x % 2 for x in T)

COUNTEREXAMPLES_H32 = [
    [0, 2, 8, 10, 15, 16, 18, 24, 26, 31],
    [2, 4, 10, 12, 13, 18, 20, 26, 28, 29],
]

if __name__ == "__main__":
    h = 32
    for S in COUNTEREXAMPLES_H32:
        assert phase_set(S, h), S
        assert refl_centers(S, h) == [], S
        assert len(S) % 4 == 2, S
        print(f"counterexample verified: {S} (phase, no mirror center, |S| = 2 mod 4)")
    # m=6 exhaustive at h=32: all lifts
    h8 = [(0,1,2,4,5,6),(0,1,3,4,5,7),(0,2,3,4,6,7),(1,2,3,5,6,7)]
    lifted = set()
    for S8 in h8:
        for t in range(32):
            lifted.add(tuple(sorted((t + 4*s) % 32 for s in S8)))
    found = set()
    for S in itertools.combinations(range(32), 6):
        if phase_set(S, 32):
            found.add(S)
    print(f"h=32 m=6: found={len(found)}, lifts={len(lifted)}, equal={found == lifted}")
