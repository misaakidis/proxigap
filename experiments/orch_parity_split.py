"""The parity split: fixing ONE odd Fourier mode freezes ALL of them.

The domain's automorphism group is dihedral with centre iota: a -> -a (computed in
orch_domain_automorphisms.py).  On Fourier modes iota acts by (-1)^k, splitting
mode space into its eigenspaces: ODD k (the -1 eigenspace) and EVEN k (the +1).

A full antipodal pair {zeta^j, -zeta^j} contributes zeta^{kj}(1 + (-1)^k):
ZERO on every odd mode, 2*zeta^{kj} on every even one.

THEOREM.  On subsets of mu_{n'} of fixed size, fixing the single k = 1 mode
freezes all n'/2 odd modes at once, and the degeneracy lives entirely in the
even modes.  (Fixing k=1 fixes the singly-occupied-pair data by the Z-basis
argument; full/empty pairs contribute 0 to every odd mode.)

Kepler dictionary: the odd modes are the orbital elements (constants of motion,
fixing the "orbital plane"); which pairs are full is the anomaly; and the
even-mode locus is the same comb one octave down -- the momentum hodograph.
"""
from itertools import combinations
from collections import defaultdict

def modes(nn, S):
    """Fourier coefficients as exact vectors in Z[zeta_nn], basis zeta^0..zeta^{h-1}."""
    h = nn // 2
    out = []
    for k in range(nn):
        v = [0]*h
        for j in S:
            e = (k*j) % nn
            if e < h: v[e] += 1
            else:     v[e-h] -= 1
        out.append(tuple(v))
    return out

print(f"{'n_prime':>8} {'m':>3} {'level set':>10}  all odd frozen  some even varies")
for nn, m in [(8,3),(8,5),(16,7),(16,8),(16,9),(16,11)]:
    lev = defaultdict(list)
    for S in combinations(range(nn), m):
        M = modes(nn, S)
        lev[M[1]].append(M)
    big = max(lev.values(), key=len)
    odd = all(all(M[k] == big[0][k] for M in big) for k in range(1, nn, 2))
    even = any(any(M[k] != big[0][k] for M in big) for k in range(2, nn, 2))
    print(f"{nn:>8} {m:>3} {len(big):>10}  {str(odd):>13}  {str(even):>16}")
print()
print("One imposed condition freezes the entire -1 eigenspace of the centre.")
print("The degeneracy sits entirely in the +1 eigenspace: conservation WITHOUT")
print("accidental degeneracy -- the comb is not Kepler.")
